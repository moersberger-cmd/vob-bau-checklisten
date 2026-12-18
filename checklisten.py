"""Zero-dependency loader for German VOB/DIN construction site checklists before cover-up."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_DATA_PATH = Path(__file__).resolve().parent / "checklisten.json"


def load_checklisten() -> list[dict[str, Any]]:
    """Return all 7 construction inspection checklists (SHK, VDE, DIN 18534, CM, DIN 1946-6, Brandschutz, DIN 18202)."""
    with _DATA_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def list_ids() -> list[str]:
    """Return all checklist IDs."""
    return [item["id"] for item in load_checklisten()]


def get_checkliste(checklist_id: str) -> dict[str, Any] | None:
    """Lookup a checklist by ID (e.g. 'druck', 'vde', 'abdichtung', 'cm')."""
    needle = checklist_id.strip().lower()
    for item in load_checklisten():
        if item["id"].lower() == needle:
            return item
    return None


def find_by_gewerk(query: str) -> list[dict[str, Any]]:
    """Case-insensitive search across gewerk, folgegewerk, titel and norm."""
    q = query.strip().lower()
    if not q:
        return load_checklisten()
    return [
        item
        for item in load_checklisten()
        if q in item.get("gewerk", "").lower()
        or q in item.get("folgegewerk", "").lower()
        or q in item.get("titel", "").lower()
        or q in item.get("norm", "").lower()
    ]
