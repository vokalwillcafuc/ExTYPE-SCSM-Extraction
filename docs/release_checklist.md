# GitHub release checklist

- [ ] Remove private raw data.
- [ ] Remove model checkpoints unless explicitly intended and permitted.
- [ ] Remove API keys, local paths, and `config.yaml`.
- [ ] Confirm whether `data/released/*.jsonl` can be redistributed.
- [ ] Run `python scripts/validate_release_data.py --data-dir data/released --write-index`.
- [ ] Confirm examples run successfully.
- [ ] Replace `LICENSE_REVIEW_ONLY.txt` with an appropriate license.
- [ ] Add a GitHub release tag, e.g., `v0.1.0-review`.
- [ ] If the venue uses double-blind review, do not use a personal GitHub account or identifiable repository URL during review.
