#!/usr/bin/env python
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

REQUIRED = {"id", "message_type", "raw_text", "target_json"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def validate_file(path: Path) -> dict:
    n = 0
    ids = set()
    errors = []
    with path.open("r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip():
                continue
            n += 1
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{line_no}: invalid JSON: {exc}")
                continue
            missing = REQUIRED - set(row)
            if missing:
                errors.append(f"{line_no}: missing fields {sorted(missing)}")
            rid = row.get("id")
            if rid in ids:
                errors.append(f"{line_no}: duplicate id {rid}")
            ids.add(rid)
            if not isinstance(row.get("target_json"), dict):
                errors.append(f"{line_no}: target_json must be an object")
    return {"file": str(path), "records": n, "sha256": sha256(path), "errors": errors[:20], "error_count": len(errors)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="data/released")
    parser.add_argument("--write-index", action="store_true")
    args = parser.parse_args()
    data_dir = Path(args.data_dir)
    reports = [validate_file(p) for p in sorted(data_dir.glob("*.jsonl"))]
    print(json.dumps(reports, indent=2, ensure_ascii=False))
    if args.write_index:
        out = data_dir.parent / "data_index.json"
        out.write_text(json.dumps({"released_files": reports}, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Wrote {out}")
    if any(r["error_count"] for r in reports):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
