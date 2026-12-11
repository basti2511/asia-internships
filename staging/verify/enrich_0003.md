batch: enrich_0003
checked_rows: 6
checked_fields: 15
field_errors: 2
error_rate: 13.3 %
verdict: fail
## Fehler
- gft.com german_link: angegeben "yes", laut Quelle "kein Beleg; die Seite nennt weder deutsche Herkunft noch GFT Technologies SE noch Hauptsitz noch SGC-Mitgliedschaft, 'Germany' erscheint nur im Länderwähler" (https://www.gft.com/sg/en/career)
- videonetics.ai country: angegeben "SG", laut Quelle "einzige Adresse Kolkata, Indien; Singapur wird nirgends erwähnt" (https://www.videonetics.ai)
## Auffälligkeiten
- Stichprobe: patsnap.com (einzige Zeile mit internship_exists=yes), aeb.com und gft.com (german_link=yes), braze.com, microsec.io und videonetics.ai (zufällig). group8.co und you.co haben keine Quelle und wurden wie vorgegeben ausgelassen.
- Zählweise: In checked_fields stehen nur Felder mit konkretem Wert (country/SG-Präsenz, careers_url, internship_exists, internship_url, german_link). Felder mit "unknown" oder leere Felder sind nicht mitgezählt, weil sie nie als Fehler gelten. Würde man alle 11 Datenfelder je Zeile zählen (66), läge die Quote bei 3,0 %.
- german_link=yes wird mehrfach nur aus "deutsche Firma" abgeleitet (gft, detack, inform-software, promx, retarus, t-systems). In den Notizen steht jeweils "SGC-Mitgliedschaft nicht selbst verifiziert". Die angegebene Quelle muss die deutsche Herkunft ausdrücklich belegen, z. B. über Impressum oder About-Seite mit Sitz in Deutschland, oder über die SGC-Mitgliederliste (22 Seiten, alphabetisch, Parameter members_directory_filter[page]=N). Wenn es keinen solchen Beleg gibt, bleibt das Feld "unknown". Vorbildlich ist aeb.com: Der Eintrag "AEB (Asia Pacific) Pte Ltd" steht auf Seite 1 der SGC-Liste und ist bestätigt.
- Bei videonetics.ai hat der enricher die fehlende SG-Präsenz selbst bemerkt ("SG-Zuordnung pruefen"), country aber trotzdem auf SG gelassen. Zeilen ohne SG-Beleg sollten zum Ausschluss oder zur Neuprüfung markiert werden und nicht als SG weiterlaufen. Dasselbe gilt für Zeilen, deren Notiz "SG nicht belegt" sagt und die nur eine konzernweite Karriereseite als Quelle haben (atomionics, datadoghq, inform-software, retarus, klaviyo, detack).
- videonetics.ai: Auf der Seite gibt es einen Karrierelink (https://www.videonetics.ai/careers), careers_url ist aber leer. Das ist kein Fehler, aber eine vermeidbare Lücke.
- Bestätigt: patsnap.com hat eine Praktikumsstelle "Frontend Engineer Intern" vor Ort in Singapur, Dauer und Bezahlung sind nicht genannt, das Formular fragt nach Mandarin-Kenntnissen. aeb.com: Seite für Studierende, ideale Dauer 6 Monate, 0 Stellen. braze.com: SG-Büro auf der Karriereseite genannt. microsec.io: Genting Lane SG, Link zu Wellfound.
