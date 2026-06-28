from __future__ import annotations

from typing import Any, Dict, Iterable, Tuple


def flatten_json(value: Any, prefix: str = "") -> set[Tuple[str, str]]:
    """Flatten a JSON-like object into path/value facts for micro P/R/F1."""
    facts: set[Tuple[str, str]] = set()
    if isinstance(value, dict):
        for k, v in value.items():
            new_prefix = f"{prefix}.{k}" if prefix else str(k)
            facts |= flatten_json(v, new_prefix)
    elif isinstance(value, list):
        for i, item in enumerate(value):
            facts |= flatten_json(item, f"{prefix}[{i}]")
    else:
        facts.add((prefix, "null" if value is None else str(value)))
    return facts


def prf1(gold_rows: Iterable[Dict[str, Any]], pred_rows: Iterable[Dict[str, Any]]) -> Dict[str, float]:
    gold_by_id = {r["id"]: r for r in gold_rows}
    pred_by_id = {r["id"]: r for r in pred_rows}
    tp = fp = fn = 0
    for rid, gold in gold_by_id.items():
        g = flatten_json(gold.get("target_json", {}))
        p = flatten_json(pred_by_id.get(rid, {}).get("prediction_json", {}))
        tp += len(g & p)
        fp += len(p - g)
        fn += len(g - p)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": precision, "recall": recall, "f1": f1, "tp": tp, "fp": fp, "fn": fn}
