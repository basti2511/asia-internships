"""Prüft die Datenbank auf Regelverstöße. Exit-Code 1 bei Fehlern."""
import sys
from common import db, taxonomy

if __name__ == "__main__":
    tax = taxonomy()
    con = db()
    errors = []

    def check(sql, msg, args=()):
        rows = con.execute(sql, args).fetchall()
        if rows:
            errors.append(f"{msg}: {len(rows)} (z. B. {', '.join(str(r[0]) for r in rows[:5])})")

    check("SELECT company_id FROM companies c WHERE NOT EXISTS (SELECT 1 FROM sources s WHERE s.company_id=c.company_id)",
          "Firmen ohne Quelle")
    check("SELECT company_id FROM companies c WHERE NOT EXISTS (SELECT 1 FROM locations l WHERE l.company_id=c.company_id)",
          "Firmen ohne Standort in Asien")
    sectors = list(tax["sectors"])
    check(f"SELECT company_id FROM companies WHERE sector NOT IN ({','.join('?'*len(sectors))})",
          "Unbekannter Bereich", sectors)
    countries = list(tax["countries"])
    check(f"SELECT company_id FROM locations WHERE country NOT IN ({','.join('?'*len(countries))})",
          "Unbekanntes Land", countries)
    types = tax["company_types"]
    check(f"SELECT company_id FROM companies WHERE company_type NOT IN ({','.join('?'*len(types))})",
          "Unbekannter Unternehmenstyp", types)
    check("SELECT company_id FROM companies WHERE status='excluded' AND (exclude_reason IS NULL OR exclude_reason='')",
          "Ausgeschlossen ohne Grund")

    n = con.execute("SELECT COUNT(*) FROM companies").fetchone()[0]
    rej = con.execute("SELECT COUNT(*) FROM rejects").fetchone()[0]
    if errors:
        print("FEHLER:")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print(f"OK: {n} Firmen, keine Regelverstöße ({rej} abgelehnte Zeilen in rejects)")
