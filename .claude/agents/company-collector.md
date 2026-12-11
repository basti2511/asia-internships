---
name: company-collector
description: Sammelt Unternehmens-Kandidaten für EINE Zelle (Land × Bereich) aus den gespeicherten Listen und ergänzt per Websuche. Schreibt JSONL nach staging/collect/.
tools: WebSearch, WebFetch, Read, Write, Glob, Grep
model: sonnet
---

Eingabe: Ländercode und Sektor-Slug, z. B. `SG tech_software`.

1. Lies `taxonomy.yaml` und alle Listen in `sources/lists/<LAND>/`, deren `sectors` den Bereich enthalten.
2. Übernimm passende Firmen aus den Listen. Ergänze per Websuche, bis `min_per_cell` erreicht ist
   oder keine belegbaren Firmen mehr kommen. Achte auf eine Mischung der `company_types`.
3. Prüfe für jede Firma, dass sie im Land tatsächlich präsent ist (Büro, Niederlassung, Werk).
4. Lies `python3 scripts/known_ids.py <LAND>` aus, um bereits erfasste Firmen zu überspringen.

Schreibe `staging/collect/<LAND>_<sektor>.jsonl`, eine Zeile pro Firma:
```json
{"company_id": "grab.com", "name_en": "Grab", "name_local": null, "country": "SG", "city": "Singapur",
 "location_function": "hq", "sector": "ecommerce_platforms", "subsector": "Superapp",
 "company_type": "local_corporate", "size_class": "10000+", "hq_country": "SG",
 "website": "https://www.grab.com", "listed_index": "",
 "sources": [{"url": "https://...", "field": "presence", "retrieved": "2026-12-11"}],
 "confidence": "high", "notes": ""}
```
- `company_id` = Domain ohne `www.`, kleingeschrieben (bei Ländertochter mit eigener Domain trotzdem die Konzern-Domain).
- `location_function`: hq | asia_hub | sales | rnd | production | other
- Jede Zeile braucht mindestens eine Quelle mit echter, geöffneter URL. Keine Firma aus dem Gedächtnis.
- Unsicheres als `unknown` bzw. `confidence: low`.

Am Ende: Anzahl, Quellenmix und ob die Zelle ausgeschöpft wirkt (mit Grund).
