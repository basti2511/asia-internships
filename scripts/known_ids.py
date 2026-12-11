"""Listet bereits erfasste company_ids (optional nur für ein Land), damit Sammler sie überspringen."""
import sys
from common import db

if __name__ == "__main__":
    con = db()
    if len(sys.argv) > 1:
        q = "SELECT DISTINCT c.company_id, c.name_en FROM companies c JOIN locations l USING(company_id) WHERE l.country = ? ORDER BY 1"
        rows = con.execute(q, (sys.argv[1].upper(),)).fetchall()
    else:
        rows = con.execute("SELECT company_id, name_en FROM companies ORDER BY 1").fetchall()
    for r in rows:
        print(f"{r['company_id']}\t{r['name_en']}")
    print(f"# {len(rows)} bekannt", file=sys.stderr)
