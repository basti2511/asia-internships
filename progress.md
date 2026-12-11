# Fortschritt

Jede Session hängt unten einen Eintrag an. Format:

```
## JJJJ-MM-TT HH:MM – <Zelle oder Batch>
- Ergebnis: N neue Firmen, M angereichert, K verifiziert
- Probleme:
- Nächster Schritt:
```

---

## Start
- Starter-Paket eingerichtet. Nächster Schritt: Phase 1 (Pilot Singapur × 3 Bereiche).

## 2026-12-11 – Setup + Pilot SG (abgebrochen)
- Ergebnis: Setup erledigt (DB, work_queue.csv mit 180 Zellen). source-scout SG: 9 Listen unter sources/lists/SG/, alle `reachable: unreachable`. 0 neue Firmen, 0 angereichert, 0 verifiziert.
- Probleme: Die Cloud-Umgebung hat eingeschränkten Netzwerkzugang (nur Paketquellen/GitHub). WebFetch/curl auf beliebige Websites (wikipedia.org, mas.gov.sg, grab.com, sgc.org.sg …) wird vom Proxy abgelehnt. WebSearch funktioniert, aber Suchtreffer sind keine geöffneten Quellen → nach CLAUDE.md keine Einträge zulässig. Pilotzellen zurück auf `open`.
- Nächster Schritt: Netzwerkzugang der Umgebung auf „Full/unrestricted" stellen (oder lokal mit `claude` arbeiten), dann source-scout SG wiederholen und Pilot fortsetzen.

## 2026-12-11 – Pilot SG (Netzwerk offen), danach verkleinert auf Strategieberatung
- Ergebnis: source-scout SG erneuert (11 Listen) + 4 Strategie-Listen. 94 Firmen in DB (SG): fintech 30, tech 27, consulting 37 (davon 1 excluded). 64 verifiziert.
  - enrich_0001 FAIL (14,8 %) → enrich_0001b PASS (0 %). enrich_0002 PASS (0 %). enrich_0003 FAIL (13,3 %, german_link ohne Beleg, videonetics.ai ohne SG-Beleg) – Nacharbeit 0003b abgebrochen (Pilot geändert).
  - Pilot auf Wunsch des Nutzers verkleinert: nur SG_consulting_audit_legal, Strategie (max. 15). 13 Strategie-/Beratungsfirmen: 12 verifiziert, stratence.partners excluded (keine SG-Präsenz belegbar). enrich_0004 PASS (0 %).
- Probleme:
  - next_batch.py nimmt Firmen aus noch laufenden Batches erneut auf (prüft nur programs). Batches 0003/0004 von Hand erstellt.
  - merge.py collect aktualisiert bestehende Firmen nicht → BCG/Bain/Roland Berger behalten subsector "Strategieberatung" statt "Strategy"; klaviyo.com hat hq_country "US" (nicht belegt, vor dem Merge übersehen).
  - roland Berger: company_type german_company, aber german_link unknown (kein ausdrücklicher Beleg).
  - Kaum SG-Praktika belegbar bei Strategieberatungen (nur globale Programme); Beratungs-Startups schwer belegbar (nur 1).
  - Unreachable: pwc.com (403), mckinsey.com (503), adlittle.com (403), sg-www.bdo.global (DNS), Oliver Wyman ohne Bürodaten.
- Nächster Schritt: SG_tech_software Nacharbeit enrich_0003b (german_link via SGC-Liste members_directory_filter[page]=N, SG-Präsenz); coinbase/group8/you.co noch candidate. Danach Nutzer fragen, ob Pilot ausgeweitet wird.
