from __future__ import annotations

import re
from typing import Dict, Any


def parse_notam_qe(raw_text: str) -> Dict[str, Any]:
    """Deterministic NOTAM adapter: extract a compact Q cue and Item E evidence."""
    q_match = re.search(r"Q\)\s*([^\n\r]+)", raw_text or "")
    e_match = re.search(r"E\)\s*(.*)", raw_text or "", flags=re.S)
    q_text = q_match.group(1).strip() if q_match else ""
    e_text = e_match.group(1).strip().rstrip(")") if e_match else ""
    q_code = ""
    # ICAO Q-line often contains /QXXXX/; retain the four-letter code if available.
    m = re.search(r"/Q([A-Z0-9]{4})/", q_text)
    if m:
        q_code = m.group(1)
    return {"prior_signal": q_code or q_text, "evidence_text": e_text}


def parse_weather(raw_text: str) -> Dict[str, Any]:
    """Generic adapter for auxiliary aviation meteorological messages."""
    text = " ".join((raw_text or "").split())
    return {"prior_signal": text.split()[0] if text else "", "evidence_text": text}
