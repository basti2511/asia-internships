"""Führt Agenten-Ergebnisse aus staging/ in data/companies.db zusammen.

  python3 scripts/merge.py collect              alle neuen Dateien in staging/collect/
  python3 scripts/merge.py enrich               alle neuen Dateien in staging/enrich/
  python3 scripts/merge.py verify enrich_0001   Batch nach bestandenem verifier als verified markieren
  python3 scripts/merge.py scores               alle neuen Dateien in staging/scores/

Ungültige Zeilen landen in der Tabelle rejects, nichts wird stillschweigend angelegt.
Bereits verarbeitete Dateien stehen in staging/merged.txt und werden übersprungen.
"""
import json
import re
import sys
from datetime import date
from common import ROOT, db, norm_id, read_jsonl, taxonomy

TAX = taxonomy()
YNU = set(TAX["yes_no_unknown"])
MERGED = ROOT / "staging" / "merged.txt"
URL_RE = re.compile(r"^https?://[^\s/]+\.[^\s]+")


def done_files():
    return set(MERGED.read_text().split()) if MERGED.exists() else set()


def mark_done(name):
    with open(MERGED, "a") as f:
        f.write(name + "\n")


def reject(con, fname, row, reason):
    con.execute("INSERT INTO rejects(file, payload, reason) VALUES (?,?,?)",
                (fname, json.dumps(row, ensure_ascii=False), reason))
    print(f"  abgelehnt ({reason}): {row.get('company_id') or row.get('name_en')}")


def good_sources(row):
    return [s for s in row.get("sources") or [] if URL_RE.match(s.get("url", ""))]


def add_sources(con, cid, country, srcs):
    for s in srcs:
        con.execute("INSERT OR IGNORE INTO sources(company_id, country, field, url, retrieved) VALUES (?,?,?,?,?)",
                    (cid, country, s.get("field"), s["url"], s.get("retrieved") or str(date.today())))


def merge_collect(con, path):
    added = updated = 0
    for row in read_jsonl(path):
        cid = norm_id(row.get("company_id") or row.get("website"))
        country = (row.get("country") or "").upper()
        srcs = good_sources(row)
        if not cid or "." not in cid:
            reject(con, path.name, row, "company_id fehlt/ungültig"); continue
        if not row.get("name_en"):
            reject(con, path.name, row, "name_en fehlt"); continue
        if country not in TAX["countries"]:
            reject(con, path.name, row, f"Land {country} nicht in Taxonomie"); continue
        if row.get("sector") not in TAX["sectors"]:
            reject(con, path.name, row, f"Bereich {row.get('sector')} nicht in Taxonomie"); continue
        if row.get("company_type") not in TAX["company_types"]:
            reject(con, path.name, row, f"Typ {row.get('company_type')} nicht in Taxonomie"); continue
        if not srcs:
            reject(con, path.name, row, "keine gültige Quelle"); continue
        size = row.get("size_class") if row.get("size_class") in TAX["size_classes"] else "unknown"
        exists = con.execute("SELECT 1 FROM companies WHERE company_id=?", (cid,)).fetchone()
        if exists:
            updated += 1
        else:
            con.execute("""INSERT INTO companies(company_id, name_en, name_local, sector, subsector, company_type,
                           size_class, hq_country, website, listed_index, confidence, notes)
                           VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                        (cid, row["name_en"], row.get("name_local"), row["sector"], row.get("subsector"),
                         row["company_type"], size, row.get("hq_country"), row.get("website"),
                         row.get("listed_index"), row.get("confidence"), row.get("notes")))
            added += 1
        con.execute("INSERT OR IGNORE INTO locations(company_id, country, city, function) VALUES (?,?,?,?)",
                    (cid, country, row.get("city") or "", row.get("location_function")))
        add_sources(con, cid, country, srcs)
    print(f"{path.name}: {added} neu, {updated} bereits bekannt (Standort/Quelle ergänzt)")


def merge_enrich(con, path):
    n = 0
    batch = path.stem
    for row in read_jsonl(path):
        cid = norm_id(row.get("company_id"))
        country = (row.get("country") or "").upper()
        if not con.execute("SELECT 1 FROM companies WHERE company_id=?", (cid,)).fetchone():
            reject(con, path.name, row, "Firma unbekannt"); continue
        if row.get("status_hint") == "excluded":
            con.execute("UPDATE companies SET status='excluded', exclude_reason=? WHERE company_id=?",
                        (row.get("exclude_reason") or "vom enricher ausgeschlossen", cid))
            continue
        srcs = good_sources(row)
        if not srcs:
            reject(con, path.name, row, "keine gültige Quelle"); continue
        vals = {k: (row.get(k) if row.get(k) in YNU else "unknown")
                for k in ("internship_exists", "paid", "visa_support", "english_workplace", "german_link")}
        con.execute("""INSERT OR REPLACE INTO programs(company_id, country, program_type, careers_url, internship_exists,
                       internship_url, duration, paid, work_language, visa_support, application_window,
                       english_workplace, german_link, confidence, batch, verified, last_checked)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,0,?)""",
                    (cid, country, row.get("program_type") or "internship", row.get("careers_url"),
                     vals["internship_exists"], row.get("internship_url"), row.get("duration"), vals["paid"],
                     row.get("work_language"), vals["visa_support"], row.get("application_window"),
                     vals["english_workplace"], vals["german_link"], row.get("confidence"), batch, str(date.today())))
        con.execute("UPDATE companies SET status='enriched' WHERE company_id=? AND status='candidate'", (cid,))
        add_sources(con, cid, country, srcs)
        n += 1
    print(f"{path.name}: {n} Programme übernommen")


def merge_verify(con, batch):
    report = ROOT / "staging" / "verify" / f"{batch}.md"
    if not report.exists():
        sys.exit(f"Kein Prüfbericht {report.relative_to(ROOT)}")
    text = report.read_text(encoding="utf-8")
    m = re.search(r"verdict:\s*(pass|fail)", text)
    if not m or m.group(1) != "pass":
        sys.exit(f"{batch}: verifier-Urteil ist nicht 'pass'. Batch erneut an enricher geben.")
    today = str(date.today())
    cur = con.execute("UPDATE programs SET verified=1 WHERE batch=?", (batch,))
    con.execute("""UPDATE companies SET status='verified', last_verified=?
                   WHERE status='enriched' AND company_id IN (SELECT company_id FROM programs WHERE batch=?)""",
                (today, batch))
    print(f"{batch}: {cur.rowcount} Programme verifiziert")


def merge_scores(con, path):
    n = 0
    for row in read_jsonl(path):
        cid = norm_id(row.get("company_id"))
        if not con.execute("SELECT 1 FROM companies WHERE company_id=?", (cid,)).fetchone():
            reject(con, path.name, row, "Firma unbekannt"); continue
        con.execute("""INSERT OR REPLACE INTO scores(company_id, country, profile_version, score, excluded, flags, reason)
                       VALUES (?,?,?,?,?,?,?)""",
                    (cid, (row.get("country") or "").upper(), int(row.get("profile_version", 1)),
                     int(row.get("score", 0)), 1 if row.get("excluded") else 0,
                     ",".join(row.get("flags") or []), row.get("reason")))
        con.execute("UPDATE companies SET status='scored' WHERE company_id=? AND status='verified'", (cid,))
        n += 1
    print(f"{path.name}: {n} Bewertungen übernommen")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    mode = sys.argv[1]
    con = db()
    if mode == "verify":
        merge_verify(con, sys.argv[2])
    else:
        folder = {"collect": "collect", "enrich": "enrich", "scores": "scores"}[mode]
        fn = {"collect": merge_collect, "enrich": merge_enrich, "scores": merge_scores}[mode]
        done = done_files()
        files = sorted((ROOT / "staging" / folder).glob("*.jsonl"))
        todo = [p for p in files if f"{folder}/{p.name}" not in done]
        if not todo:
            print("Keine neuen Dateien.")
        for p in todo:
            fn(con, p)
            mark_done(f"{folder}/{p.name}")
    con.commit()
