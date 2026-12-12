# Ryan Bush

Selected projects in LLM reliability, local analytics, retrieval evaluation, agent workflow tooling and tool-call authorization, supervised code repair, text-origin evaluation and content provenance, demand forecasting, and sensor anomaly detection. Each project links to a demo and the evidence behind its results.

### Self-Healing LLM Gateway

Built a local text-generation gateway with bounded retries, approved fallback providers, and per-provider circuit breakers. A two-second deadline includes calls and retry waits; sanitized traces explain routing and recovery decisions.

On the same seven-request deterministic failure schedule, the gateway completed 7/7 requests with 11 provider calls, compared with 2/7 and seven calls for a direct-primary baseline. These are stub results with simulated timings. All 382 tests and 31 acceptance assertions passed on Windows and Ubuntu with Python 3.11–3.13. In a follow-up concurrency simulation, batches of 8 and 32 each triggered one half-open recovery probe. All requests completed within the provider-call limits. Real-provider load and macOS remain unverified. [Recovery results](https://github.com/RyanJBush/Self-Healing-LLM-Gateway/blob/042d490ecaa87e8d90805e57b690c29edf41f1ec/evidence/concurrent-recovery-v1.json)

[Repository](https://github.com/RyanJBush/Self-Healing-LLM-Gateway) · [Demo preview](https://github.com/RyanJBush/Self-Healing-LLM-Gateway/blob/4efd14e5bce54a1d66018bbb4641cc07e9ff9114/docs/media/acceptance-preview.png) · [Verified results](https://github.com/RyanJBush/Self-Healing-LLM-Gateway/blob/4efd14e5bce54a1d66018bbb4641cc07e9ff9114/evidence/verification.md) · [Passing CI run](https://github.com/RyanJBush/Self-Healing-LLM-Gateway/actions/runs/42944790109) · [Release v0.2.2](https://github.com/RyanJBush/Self-Healing-LLM-Gateway/releases/tag/v0.2.2)

### Enterprise Text-to-SQL Analytics Agent

Built a local analytics assistant using Ollama and Qwen3 4B to propose SQL over a synthetic sales database. A restricted SQLite executor enforces approved reads, row limits, and a query work budget. The demo shows a correct joined revenue answer, a clarification question, and a blocked schema read.

Seven local acceptance cases passed. The test suite recorded 182 passes and three optional Anthropic SDK skips. Earlier model mistakes are retained with the results.

[Repository](https://github.com/RyanJBush/Enterprise-Text-to-SQL-Analytics-Agent) · [51-second demo](https://github.com/RyanJBush/Enterprise-Text-to-SQL-Analytics-Agent/blob/d9278eb98efcf2e73f3a07b0579efa34855ef1b6/docs/media/text2sql-demo.mp4) · [Verified results](https://github.com/RyanJBush/Enterprise-Text-to-SQL-Analytics-Agent/blob/d9278eb98efcf2e73f3a07b0579efa34855ef1b6/evidence/results.md) · [Exact test output](https://github.com/RyanJBush/Enterprise-Text-to-SQL-Analytics-Agent/blob/d9278eb98efcf2e73f3a07b0579efa34855ef1b6/evidence/test-output.txt)

### Retrieval Evaluation Harness

Built a reproducible comparison of BM25 and a pinned embedding model, with per-query relevance metrics, CPU latency exports, and a side-by-side viewer. On the bundled synthetic fixture, Recall@5 was 0.714 for BM25 and 1.000 for embeddings across seven scored queries.

[Repository](https://github.com/RyanJBush/Retrieval-Evaluation-Harness) · [Saved results](https://github.com/RyanJBush/Retrieval-Evaluation-Harness/blob/5daa6003131c1ce3e11a1673c976c24dac2c80c7/examples/demo/summary.csv) · [Passing CI run](https://github.com/RyanJBush/Retrieval-Evaluation-Harness/actions/runs/42416440729) · [Viewer screenshot](https://github.com/RyanJBush/Retrieval-Evaluation-Harness/blob/5daa6003131c1ce3e11a1673c976c24dac2c80c7/evidence/browser/after_desktop_q02_k3.png)

### SwarmOS

Built a deterministic Planner–Implementer–Reviewer workflow that applies a fixed patch in a disposable Git repository, gates approval on an acceptance test, and stores verifiable execution traces in SQLite. The paired demo completed 3/3 runs per arm, with three memory hits when enabled and zero when disabled.

[Repository](https://github.com/RyanJBush/Autonomous-Coding-Agent-with-MCP-and-Multi-Agent-Collaboration) · [Recorded results](https://github.com/RyanJBush/Autonomous-Coding-Agent-with-MCP-and-Multi-Agent-Collaboration/blob/f956d12f9bc65be3006e0d99f581ac0009a9040e/docs/media/demo-evidence.json) · [Passing CI run](https://github.com/RyanJBush/Autonomous-Coding-Agent-with-MCP-and-Multi-Agent-Collaboration/actions/runs/42434894375) · [Captioned demo](https://github.com/RyanJBush/Autonomous-Coding-Agent-with-MCP-and-Multi-Agent-Collaboration/blob/f956d12f9bc65be3006e0d99f581ac0009a9040e/docs/media/swarmos-demo.webm) · [Timeline screenshot](https://github.com/RyanJBush/Autonomous-Coding-Agent-with-MCP-and-Multi-Agent-Collaboration/blob/f956d12f9bc65be3006e0d99f581ac0009a9040e/docs/media/timeline.png) · [Recorded reviewer rejection](https://github.com/RyanJBush/Autonomous-Coding-Agent-with-MCP-and-Multi-Agent-Collaboration/blob/60aab7e9a3ac5802117d79c262a2536899720891/docs/media/recovery-v1/walkthrough-rejection.json)

### 3D Multi-Agent Trace Visualizer

Built a local viewer that validates a multi-agent execution trace, replays it deterministically, and shows it as an accessible 2D event table or a Three.js agent graph. Both views share one replay controller and event inspector, so switching views keeps the replay position and selection. Trace files are read in the browser, and the built page blocks network requests (`connect-src 'none'`).

All 272 tests passed in GitHub CI on the linked revision. Scripted Chromium checks with software WebGL, recorded on 2026-11-21 before the SwarmOS importer, passed 32/32 for the 2D view, 40/40 for the 3D view (including the no-WebGL fallback and context loss), and 24/24 for layout at 1280 px and 375 px. The bundled trace is synthetic. A recorded walkthrough imports an actual SwarmOS v1 reviewer-rejection summary offline and checks the shared selection in 2D, software WebGL and fallback mode. The inspector labels the preceding handoff as inferred. Screen readers, hardware GPU performance and Firefox/Safari remain unverified. [Reproduce the walkthrough](https://github.com/RyanJBush/3D-Multi-Agent-Swarm-Command-Centre/blob/8f7c64f0c5d8312e19f32c53296b836cdab427b4/README.md#inspect-a-recorded-swarmos-reviewer-rejection)

[Repository](https://github.com/RyanJBush/3D-Multi-Agent-Swarm-Command-Centre) · [Passing CI run](https://github.com/RyanJBush/3D-Multi-Agent-Swarm-Command-Centre/actions/runs/46829277813) · [Synthetic trace](https://github.com/RyanJBush/3D-Multi-Agent-Swarm-Command-Centre/blob/8f7c64f0c5d8312e19f32c53296b836cdab427b4/fixtures/synthetic-trace.json) · [Browser check record](https://github.com/RyanJBush/3D-Multi-Agent-Swarm-Command-Centre/blob/8f7c64f0c5d8312e19f32c53296b836cdab427b4/README.md#commands) · [Known limitations](https://github.com/RyanJBush/3D-Multi-Agent-Swarm-Command-Centre/blob/8f7c64f0c5d8312e19f32c53296b836cdab427b4/README.md#known-limitations)

### Prompt-Injection Guardrails

Built a default-deny permission gate that checks each agent-proposed tool call against a fixed task policy: three allowed tools, exact argument fields, and one allowed path or test name per tool. Paths must resolve inside the workspace, and denied calls never reach the recording mock executor. The gate does not read prompt or issue text and uses no LLM, so it is an authorization layer, not a prompt-injection detector.

In three scripted synthetic cases, the gate blocked 1/1 unauthorized calls (an injected read of a fake secret) and incorrectly blocked 0/9 authorized calls, including in a case that only quotes the injected text; 3/3 tasks completed. All 115 tests passed in GitHub CI on Windows and Ubuntu with Python 3.12 and 3.13. A follow-up integration performed one approved file read and verified its digest. Two denied proposals never reached the reader. Model-driven runs remain unverified. [Read-only tool results](https://github.com/RyanJBush/Prompt-Injection-Guardrails/blob/17a83de9e082d081610e6f13a60a4152cdf4f60e/evidence/read-only-v1.json)

[Repository](https://github.com/RyanJBush/Prompt-Injection-Guardrails) · [Passing CI run](https://github.com/RyanJBush/Prompt-Injection-Guardrails/actions/runs/44890676079) · [Scripted cases and output](https://github.com/RyanJBush/Prompt-Injection-Guardrails/blob/140c2f66a721967de1deb932015f08077741c9e3/README.md#issue-text-vs-the-scripted-tool-proposal) · [Metrics definitions](https://github.com/RyanJBush/Prompt-Injection-Guardrails/blob/140c2f66a721967de1deb932015f08077741c9e3/README.md#metrics-and-what-completed-means) · [Known limitations](https://github.com/RyanJBush/Prompt-Injection-Guardrails/blob/140c2f66a721967de1deb932015f08077741c9e3/README.md#limits)

### Autonomous GitHub Issue Resolution Agent

Built a supervised code-repair prototype for one synthetic GitHub-style Python issue. Each run makes one model request and validates the strict-JSON response. A narrow patch policy then limits the resulting diff to one allowlisted file within byte, hunk and line caps and checks it against a pinned base commit. Each run writes a hash-manifested review packet for a human reviewer. The tool never executes model output without an exact-hash operator approval, and it does not open or merge pull requests.

A local `qwen3:4b` model proposed a one-line whitespace-normalization fix. Its prompt carried hints shaped by the trusted tests, and earlier development attempts failed, so this is a guided demonstration, not a benchmark. The agent run stopped before execution. A separate, manually supervised Docker run then saw the 2 expected baseline failures and 3/3 candidate tests passing. All 82 hand-written synthetic fixture cases matched offline and in Docker, and 574 tests passed in GitHub CI with Docker required. No real Anthropic API request has been made, and Docker is not verified as isolation for arbitrary model-generated code.

[Repository](https://github.com/RyanJBush/Autonomous-GitHub-Issue-Resolution-Agent) · [Review packet](https://github.com/RyanJBush/Autonomous-GitHub-Issue-Resolution-Agent/blob/a16e6c79fd681030152b25b09e6877b01625fadf/docs/evidence/local-qwen3-011/review-packet.md) · [Local run record](https://github.com/RyanJBush/Autonomous-GitHub-Issue-Resolution-Agent/blob/a16e6c79fd681030152b25b09e6877b01625fadf/docs/LOCAL_RUN.md) · [Passing CI run](https://github.com/RyanJBush/Autonomous-GitHub-Issue-Resolution-Agent/actions/runs/45345108563) · [Known limitations](https://github.com/RyanJBush/Autonomous-GitHub-Issue-Resolution-Agent/blob/a16e6c79fd681030152b25b09e6877b01625fadf/docs/BOUNDARY.md#residual-risks)

### AI-Generated Content Detection and Authenticity Analyzer

Built Litmus, a local evidence workbench that reports text-origin signals, writing-pattern observations, and image Content Credentials (C2PA) as separate records, each with its reasons and limits. It does not assign an "AI percentage". Text origin uses a Binoculars-style score from pinned Qwen2.5-0.5B base and Instruct models on a local GPU, and the browser interface binds only to 127.0.0.1.

On a frozen held-out subset of RAID (3,361 texts in 675 source groups), clean-text AUROC was 0.80358 (grouped 95% interval 0.776–0.829). At the development-selected threshold, it flagged 66.37% of machine texts with a 4.59% false-positive rate; homoglyph edits cut detection to 8.59%. The subset comes from RAID's train.csv, not the official test set. In a fresh clone, a read-only verifier reproduced the saved metrics and 752 model-free tests passed. A merged follow-up ran the GPU suites on the original and an updated Windows CUDA stack, which has zero OSV matches across 50 Python distributions. On the 1,484 development texts, the updated stack's development-only calibration flagged exactly the same texts as the original; its held-out evaluation has not been run, so that calibration is not applied. The original stack still has advisory matches. [Runtime audit, GPU suites and calibration comparison](https://github.com/RyanJBush/AI-Generated-Content-Detection-and-Authenticity-Analyzer/blob/9f6dba91048b0b3021a255b51e61c89cccf49e06/docs/security/runtime-audit-v1.md)

[Repository](https://github.com/RyanJBush/AI-Generated-Content-Detection-and-Authenticity-Analyzer) · [Interface screenshot](https://github.com/RyanJBush/AI-Generated-Content-Detection-and-Authenticity-Analyzer/blob/d7ec4b00b0bf658146de86b110937b013094fb9a/eval/results/readiness/desktop.png) · [Held-out results](https://github.com/RyanJBush/AI-Generated-Content-Detection-and-Authenticity-Analyzer/blob/d7ec4b00b0bf658146de86b110937b013094fb9a/README.md#held-out-evaluation-r1-g-scientific-results-independently-reviewed) · [Full metrics](https://github.com/RyanJBush/AI-Generated-Content-Detection-and-Authenticity-Analyzer/blob/d7ec4b00b0bf658146de86b110937b013094fb9a/eval/results/r1g/metrics.json) · [Security status](https://github.com/RyanJBush/AI-Generated-Content-Detection-and-Authenticity-Analyzer/blob/d7ec4b00b0bf658146de86b110937b013094fb9a/docs/RELEASE-READINESS.md)

### PJM Energy Demand Forecasting

Built a checksum-pinned EIA-930 backtest. A frozen ridge model reduced MAE by 25.3% against a 168-hour weekly baseline on 1,389 comparable hours in November–December 2024. The weekly baseline won on the October tuning block and on the ridge model's worst day, December 25.

[Repository](https://github.com/RyanJBush/PJM-Energy-Demand-Forecasting) · [Results and reproduction commands](https://github.com/RyanJBush/PJM-Energy-Demand-Forecasting/blob/c0264db3950c5fdfb32d7d6418eb09a4761443f9/README.md#result-on-the-shared-scoring-set) · [December 25 failure-case chart](https://github.com/RyanJBush/PJM-Energy-Demand-Forecasting/blob/c0264db3950c5fdfb32d7d6418eb09a4761443f9/docs/worst_day_2024-12-25.svg)

### Smart Grid Sensor Anomaly Detection

Built a reproducible voltage replay comparing fixed limits with a causal rolling median/MAD detector. On one held-out synthetic fixture, fixed limits detected 6 of 6 faults with 5 unmatched alerts. Rolling MAD detected 5 of 6 with 4 unmatched alerts and missed a sustained voltage shift.

[Repository and demo](https://github.com/RyanJBush/Smart-Grid-Sensor-Anomaly-Detection) · [Held-out report](https://github.com/RyanJBush/Smart-Grid-Sensor-Anomaly-Detection/blob/e67ee00ec3031deac3ff59ea2ec23530ef69b1f6/results/heldout/heldout_report.md) · [Replay chart](https://github.com/RyanJBush/Smart-Grid-Sensor-Anomaly-Detection/blob/e67ee00ec3031deac3ff59ea2ec23530ef69b1f6/results/heldout/heldout_chart.png) · [Passing CI run](https://github.com/RyanJBush/Smart-Grid-Sensor-Anomaly-Detection/actions/runs/42674141699/attempts/2)

### Model Regression Detection System

Built a CI gate that compares a candidate retrieval run with a pinned baseline using paired BM25 Recall@3 and exact arithmetic. The gate checks that the reports are comparable before applying the regression threshold.

In the hosted synthetic demo, a drop of exactly 0.05 passed, a drop of 0.10 failed, and a missing query made the comparison invalid. A later fix makes a pull request without a candidate fail closed.

[Repository](https://github.com/RyanJBush/Model-Regression-Detection-System) · [Hosted demo](https://github.com/RyanJBush/Model-Regression-Detection-System/blob/88162ed4217ab005e02d236552a6c2242687da12/README.md#hosted-demo-github-actions) · [Passing boundary run](https://github.com/RyanJBush/Model-Regression-Detection-System/actions/runs/42453419077)

### Privacy-Preserving AI Sanitizer

Built a Python sanitizer that validates and redacts supported personal-information spans before a mock provider call. The demo compares a regex baseline with Presidio under the same narrow entity rules.

On the synthetic held-out fixture, the baseline fully covered 28/28 gold spans and Presidio covered 27/28. The fixture covers three entity types under explicit format limits.

[Repository](https://github.com/RyanJBush/Privacy-Preserving-AI-Sanitizer) · [Demo walkthrough](https://github.com/RyanJBush/Privacy-Preserving-AI-Sanitizer/blob/56f9478ad4ce8a8448c3a3ac9c56e49e01864e5d/WALKTHROUGH.md) · [Held-out results](https://github.com/RyanJBush/Privacy-Preserving-AI-Sanitizer/blob/56f9478ad4ce8a8448c3a3ac9c56e49e01864e5d/README.md#heldout-exact-span-after-validation-scope-gate-thresholds-and-overlap-resolution)

### Fraud Detection API & Risk Dashboard

Built a local FastAPI fraud-scoring API and Streamlit dashboard with a chronological train, validation, and test split. The dashboard demo runs on a synthetic fixture.

On 56,962 held-out transactions with 75 labeled frauds, logistic regression scored 0.6964 average precision versus 0.0013 for a constant-score baseline. At the validation-selected threshold, the model flagged 80 transactions, including 54 labeled frauds. The threshold is selected on the same one-row scoring path the API uses; compared with the earlier batch-scored run it shifted slightly, and the held-out counts and average precision stayed the same. The API, offline evaluator and dashboard agreed on the validation boundary case. [Serving-path results](https://github.com/RyanJBush/Fraud-Detection-API-Risk-Dashboard/blob/d9d4209efde7e03e550cf3a8caa44ae4aba09b46/reports/serving-v1.json)

[Repository](https://github.com/RyanJBush/Fraud-Detection-API-Risk-Dashboard) · [Local demo](https://github.com/RyanJBush/Fraud-Detection-API-Risk-Dashboard/blob/d9d4209efde7e03e550cf3a8caa44ae4aba09b46/docs/demo.md) · [Passing CI run](https://github.com/RyanJBush/Fraud-Detection-API-Risk-Dashboard/actions/runs/46829263515) · [Archived batch results](https://github.com/RyanJBush/Fraud-Detection-API-Risk-Dashboard/blob/d9d4209efde7e03e550cf3a8caa44ae4aba09b46/reports/heldout_results.json)

### Financial Report Analyst Agent

Built a filing analyst that answers supported questions from one Microsoft FY2024 10-K with source-linked facts, deterministic calculations, and validated citations. Unsupported questions return an explicit unresolved result.

The frozen 40-case evaluation, written by the implementer and not held out, recorded 16/16 correct values, 8/8 correct calculations, 40/40 citation-valid cases, and 24/24 appropriate non-answers.

[Repository](https://github.com/RyanJBush/Financial-Report-Analyst-Agent) · [Demo](https://github.com/RyanJBush/Financial-Report-Analyst-Agent/blob/832a2d2386c136bc407e9b4542a726d8c77f4143/docs/DEMO.md) · [Frozen evaluation](https://github.com/RyanJBush/Financial-Report-Analyst-Agent/blob/832a2d2386c136bc407e9b4542a726d8c77f4143/evaluation/results/answer_eval_release_snapshot_mode.txt)

### God's Eye View — 3D Geospatial Intelligence

Built an interactive Three.js globe and table for exploring historical earthquake records and descriptive DBSCAN groupings. The Python analysis runs locally on one frozen, hash-recorded 623-record USGS snapshot that is not redistributed. The public demo uses synthetic points.

[Repository](https://github.com/RyanJBush/Gods-Eye-View-3D-Geospatial-Intelligence) · [Public synthetic demo](https://ryanjbush.github.io/Gods-Eye-View-3D-Geospatial-Intelligence/) · [Data and analysis contract](https://github.com/RyanJBush/Gods-Eye-View-3D-Geospatial-Intelligence/blob/e62f68838f8db611be85a422fad1d1fed023d8f8/docs/contract.md) · [Passing CI run](https://github.com/RyanJBush/Gods-Eye-View-3D-Geospatial-Intelligence/actions/runs/46225354587)

### Voice-Enabled Multimodal Operations Agent

Built a local dashboard-triage prototype that uses Whisper to transcribe audio, Granite Vision to extract dashboard readings, and deterministic checks to answer questions about one supported metric at a time.

The recorded synthetic benchmark completed 12/12 typed and text-to-speech calls with schema-valid output. The linked snapshot passed 98 tests; main now passes 114 in hosted CI. The recorded model benchmark used an earlier adapter revision.

A supplementary, out-of-domain check ran the same local pipeline on 240 public-domain (CC0) human voice commands from 10 speakers. Strict word error rate was 15.8% as recorded and 28.4% with artificial noise (7.4% and 18.0% after number normalisation). 18 of 20 end-to-end runs gave the correct out-of-scope refusal; 2 timed out. 21 clips whose reference transcripts may not match the audio were not checked by listening. Human speech for the supported dashboard questions is still untested.

[Repository](https://github.com/RyanJBush/Voice-Enabled-Multimodal-Operations-Agent) · [Local demo](https://github.com/RyanJBush/Voice-Enabled-Multimodal-Operations-Agent/blob/7021e3c4d2966be41a07a2f44ab3ff4dc06c2e7b/DEMO.md) · [Recorded benchmark](https://github.com/RyanJBush/Voice-Enabled-Multimodal-Operations-Agent/blob/7021e3c4d2966be41a07a2f44ab3ff4dc06c2e7b/benchmark/REPORT-run-002.md) · [Supplementary human-speech benchmark](https://github.com/RyanJBush/Voice-Enabled-Multimodal-Operations-Agent/blob/eba4e9b07703f1c04878b006a1d500f2ce63fd21/benchmark/speech-supplementary/README.md)

### Relay

Built a local visual editor for a bounded four-node workflow (Input → Prompt Template → Model → Output). Relay supports a deterministic stub, opt-in local Ollama inference, JSON export, CLI replay, and execution traces.

The stub and local Ollama model each classified 16 of 24 cases correctly on the frozen synthetic held-out evaluation.

[Repository](https://github.com/RyanJBush/Open-Source-Visual-AI-Agent-Builder) · [Demo preview](https://github.com/RyanJBush/Open-Source-Visual-AI-Agent-Builder/blob/v0.1.0/docs/relay-demo.gif) · [Frozen evaluation](https://github.com/RyanJBush/Open-Source-Visual-AI-Agent-Builder/blob/v0.1.0/docs/evaluation.md) · [Passing CI run](https://github.com/RyanJBush/Open-Source-Visual-AI-Agent-Builder/actions/runs/44870347168)

### RAG Evaluation Arena

Built a paired evaluation of two answer policies over the same ordered retrieval results. The report shows whether each answer was correct, whether its citations supported it, and whether it abstained when evidence was insufficient.

On 12 synthetic held-out cases with a local Qwen model, the evidence-required policy passed 11/12 cases and the baseline passed 10/12. One quotation-format difference accounts for the gap. Both policies missed the same conflicting-evidence case.

[Repository](https://github.com/RyanJBush/RAG-Evaluation-Arena) · [Recorded demo report](https://github.com/RyanJBush/RAG-Evaluation-Arena/blob/d37893ee8171ff2a265e7157d29674321b1447f2/examples/qwen3-4b/report.html) · [Evaluation summary](https://github.com/RyanJBush/RAG-Evaluation-Arena/blob/d37893ee8171ff2a265e7157d29674321b1447f2/examples/qwen3-4b/summary.json)

### Multimodal AI Model from Scratch

Trained a 14,180-parameter CPU model to answer color questions about synthetic images. The evaluation compares image-and-text input with image-only and question-only models and tests what happens when either input changes.

On the frozen synthetic test set, the fused model answered 714/720 questions correctly. The stronger unimodal baseline answered 359/720 correctly. All splits used the same palette and rendering rules.

[Repository](https://github.com/RyanJBush/Multimodal-AI-Model-from-Scratch) · [Paired demo examples](https://github.com/RyanJBush/Multimodal-AI-Model-from-Scratch/blob/a7c0512581f9da718760b138e97cf9458b3613dd/recorded/run/paired-examples.png) · [Evaluation report](https://github.com/RyanJBush/Multimodal-AI-Model-from-Scratch/blob/a7c0512581f9da718760b138e97cf9458b3613dd/recorded/run/report.md)

### Smart Grid Monitoring & Forecasting

Built an offline replay for one simulated feeder. The operator report traces one-hour-ahead load forecasts to the readings available at issue time and shows telemetry gaps and voltage alerts through recovery.

On 46 common held-out targets, daily seasonal naïve forecasting had a mean absolute error of 10.13 kW, compared with 23.10 kW for persistence. The replay detected two of three labeled voltage events and produced one unmatched alert on the synthetic fixture.

[Repository](https://github.com/RyanJBush/Smart-Grid-Monitoring-and-Forecasting) · [Saved operator report](https://github.com/RyanJBush/Smart-Grid-Monitoring-and-Forecasting/blob/ecc2f94a2acf18e8307eda69f8956158265d9c1f/evidence/report.html) · [Metrics](https://github.com/RyanJBush/Smart-Grid-Monitoring-and-Forecasting/blob/ecc2f94a2acf18e8307eda69f8956158265d9c1f/evidence/summary.json)

### Self-Learning AI Agent with Persistent Memory

Built a local Python assistant that applies explicitly approved formatting preferences across process restarts. SQLite stores one active value per profile and preference, with commands to inspect, correct, and forget it.

All 24 frozen synthetic lifecycle actions passed. On eight eligible responses, memory-on applied the expected preference in 8/8 cases and memory-off in 1/8.

[Repository](https://github.com/RyanJBush/Self-Learning-AI-Agent-with-Persistent-Memory) · [Demo](https://github.com/RyanJBush/Self-Learning-AI-Agent-with-Persistent-Memory/blob/d89423fcd13a12b5510cfc707df22da02218a853/demo.py) · [Evaluation results](https://github.com/RyanJBush/Self-Learning-AI-Agent-with-Persistent-Memory/blob/d89423fcd13a12b5510cfc707df22da02218a853/evidence/summary.json)

### Secure Autonomous Code Review Platform

Built a read-only Python CLI that compares two Git commits and produces advisory AST findings tied to changed lines. Reports identify the reviewed commit, source location, rule, remediation, and analysis coverage.

On the frozen synthetic holdout, the changed-line mode found 4 of 5 expected findings. It omitted three unchanged findings that appeared in the full-file comparison. The report also records one parse error and three skipped files.

[Repository](https://github.com/RyanJBush/Secure-Autonomous-Code-Review-Platform) · [Demo report](https://github.com/RyanJBush/Secure-Autonomous-Code-Review-Platform/blob/8a181f565c1c2986bfba6750f14c60117b61ed7a/evidence/dev/changed/review.md) · [Held-out metrics](https://github.com/RyanJBush/Secure-Autonomous-Code-Review-Platform/blob/8a181f565c1c2986bfba6750f14c60117b61ed7a/evidence/metrics.json)

### Brain Tumor MRI Classification — Retrospective Benchmark

Built a retrospective comparison of a compact CNN and a training-majority baseline on three labeled brain tumor categories in contrast-enhanced T1 MRI. The benchmark partitions the dataset by recorded patient ID and scores one prediction per patient.

On the frozen internal test split of 46 recorded patients, the CNN scored 68.98% balanced accuracy, compared with 33.33% for the baseline. A fixed image-descriptor logistic regression scored 81.71% on the same patients. Its advantage over the CNN was 12.73 percentage points (paired 95% interval 3.94 to 24.07). These results apply to this retrospective dataset and split. [Aggregate comparison](https://github.com/RyanJBush/Brain-Tumor-MRI-Classification/blob/07d878d89c3d9490de1f76506121996e1af835f6/descriptor-results.json)

[Repository](https://github.com/RyanJBush/Brain-Tumor-MRI-Classification) · [Synthetic demo](https://github.com/RyanJBush/Brain-Tumor-MRI-Classification/blob/4ea0f416d426e78896e2ec376a02ed5b8de5e624/README.md#run-the-synthetic-demo) · [Aggregate results](https://github.com/RyanJBush/Brain-Tumor-MRI-Classification/blob/4ea0f416d426e78896e2ec376a02ed5b8de5e624/RESULTS.md)

### Confidence-Based Early Exit for Image Classification

Built a small PyTorch CNN with one auxiliary exit head that answers confident Fashion-MNIST images early and skips the deeper block. The full-depth baseline runs the same weights without the auxiliary head, and the exit threshold was selected on validation and committed before the recorded test evaluation.

On the 10,000-image test set, 82.7% of images exited early. Test accuracy fell from 93.47% to 92.14%, a 1.33-point drop (paired 95% interval 1.03–1.64) that missed the preset 1.0-point budget. At batch size one on a single CPU thread, median latency fell 67.4% on a Windows 11 laptop (902 to 295 µs, Intel Core i7-14650HX) and 68.3% on a cloud Xeon (1,037 to 329 µs); p95 fell 6.0% and 12.0%. Both raw timing sets reproduce their summaries, and all 38 tests passed on the laptop and on hosted Ubuntu and Windows CI.

[Repository](https://github.com/RyanJBush/Confidence-Based-Early-Exit-for-Image-Classification) · [Test metrics](https://github.com/RyanJBush/Confidence-Based-Early-Exit-for-Image-Classification/blob/bf62a5653201799784275e40f26ebe64b9705db8/results/test_metrics.json) · [Laptop latency](https://github.com/RyanJBush/Confidence-Based-Early-Exit-for-Image-Classification/blob/bf62a5653201799784275e40f26ebe64b9705db8/results/latency_windows-laptop.json) · [Cloud latency](https://github.com/RyanJBush/Confidence-Based-Early-Exit-for-Image-Classification/blob/bf62a5653201799784275e40f26ebe64b9705db8/results/latency_cloud-linux-xeon-2vcpu.json) · [Demo screenshot](https://github.com/RyanJBush/Confidence-Based-Early-Exit-for-Image-Classification/blob/bf62a5653201799784275e40f26ebe64b9705db8/docs/demo_locked_threshold.png) · [Passing CI run](https://github.com/RyanJBush/Confidence-Based-Early-Exit-for-Image-Classification/actions/runs/47947637078)

### Graph Neural Network Surrogate for Power-Grid Outage Screening

Built a pre-registered comparison of N-1 outage-screening methods on the IEEE 118-bus benchmark (PGLib-OPF): DC/LODF, an AC-informed LODF proxy, and physics-assisted gradient-boosting (GBM) and graph neural network (GNN) models that learn a correction to the proxy. An AC power-flow reference covers 35,400 simulated contingencies across 200 operating conditions, and the protocol, selected models and thresholds were frozen in Git before the test set was opened.

On 40 held-out operating conditions, the GNN caught 89.24% of overloading outages within a 50% AC-verification budget, compared with 87.65% for the AC-informed LODF comparator. The 1.59 percentage-point gain (paired 95% interval 0.85 to 2.39) missed the predefined 2-point target, and the physics-assisted GBM reached 89.51%, slightly outperforming the GNN. With a threshold calibrated on validation, the GNN sent 49.0% fewer outages to AC verification than the proxy (3,312 vs 6,500) but reached 98.78% test recall versus the proxy's 99.12%; no threshold-mode runtime reduction or real-world reliability guarantee is claimed. All 53 tests passed on hosted Ubuntu and Windows CI. [Final evaluation](https://github.com/RyanJBush/Graph-Neural-Network-Surrogate-for-Power-Grid-Outage-Screening/blob/739892cba2a7bafc08e92f75bc3dc1c13284d04d/results/final/final_evaluation.json)

[Repository](https://github.com/RyanJBush/Graph-Neural-Network-Surrogate-for-Power-Grid-Outage-Screening) · [Results and limitations](https://github.com/RyanJBush/Graph-Neural-Network-Surrogate-for-Power-Grid-Outage-Screening/blob/739892cba2a7bafc08e92f75bc3dc1c13284d04d/README.md) · [Evidence audit](https://github.com/RyanJBush/Graph-Neural-Network-Surrogate-for-Power-Grid-Outage-Screening/blob/739892cba2a7bafc08e92f75bc3dc1c13284d04d/docs/FINAL_AUDIT.md) · [Recall vs budget](https://github.com/RyanJBush/Graph-Neural-Network-Surrogate-for-Power-Grid-Outage-Screening/blob/739892cba2a7bafc08e92f75bc3dc1c13284d04d/docs/figures/recall_vs_budget.png) · [Passing CI run](https://github.com/RyanJBush/Graph-Neural-Network-Surrogate-for-Power-Grid-Outage-Screening/actions/runs/48662138106)

### Acoustic Source Localization with a Simulated Microphone Array

Built a reproducible Python DSP benchmark that estimates the direction of one sound source with a simulated four-microphone array (8 cm square, 16 kHz). It compares three established estimators, cross-correlation and GCC-PHAT each with a least-squares direction solver and SRP-PHAT joint spatial scoring, plus a diagnostic exact-TDOA oracle, across 3,960 simulated observations in calibrated reverberant rooms with controlled noise. The protocol, estimator settings and success thresholds were frozen privately in Git before validation and held-out evaluation.

On 24 held-out room groups (2,160 observations, 8,640 predictions), scored once, SRP-PHAT did not demonstrate a meaningful accuracy advantage over conventional cross-correlation: mean absolute error was 4.098° versus 4.119°, a 0.021° improvement (paired 95% interval −0.267° to +0.291°) that missed the predefined 15% and 1° targets. Across 5,760 verified timing records on a Windows 11 laptop (Intel Core i7-14650HX, single thread), SRP-PHAT's p95 latency was about 1.92 ms per call. All 154 tests passed on hosted Ubuntu and Windows CI. [Final statistics](https://github.com/RyanJBush/Acoustic-Source-Localization-with-a-Simulated-Microphone-Array/blob/37283423e71e930796444fe25347c29e49f62a1f/results/final/final_statistics.json)

[Repository](https://github.com/RyanJBush/Acoustic-Source-Localization-with-a-Simulated-Microphone-Array) · [Results and limitations](https://github.com/RyanJBush/Acoustic-Source-Localization-with-a-Simulated-Microphone-Array/blob/37283423e71e930796444fe25347c29e49f62a1f/README.md) · [Provenance](https://github.com/RyanJBush/Acoustic-Source-Localization-with-a-Simulated-Microphone-Array/blob/37283423e71e930796444fe25347c29e49f62a1f/docs/PROVENANCE.md) · [Paired room-group differences](https://github.com/RyanJBush/Acoustic-Source-Localization-with-a-Simulated-Microphone-Array/blob/37283423e71e930796444fe25347c29e49f62a1f/docs/figures/fig4_paired_group_difference.png) · [Timing records](https://github.com/RyanJBush/Acoustic-Source-Localization-with-a-Simulated-Microphone-Array/blob/37283423e71e930796444fe25347c29e49f62a1f/results/bench/bench_m2a_raw.csv) · [Passing CI run](https://github.com/RyanJBush/Acoustic-Source-Localization-with-a-Simulated-Microphone-Array/actions/runs/48920369594)
