# Annotation guidelines for ExTYPE released samples

## NOTAM annotation scope

Annotation focuses on the evidence-bearing NOTAM Item E. Standard coded fields and item markers may be retained as context, but schema-aware facts should be grounded in the evidence segment.

## Two-stage annotation workflow

1. Evidence marking: identify operational mentions in the evidence segment and preserve their textual boundary when possible.
2. Schema normalization: map evidence-supported mentions into the fields of the activated type-specific schema contract.

## General rules

- Do not infer missing operational facts.
- Use `null` for absent optional values when the schema permits explicit missingness.
- Normalize deterministic variants only with predefined dictionaries or unambiguous format rules.
- Multiple supported values may be represented as lists.
- Unsupported values should not be filled.
- If a required field cannot be grounded, the record should be marked invalid or rejected rather than guessed.

## Seven NOTAM categories

- Type-A: Aerodrome and runway availability.
- Type-B: Maneuvering area constraints.
- Type-C: CNS/ATM and NAVAID serviceability.
- Type-D: Airspace and route restrictions.
- Type-E: Procedure and minima amendments.
- Type-F: Weather and surface conditions.
- Type-G: Operational advisories.
