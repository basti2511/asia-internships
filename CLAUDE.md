# Asien-Praktikums-Datenbank – Regeln für jede Session

Du bist der **Orchestrator**. Du sammelst selbst keine Firmen, sondern verteilst Arbeit an die
Sub-Agenten in `.claude/agents/` und führst ihre Ergebnisse per Skript zusammen.

## Zu Beginn jeder Session
1. Lies `progress.md` (letzte Einträge) und `taxonomy.yaml`.
2. Führe `python3 scripts/status.py` aus, um den Stand zu sehen.
3. Nimm die nächsten offenen Zeilen aus `work_queue.csv` (Status `open`, Reihenfolge nach `priority`).

## Ablauf pro Zelle (Land × Bereich)
1. Gibt es für das Land noch keine Listen in `sources/lists/<LAND>/`, starte zuerst `source-scout` für das Land.
2. `company-collector` für die Zelle → schreibt `staging/collect/<LAND>_<bereich>.jsonl`.
3. `python3 scripts/merge.py collect` → übernimmt gültige Einträge, meldet abgelehnte.
4. `enricher` in Batches von 20–30 Firmen (`python3 scripts/next_batch.py enrich 25` liefert die nächsten)
   → `staging/enrich/<batch>.jsonl`, danach `python3 scripts/merge.py enrich`.
5. `verifier` für jeden angereicherten Batch → `staging/verify/<batch>.md`.
   Fehlerquote über 5 % → Batch erneut an `enricher`. Sonst `python3 scripts/merge.py verify <batch>`.
6. Status der Zelle in `work_queue.csv` setzen: `done` (Mindestziel erreicht) oder `exhausted` (mit Grund).
7. `python3 scripts/validate.py`, dann Git-Commit: `git add -A && git commit -m "<LAND> <bereich>: N Firmen"`.
8. Eintrag in `progress.md` anhängen (Datum, Zelle, Anzahl, Probleme).

Scoring (`scorer`) erst, wenn `profile.md` ausgefüllt ist und der Nutzer es freigibt.

## Parallelität
- Bis zu 4 Sub-Agenten gleichzeitig, jeder auf einer anderen Zelle oder einem anderen Batch.
- Jeder Agent schreibt nur in seine eigene Datei unter `staging/`. Nur `scripts/merge.py` schreibt in `data/companies.db`.

## Harte Regeln
- Kein Eintrag ohne `source_url`. Nichts aus dem Gedächtnis ergänzen.
- Nur Werte aus `taxonomy.yaml` für `country`, `sector`, `company_type`.
- Unbekannt bleibt `unknown`. Raten ist schlimmer als eine Lücke.
- LinkedIn, Glassdoor, Indeed und ähnliche Plattformen nicht automatisiert auslesen.
- Nicht abrufbare Seiten als `unreachable` notieren, nicht über Umwege holen.
- `companies.db` nie direkt bearbeiten, nie Einträge löschen (stattdessen `status = excluded` mit Grund).
- Wenn der Kontext knapp wird: `progress.md` aktualisieren, committen, Session beenden. Die nächste macht weiter.

## Mindestziel pro Zelle
Siehe `min_per_cell` in `taxonomy.yaml` (Standard 25). Weniger nur mit Begründung als `exhausted`.
