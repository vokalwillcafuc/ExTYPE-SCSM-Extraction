# Reproducibility statement

This repository is designed to make the ExTYPE workflow inspectable even when the complete raw corpus and trained checkpoints cannot be released.

Reproducible with this repository:

- JSONL data-format inspection.
- Released-sample validation.
- Schema-contract lookup.
- Deterministic contract checking.
- Materialization checks.
- Micro P/R/F1 scoring over JSON field-value facts.
- SCR/RMR-style checks on released predictions.
- Prompt/schema inspection.

Not fully reproduced without restricted resources:

- Full 25,341-sample NOTAM benchmark training/evaluation.
- RoBERTa/BiCAF type-router training.
- Qwen LoRA fine-tuning.
- Closed-corpus comparisons with all baselines.

Recommended reviewer-facing phrasing:

> We release code, schema contracts, prompt templates, annotation guidelines, aggregate result tables, and partial released samples. The full raw NOTAM corpus and trained checkpoints are not included because they are subject to data-use and storage restrictions.
