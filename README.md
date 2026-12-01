# ci-triage-benchmark

Controlled CI failure injection benchmark for evaluating CI diagnosis agents.

## Local baseline

Use Python 3.12, matching GitHub Actions:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
APP_API_KEY=test-key .venv/bin/python -m pytest tests/ -v
```

Expected: 12 passing tests. The API client only prepares requests; tests do not
send network requests. APP_API_KEY is deliberately provided by the caller,
and test-key is a dummy value.

CI runs on every push and supports manual dispatch. Both local and CI tests
use an isolated virtual environment so preinstalled packages cannot mask
missing dependencies.

## Baseline lifecycle

Only after local tests and the GitHub Actions run for the same commit pass,
tag that commit baseline-v1 and push the tag. Create each independent
experiment branch from baseline-v1. Never merge fault branches into main.

This repository contains experimental code and tests only. Frozen fixtures,
ground truth, evidence degradation, and scoring belong in the separate
CI Failure Triage Agent project.
