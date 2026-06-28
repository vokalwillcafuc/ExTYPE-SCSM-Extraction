from __future__ import annotations

from typing import Any, Dict, List, Tuple


def validate_record(record: Any, contract: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """Lightweight deterministic contract check for released samples.

    The full ExTYPE implementation can include value domains, dependencies,
    relation slots, normalization dictionaries, and evidence-support checks.
    This released version verifies parseability, object structure, field inventory,
    and required top-level fields so readers can reproduce SCR/RMR-style checks.
    """
    errors: List[str] = []
    if not isinstance(record, dict):
        return False, ["record is not a JSON object"]

    allowed = set(contract.get("admissible_top_level_fields", []))
    required = set(contract.get("required_top_level_fields", []))
    keys = set(record.keys())

    if allowed:
        extra = sorted(keys - allowed)
        if extra:
            errors.append(f"inadmissible top-level fields: {extra}")

    missing = sorted(required - keys)
    if missing:
        errors.append(f"missing required top-level fields: {missing}")

    return len(errors) == 0, errors


def materializable(record: Any) -> bool:
    return isinstance(record, dict) and len(record) > 0
