import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
data = json.loads((root / "checklisten.json").read_text(encoding="utf-8"))
assert len(data) == 7
for item in data:
    for key in ("id", "titel", "gewerk", "folgegewerk", "norm", "felder", "foto_hinweis"):
        assert item.get(key), f"Missing {key} in {item}"
    md = root / "vorlagen" / f"{item['id']}.md"
    assert md.exists(), f"Missing markdown template {md}"

with (root / "checklisten.csv").open("r", encoding="utf-8", newline="") as f:
    rows = list(csv.reader(f))
assert len(rows) == 8, f"Expected header + 7 rows, got {len(rows)}"
print("OK: 7 bau checklists validated (JSON, CSV, Markdown).")
