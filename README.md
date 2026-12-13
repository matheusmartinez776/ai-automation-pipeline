# AI Automation Pipeline

AI-assisted educational support-ticket triage workflow. Fictional tickets only. Produces routing suggestions, not actual assignments or automated decisions.

## Business problem
Reduce repetitive triage work and flag potentially urgent requests for human review.

## Architecture
CSV ingestion → field validation and duplicate detection → keyword baseline → optional LLM category suggestion → deterministic priority and team mapping → human review flag → CSV and JSON reports.

## Run
Python 3.12.16:
```sh
pip install -r requirements.txt
python -m unittest discover -s tests -v
python pipeline.py
python evaluate.py
```
Optional: configure LLM_API_KEY, LLM_MODEL and optionally LLM_BASE_URL (trusted endpoint), then run python pipeline.py --llm. Never commit credentials. External mode sends subject and description to the provider and may incur costs. Use synthetic data only.

## Outputs
triage.csv, summary.json, rejected.json, and CI evaluation.json. Matched keywords are extracted signals, not semantic entity extraction.

## Evaluation
12 authored synthetic cases; expected labels are not supplied to the classifier. Verified [CI #4](https://github.com/matheusmartinez776/ai-automation-pipeline/actions/runs/49052766787): 15/15 tests passed; 12/12 classifications correct, 4 high priority, 6 flagged for human review, zero rejected. All five Python packages are version-pinned; pip check passed. Package hashes and runner image are not pinned. Pattern filtering and CSV schema validation were added; these are not production security guarantees. Tests use mocked LLM responses; no live model performance claims. Keyword rules are not robust to paraphrases or negation. Critical keyword checks bypass the LLM; all LLM suggestions require review. No external ticketing system is modified. Prompt injection can still influence suggestions. No production SLA, savings or security claims.


## Verified results

[![CI](https://github.com/matheusmartinez776/ai-automation-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/matheusmartinez776/ai-automation-pipeline/actions/workflows/ci.yml)

![Ticket categories](docs/charts/categories.svg)

![Operational indicators](docs/charts/review-priority.svg)

[Evaluation summary](docs/evaluation.json) | [Architecture diagram](docs/architecture.md)

Security and technical tickets account for half of the synthetic sample; half of tickets are flagged for review. These are demonstration metrics, not measured productivity savings.
