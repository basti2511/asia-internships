"""Setzt den Status einer Zelle in work_queue.csv. Die Anzahl wird aus der Datenbank gezählt.

  python3 scripts/set_cell.py SG_tech_software done
  python3 scripts/set_cell.py SG_institutions exhausted "nur 12 belegbare Einrichtungen"
"""
import csv
import sys
from common import QUEUE_PATH, db

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cell, status = sys.argv[1], sys.argv[2]
    note = sys.argv[3] if len(sys.argv) > 3 else ""
    if status not in ("open", "in_progress", "done", "exhausted"):
        sys.exit("Status muss open, in_progress, done oder exhausted sein")
    with open(QUEUE_PATH, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    hit = [r for r in rows if r["cell"] == cell]
    if not hit:
        sys.exit(f"Zelle {cell} nicht gefunden")
    r = hit[0]
    n = db().execute("""SELECT COUNT(DISTINCT c.company_id) FROM companies c JOIN locations l USING(company_id)
                        WHERE l.country=? AND c.sector=? AND c.status!='excluded'""", (r["country"], r["sector"])).fetchone()[0]
    r["status"], r["count"] = status, n
    if note:
        r["note"] = note
    with open(QUEUE_PATH, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    print(f"{cell}: {status}, {n} Firmen")
