#!/usr/bin/env python
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from extype.data_io import read_jsonl, write_jsonl


def main() -> None:
    parser = argparse.ArgumentParser(description="Create prediction_json=target_json for scoring-script smoke tests.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    rows = []
    for row in read_jsonl(args.input):
        rows.append({"id": row["id"], "prediction_json": row.get("target_json", {})})
    write_jsonl(args.output, rows)
    print(f"Wrote {len(rows)} rows to {args.output}")

if __name__ == "__main__":
    main()
