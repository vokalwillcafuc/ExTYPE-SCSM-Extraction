# Data card for released ExTYPE samples

## Purpose

The released samples are intended to support transparency and reproducibility inspection for type-aware, schema-conditioned structured extraction from safety-critical short messages.

## Main NOTAM sample

The NOTAM sample contains records with raw message text, type label, extracted evidence segment, model input, and schema-aligned target JSON. It is a partial release and does not replace the full closed benchmark used in the paper.

## Auxiliary aviation weather sample

The auxiliary sample contains METAR, SPECI, TAF, and SIGMET records with raw text and structured target JSON. It is intended to support cross-message validation and schema adaptation studies.

## Known limitations

- The released sample may not reproduce the distribution of the full closed corpus.
- The auxiliary weather messages are generally more regular than NOTAMs.
- Full model reproduction requires trained checkpoints and the restricted full corpus.
- Public redistribution must be checked against the original data-use terms.
