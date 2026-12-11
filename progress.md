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
