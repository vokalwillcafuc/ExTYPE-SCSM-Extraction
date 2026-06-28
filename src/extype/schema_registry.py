from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Optional


def load_contracts(schema_dir: str | Path) -> Dict[str, Dict[str, Any]]:
    """Load JSON schema-contract files.

    Keys are normalized contract identifiers and aliases such as Type-A or METAR.
    """
    schema_dir = Path(schema_dir)
    contracts: Dict[str, Dict[str, Any]] = {}
    for path in sorted(schema_dir.rglob("*.json")):
        with path.open("r", encoding="utf-8") as f:
            contract = json.load(f)
        aliases = {path.stem, contract.get("contract_id", path.stem)}
        if contract.get("type"):
            aliases.add(str(contract["type"]))
        if contract.get("message_family"):
            aliases.add(str(contract["message_family"]))
        for alias in aliases:
            contracts[normalize_key(alias)] = contract
    return contracts


def normalize_key(value: str) -> str:
    return value.strip().lower().replace(" ", "_").replace("-", "_")


def get_contract(row: Dict[str, Any], contracts: Dict[str, Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    for key in [row.get("label"), row.get("message_type"), row.get("type")]:
        if key is None:
            continue
        hit = contracts.get(normalize_key(str(key)))
        if hit is not None:
            return hit
    return None
