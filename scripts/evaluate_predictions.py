#!/usr/bin/env python
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from extype.data_io import read_jsonl
from extype.metrics import prf1
from extype.schema_registry import load_contracts, get_contract
from extype.validator import validate_record, materializable


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gold", required=True)
    parser.add_argument("--pred", required=True, help="JSONL with id and prediction_json")
    parser.add_argument("--schema-dir", default="schemas")
    args = parser.parse_args()

    gold = list(read_jsonl(args.gold))
    pred = list(read_jsonl(args.pred))
    metrics = prf1(gold, pred)

    contracts = load_contracts(args.schema_dir)
    pred_by_id = {r["id"]: r for r in pred}
    scr_count = rmr_count = 0
    for row in gold:
        p = pred_by_id.get(row["id"], {}).get("prediction_json", {})
        contract = get_contract(row, contracts)
        ok, _ = validate_record(p, contract or {})
        scr_count += int(ok)
        rmr_count += int(materializable(p))
    n = len(gold)
    metrics["SCR"] = scr_count / n if n else 0.0
    metrics["RMR"] = rmr_count / n if n else 0.0
    print(json.dumps(metrics, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
