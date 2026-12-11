"""Exportiert CSV-Dateien nach exports/: alle Firmen, je Land, und die Shortlist (falls Scores vorhanden)."""
import csv
from common import ROOT, db

QUERY = """
SELECT l.country, c.sector, c.company_type, c.name_en, c.company_id, c.website, l.city, l.function AS location_function,
       c.size_class, c.status, p.internship_exists, p.careers_url, p.internship_url, p.paid, p.work_language,
       p.visa_support, p.english_workplace, p.german_link, p.application_window, c.last_verified,
       (SELECT url FROM sources s WHERE s.company_id=c.company_id ORDER BY source_id LIMIT 1) AS first_source
FROM companies c
JOIN locations l USING(company_id)
LEFT JOIN programs p ON p.company_id=c.company_id AND p.country=l.country AND p.program_type='internship'
WHERE c.status != 'excluded'
GROUP BY c.company_id, l.country
ORDER BY l.country, c.sector, c.name_en
"""


def write(path, rows):
    if not rows:
        return 0
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    return len(rows)


if __name__ == "__main__":
    con = db()
    out = ROOT / "exports"
    out.mkdir(exist_ok=True)
    rows = [dict(r) for r in con.execute(QUERY)]
    print(f"alle_firmen.csv: {write(out / 'alle_firmen.csv', rows)} Zeilen")
    for country in sorted({r["country"] for r in rows}):
        n = write(out / f"firmen_{country}.csv", [r for r in rows if r["country"] == country])
        print(f"firmen_{country}.csv: {n}")
    v = con.execute("SELECT MAX(profile_version) FROM scores").fetchone()[0]
    if v:
        top = [dict(r) for r in con.execute("""
            SELECT s.score, s.country, c.name_en, c.sector, c.company_type, s.flags, s.reason,
                   p.internship_url, p.careers_url, c.website
            FROM scores s JOIN companies c USING(company_id)
            LEFT JOIN programs p ON p.company_id=s.company_id AND p.country=s.country
            WHERE s.profile_version=? AND s.excluded=0
            GROUP BY s.company_id, s.country
            ORDER BY s.score DESC LIMIT 100""", (v,))]
        print(f"shortlist_top100.csv: {write(out / 'shortlist_top100.csv', top)} (Profil v{v})")
