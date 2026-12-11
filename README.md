# Asien-Praktikums-Datenbank – Starter-Paket

Projektordner für Claude Code. Agenten sammeln Unternehmen in 12 asiatischen Ländern × 15 Bereichen,
reichern sie mit Praktikumsinfos an, prüfen sie und bewerten sie gegen dein Profil.

## Einrichten (einmalig)
```bash
cd asia-internships
pip install pyyaml
git init
python3 scripts/init_db.py
python3 scripts/build_queue.py
git add -A && git commit -m "Start"
```
Die Länder-Tiers stehen schon in `taxonomy.yaml` (Tier 1: SG, CN, HK · Tier 2: MY, TH, JP, KR, TW, VN · Tier 3: ID, PH, IN).
Danach `profile.md` ausfüllen. Bei Änderungen an `priority` `python3 scripts/build_queue.py` erneut ausführen.

## Arbeiten
**Mit Aufsicht:** `claude` im Ordner starten und schreiben:
> Lies CLAUDE.md und progress.md. Arbeite die nächsten offenen Zellen aus work_queue.csv ab, bis ich stoppe.

**Pilot zuerst:** Für den Anfang nur 3 Zellen, z. B.
> Lies CLAUDE.md. Pilot: arbeite nur SG_tech_software, SG_fintech_payments und SG_consulting_audit_legal ab und zeig mir danach 20 zufällige Einträge.

**Ohne Aufsicht über Stunden:** `bash scripts/run_loop.sh` (optional mit maximaler Rundenzahl).

## Nützliche Befehle
| Befehl | Zweck |
| --- | --- |
| `python3 scripts/status.py` | Fortschritt |
| `python3 scripts/validate.py` | Regelprüfung |
| `python3 scripts/dedupe.py` | Verdacht auf Dubletten |
| `python3 scripts/export.py` | CSV-Export nach `exports/` |
| `python3 scripts/set_cell.py <zelle> done` | Zelle abschließen |

## Dateien
- `CLAUDE.md` – Regeln und Ablauf für jede Session
- `.claude/agents/` – source-scout, company-collector, enricher, verifier, scorer
- `.claude/settings.json` – freigegebene Werkzeuge (Websuche, Webabruf, Skripte, Git)
- `taxonomy.yaml` – feste Länder, Bereiche, Typen
- `profile.md` – dein Profil für die Bewertung
- `data/companies.db` – die Datenbank (nur über `scripts/merge.py` beschreiben)
