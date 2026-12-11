"""Erstellt die nächste Batch-Datei für enricher oder scorer.

  python3 scripts/next_batch.py enrich 25   -> Firmen mit Status candidate
  python3 scripts/next_batch.py score 50    -> Firmen mit Status verified
Optional drittes Argument: Ländercode, z. B. SG.
"""
import json
import sys
from common import ROOT, db

if __name__ == "__main__":
    kind = sys.argv[1] if len(sys.argv) > 1 else "enrich"
    size = int(sys.argv[2]) if len(sys.argv) > 2 else 25
    country = sys.argv[3].upper() if len(sys.argv) > 3 else None
    status = {"enrich": "candidate", "score": "verified"}[kind]
    con = db()
    q = """SELECT c.company_id, c.name_en, c.website, c.sector, c.company_type, c.size_class, l.country
           FROM companies c JOIN locations l USING(company_id)
           WHERE c.status = ?"""
    args = [status]
    if country:
        q += " AND l.country = ?"
        args.append(country)
    if kind == "enrich":
        q += " AND NOT EXISTS (SELECT 1 FROM programs p WHERE p.company_id = c.company_id AND p.country = l.country)"
    q += " GROUP BY c.company_id, l.country ORDER BY l.country, c.sector LIMIT ?"
    args.append(size)
    rows = [dict(r) for r in con.execute(q, args)]
    if kind == "score":
        for r in rows:
            p = con.execute("SELECT * FROM programs WHERE company_id=? AND country=?", (r["company_id"], r["country"])).fetchone()
            r["program"] = dict(p) if p else None
    if not rows:
        print("Nichts mehr offen.")
        sys.exit(0)
    out_dir = ROOT / "staging" / "batches"
    out_dir.mkdir(parents=True, exist_ok=True)
    n = len(list(out_dir.glob(f"{kind}_*.json"))) + 1
    path = out_dir / f"{kind}_{n:04d}.json"
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{path.relative_to(ROOT)} ({len(rows)} Einträge)")
