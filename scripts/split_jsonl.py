#!/usr/bin/env python
from __future__ import annotations

import argparse
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from extype.data_io import read_jsonl, write_jsonl


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--label-key", default="label")
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()
    groups = defaultdict(list)
    for row in read_jsonl(args.input):
        groups[row.get(args.label_key, row.get("message_type", "unknown"))].append(row)
    rng = random.Random(args.seed)
    train = []; val = []; test = []
    for rows in groups.values():
        rng.shuffle(rows)
        n = len(rows)
        n_train = int(n * 0.6)
        n_val = int(n * 0.2)
        train += rows[:n_train]
        val += rows[n_train:n_train+n_val]
        test += rows[n_train+n_val:]
    out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)
    write_jsonl(out / "train.jsonl", train)
    write_jsonl(out / "val.jsonl", val)
    write_jsonl(out / "test.jsonl", test)
    print({"train": len(train), "val": len(val), "test": len(test)})

if __name__ == "__main__":
    main()
