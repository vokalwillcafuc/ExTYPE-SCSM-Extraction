# Data directory

This directory contains candidate released sample files for ExTYPE.

## Files

- `released/notam_partial_3500.jsonl`: partial NOTAM sample with seven type labels.
- `released/notam_train.jsonl`, `released/notam_val.jsonl`, `released/notam_test.jsonl`: suggested 6:2:2 split over the released NOTAM sample.
- `released/aviation_weather_public_eval_4000.jsonl`: auxiliary aviation meteorological sample covering METAR, SPECI, TAF, and SIGMET.
- `released/weather_train.jsonl`, `released/weather_val.jsonl`, `released/weather_test.jsonl`: suggested split over the auxiliary weather sample.
- `data_index.json`: record counts and SHA256 checksums.

## Important release warning

Do not publish these files until the original data-use permissions have been checked. If the full or partial samples cannot be redistributed, publish only aggregate statistics, synthetic examples, annotation guidelines, schema contracts, and scripts.
