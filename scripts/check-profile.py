"""Check the Markdown profile's owned repositories and public portfolio links."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


OWNER = "RyanJBush"
PAGES_HOST = "ryanjbush.github.io"
LINK = re.compile(r"\[[^\]\n]+\]\((https?://[^)\s]+)\)")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def request(url, *, read_body=False):
    opener = build_opener(NoRedirect())
    headers = {"User-Agent": "RyanJBush-profile-check"}
    token = os.environ.get("GH_TOKEN")
    if token and urlsplit(url).netloc == "api.github.com":
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(4):
        try:
            req = Request(url, headers=headers)
            with opener.open(req, timeout=12) as response:
                return response.read() if read_body else None
        except HTTPError as exc:
            if exc.code != 429 and exc.code < 500:
                raise
            if attempt == 3:
                raise
        except (URLError, TimeoutError):
            if attempt == 3:
                raise
        sleep(2 ** attempt)


def portfolio_project(url):
    target = urlsplit(url)
    parts = target.path.strip("/").split("/")
    if target.hostname == "github.com" and len(parts) >= 2 and parts[0].casefold() == OWNER.casefold():
        if target.scheme != "https" or target.netloc != "github.com" or parts[0] != OWNER:
            raise ValueError(f"Expected a canonical HTTPS GitHub URL: {url}")
        return parts[1]
    if target.hostname == PAGES_HOST and parts[0]:
        if target.scheme != "https" or target.netloc != PAGES_HOST:
            raise ValueError(f"Expected a canonical HTTPS Pages URL: {url}")
        return parts[0]
    return None


def read_profile(markdown):
    sections = re.split(r"^### ", markdown, flags=re.MULTILINE)[1:]
    if not sections:
        raise ValueError("README has no project sections")
    projects = set()
    links = {}
    for section in sections:
        title = section.splitlines()[0]
        section_links = {}
        for url in LINK.findall(section):
            project = portfolio_project(url)
            if project:
                section_links[url] = project
        names = set(section_links.values())
        if len(names) != 1:
            raise ValueError(f"Expected one owned repository in the section for {title}")
        project = names.pop()
        if project in projects:
            raise ValueError(f"Duplicate project section: {project}")
        projects.add(project)
        links.update(section_links)
    return projects, links


def link_error(url):
    try:
        request(url)
    except HTTPError as exc:
        target = urlsplit(url)
        blob = re.fullmatch(r"/([^/]+)/([^/]+)/blob/([0-9a-f]{40})/(.+)", target.path)
        if exc.code < 500 or target.netloc != "github.com" or not blob:
            return f"{url} — {exc}"
        owner, repo, ref, path = blob.groups()
        contents_url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}?{urlencode({'ref': ref})}"
        try:
            request(contents_url)
        except (URLError, TimeoutError) as api_error:
            return f"{url} — {exc}; contents API: {api_error}"
    except (URLError, TimeoutError) as exc:
        return f"{url} — {exc}"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("readme", type=Path, nargs="?", default=Path("README.md"))
    args = parser.parse_args()
    try:
        projects, links = read_profile(args.readme.read_text(encoding="utf-8"))
        for project in sorted(projects):
            info = json.loads(request(f"https://api.github.com/repos/{OWNER}/{project}", read_body=True))
            if info["full_name"] != f"{OWNER}/{project}":
                raise ValueError(f"Noncanonical repository name: {project}")
            if info["private"]:
                raise ValueError(f"Project repository is private: {project}")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")

    with ThreadPoolExecutor(max_workers=4) as pool:
        failures = [error for error in pool.map(link_error, links) if error]
    if failures:
        parser.exit(1, "\n".join(failures) + "\n")
    print(f"Verified {len(projects)} canonical project entries and {len(links)} links.")


if __name__ == "__main__":
    main()
