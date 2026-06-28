# ExTYPE supplementary repository

This repository is a review/release template for **ExTYPE: A Hybrid Expert-Guided Framework for Type-Aware and Reliable Structured Extraction from Safety-Critical Short Messages**.

ExTYPE treats reliable extraction as **contract-bounded record construction**. A processed message is represented as a pair of prior signal and free-text evidence. A learned router predicts the message type, the predicted type activates a type-specific schema contract, the contract is compiled into schema-conditioned generation instructions, and the generated candidate record is checked by deterministic validation and conservative repair.

## What is included

- `src/extype/`: lightweight reproducibility code for JSONL I/O, parser adapters, schema-contract lookup, contract validation, and metric computation.
- `scripts/`: command-line utilities for release-data validation, contract-validation smoke tests, identity-prediction scoring tests, and JSONL split generation.
- `schemas/`: released lightweight schema contracts for seven NOTAM types and four auxiliary aviation meteorological message families.
- `prompts/`: schema-conditioned prompt templates.
- `data/released/`: candidate released sample data. Review data-use permissions before public upload.
- `examples/`: small demo inputs.
- `docs/`: reproducibility statement, data-card notes, and release checklist.
- `results/`: paper-facing result table placeholders.

## Data availability

The complete raw NOTAM corpus used in the paper is not included because it may be subject to data-use restrictions. This repository instead provides a partial released NOTAM sample and an auxiliary aviation meteorological message sample to support inspection of the data format, schema contracts, validation procedure, and evaluation scripts.

Before making the repository public, confirm that the released sample files are permitted for redistribution. If public redistribution is not allowed, remove `data/released/*.jsonl` and keep only `examples/`, schema contracts, scripts, and aggregate statistics.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python scripts/validate_release_data.py --data-dir data/released --write-index
python scripts/run_contract_validation_demo.py --input examples/notam_demo.jsonl --schema-dir schemas --output outputs/notam_demo_validated.jsonl
python scripts/make_identity_predictions.py --input examples/notam_demo.jsonl --output outputs/notam_demo_identity_pred.jsonl
python scripts/evaluate_predictions.py --gold examples/notam_demo.jsonl --pred outputs/notam_demo_identity_pred.jsonl --schema-dir schemas
```

The identity-prediction step is only a smoke test for the evaluation scripts. It should not be reported as a model result.

## Expected data format

Each JSONL record should contain at least:

```json
{
  "id": "NOTAM_SAMPLE_00001",
  "message_type": "NOTAM",
  "label": "Type-A",
  "raw_text": "...",
  "evidence_text": "...",
  "target_json": { }
}
```

Auxiliary weather records use `message_type` values such as `METAR`, `SPECI`, `TAF`, or `SIGMET`.

## Reproducibility boundary

This release supports reproducibility of preprocessing inspection, schema-contract validation, conservative materialization checks, released-sample scoring, and prompt/schema inspection. Full closed-corpus reproduction of the reported NOTAM benchmark requires access to the restricted raw corpus and trained model checkpoints under the same conditions as the original study.

## Suggested citation

Use the paper citation after publication. During review, cite this repository only as anonymous supplementary material if double-blind policy applies.
