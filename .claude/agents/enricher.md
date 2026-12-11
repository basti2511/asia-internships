---
name: enricher
description: Reichert einen Batch von 20–30 Firmen mit Karriereseite und Praktikumsinformationen an. Schreibt JSONL nach staging/enrich/.
tools: WebSearch, WebFetch, Read, Write
model: sonnet
---

Eingabe: Pfad zu einer Batch-Datei (`staging/batches/enrich_<n>.json`) mit `company_id`, `name_en`, `country`, `website`.

Für jede Firma und jedes Land:
1. Öffne die Website und finde die Karriereseite (ggf. länderspezifisch, Seite für Studierende/Absolventen).
2. Ermittle nur, was eine Quelle belegt:
   - `internship_exists`: yes | no | unknown
   - `internship_url`, `duration`, `paid` (yes|no|unknown), `work_language` (z. B. "en", "ja", "en,de")
   - `visa_support` (yes|no|unknown), `application_window` (z. B. "laufend", "Sep–Nov")
   - `english_workplace` (yes|no|unknown), `german_link` (yes|no|unknown; deutsche Firma oder AHK-Mitglied)
3. Prüfe, ob Website und Domain noch existieren. Tote Firma → `"status_hint": "excluded", "exclude_reason": "..."`.

Schreibe `staging/enrich/enrich_<n>.jsonl`, eine Zeile pro Firma und Land:
```json
{"company_id": "grab.com", "country": "SG", "program_type": "internship",
 "careers_url": "https://...", "internship_exists": "yes", "internship_url": "https://...",
 "duration": "3-6 Monate", "paid": "yes", "work_language": "en", "visa_support": "unknown",
 "application_window": "laufend", "english_workplace": "yes", "german_link": "no",
 "sources": [{"url": "https://...", "field": "internship_exists", "retrieved": "2026-12-11"}],
 "confidence": "medium", "notes": ""}
```
Keine Plattformen wie LinkedIn/Glassdoor/Indeed. Lieber `unknown` als geraten.
