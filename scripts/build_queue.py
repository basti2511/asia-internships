"""Erzeugt work_queue.csv: eine Zeile pro Land × Bereich. Bestehende Status bleiben erhalten."""
import csv
from common import QUEUE_PATH, taxonomy

FIELDS = ["cell", "country", "sector", "priority", "status", "count", "note"]

if __name__ == "__main__":
    tax = taxonomy()
    old = {}
    if QUEUE_PATH.exists():
        with open(QUEUE_PATH, encoding="utf-8") as f:
            old = {r["cell"]: r for r in csv.DictReader(f)}
    rows = []
    order = {c: i for i, c in enumerate(tax["countries"])}  # Reihenfolge wie in taxonomy.yaml
    for c, meta in tax["countries"].items():
        for s in tax["sectors"]:
            cell = f"{c}_{s}"
            prev = old.get(cell, {})
            rows.append({
                "cell": cell, "country": c, "sector": s,
                "priority": meta.get("priority", 3),  # Priorität immer aus taxonomy.yaml
                "status": prev.get("status", "open"),
                "count": prev.get("count", 0),
                "note": prev.get("note", ""),
            })
    rows.sort(key=lambda r: (int(r["priority"]), order[r["country"]], r["sector"]))
    with open(QUEUE_PATH, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} Zellen in {QUEUE_PATH.name}")
