"""Zeigt den Fortschritt: Warteschlange, Firmen je Land und Status."""
import csv
from collections import Counter
from common import QUEUE_PATH, db

if __name__ == "__main__":
    if QUEUE_PATH.exists():
        with open(QUEUE_PATH, encoding="utf-8") as f:
            q = list(csv.DictReader(f))
        c = Counter(r["status"] for r in q)
        print("Zellen:", ", ".join(f"{k} {v}" for k, v in sorted(c.items())), f"(gesamt {len(q)})")
        nxt = [r["cell"] for r in q if r["status"] == "open"][:5]
        if nxt:
            print("Nächste offene Zellen:", ", ".join(nxt))
    con = db()
    print("\nFirmen nach Status:")
    for r in con.execute("SELECT status, COUNT(*) n FROM companies GROUP BY status ORDER BY n DESC"):
        print(f"  {r['status']:<10} {r['n']}")
    print("\nStandorte je Land (Firmen):")
    for r in con.execute("SELECT country, COUNT(DISTINCT company_id) n FROM locations GROUP BY country ORDER BY n DESC"):
        print(f"  {r['country']}  {r['n']}")
    p = con.execute("SELECT COUNT(*), SUM(internship_exists='yes'), SUM(verified) FROM programs").fetchone()
    print(f"\nProgramme geprüft: {p[0]}, davon Praktikum belegt: {p[1] or 0}, verifiziert: {p[2] or 0}")
