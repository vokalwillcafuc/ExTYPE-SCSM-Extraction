#!/usr/bin/env python
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from extype.data_io import read_jsonl, write_jsonl
from extype.schema_registry import load_contracts, get_contract
from extype.validator import validate_record, materializable


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate released targets as candidate ExTYPE records.")
    parser.add_argument("--input", default="examples/notam_demo.jsonl")
    parser.add_argument("--schema-dir", default="schemas")
    parser.add_argument("--output", default="outputs/demo_validated.jsonl")
    args = parser.parse_args()

    contracts = load_contracts(args.schema_dir)
    rows = []
    for row in read_jsonl(args.input):
        contract = get_contract(row, contracts)
        pred = row.get("prediction_json", row.get("target_json", {}))
        if contract is None:
            ok, errors = False, ["no matching contract"]
        else:
            ok, errors = validate_record(pred, contract)
        rows.append({
            "id": row.get("id"),
            "message_type": row.get("message_type"),
            "label": row.get("label"),
            "accepted": ok,
            "materializable": materializable(pred),
            "errors": errors,
            "prediction_json": pred if ok else None,
        })
    write_jsonl(args.output, rows)
    total = len(rows)
    accepted = sum(1 for r in rows if r["accepted"])
    materialized = sum(1 for r in rows if r["materializable"])
    print(json.dumps({"records": total, "accepted": accepted, "SCR_like": accepted / total if total else 0, "RMR_like": materialized / total if total else 0, "output": args.output}, indent=2))


if __name__ == "__main__":
    main()
