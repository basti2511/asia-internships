batch: enrich_0001
checked_rows: 6
checked_fields: 27
field_errors: 4
error_rate: 14.8 %
verdict: fail
## Fehler
- mastercard.com careers_url: angegeben "https://careers.mastercard.com/us/en/students-and-grads", laut Quelle "HTTP 404 Not Found"; existierende SG-Karriereseite ist https://careers.mastercard.com/us/en/singapore (https://careers.mastercard.com/us/en/students-and-grads)
- mastercard.com internship_exists: angegeben "yes" (Zeile country=SG), laut Quelle "paid internship program ... in 40+ countries", Singapur wird nicht genannt; Suche nach Intern-Stellen in Singapur ergab 0 Treffer (https://careers.mastercard.com/us/en/internships)
- m-daq.com application_window: angegeben "laufend", laut Quelle keine Angabe zu Fristen oder laufender Bewerbung, nur "Apply Now"-Links (https://www.m-daq.com/careers)
- wise.com application_window: angegeben "Ende Juni - Anfang September (Praktikumszeitraum)", laut Quelle ist das der Praktikumszeitraum ("usually from the end of June to the beginning of September"), ein Bewerbungsfenster wird nicht genannt; richtig waere "unknown" (https://wise.jobs/early-careers)
## Auffälligkeiten
- Stichprobe: alle 4 Zeilen mit internship_exists=yes (grab.com, m-daq.com, mastercard.com, wise.com) plus 2 zufaellige aus den 19 uebrigen Zeilen mit Quelle (hitpayapp.com, matrixport.com). Die 6 beim Merge abgelehnten Zeilen ohne Quelle (coinbase.com, coinhako.com, okx.com, thunes.com, uqpay.com, validus.sg) wurden ausgelassen.
- Werte werden aus Schlussfolgerungen abgeleitet statt aus der Quelle uebernommen: "laufend" bei M-DAQ wurde laut eigener Notiz des enrichers "abgeleitet, nicht explizit belegt". Was nicht in der Quelle steht, muss "unknown" bleiben.
- Feldbedeutung verwechselt: application_window wurde bei Wise mit dem Praktikumszeitraum befuellt. application_window ist nur die Bewerbungsfrist bzw. das Bewerbungsfenster.
- Globale Programme werden als Singapur-Beleg gewertet: Bei Mastercard wurde trotz der Notiz "Singapur-spezifisch nicht belegt" internship_exists=yes gesetzt. Fuer SG-Zeilen braucht yes einen Beleg mit Singapur-Bezug (SG-Stellenanzeige oder SG-Programmseite), sonst "unknown".
- careers_url wird nicht immer selbst abgerufen: Bei Mastercard ist die angegebene URL 404 und steht nicht in sources (dort nur /internships). Jede careers_url sollte abgerufen und als Quelle eingetragen werden. Aehnliche Faelle ausserhalb der Stichprobe: reddotpayment.com (/join-us/ "nicht geoeffnet") und traxx.asia (/careers "nicht geoeffnet") haben eine careers_url ohne eigenen Abruf.
- sources ist unvollstaendig: Bei Mastercard ist duration korrekt, aber nicht als Quelle eingetragen. Bei Wise fehlen Quellen fuer careers_url und application_window. Jedes befuellte Feld braucht einen eigenen sources-Eintrag.
- Wise duration: Die Quelle widerspricht sich selbst ("3 months over the summer" und "10 paid weeks over the summer"). "10 Wochen" ist woertlich belegt und wird nicht als Fehler gezaehlt. Der Widerspruch sollte aber in notes stehen.
- Singapur-Praesenz wird nicht belegt: Bei Mastercard und Matrixport/BIT nennt die angegebene Quelle Singapur nicht (bei BIT nur im Regionswaehler). Unabhaengig geprueft ist die Praesenz real: Mastercard hat eine eigene SG-Karriereseite mit Asia-Pacific-HQ (https://careers.mastercard.com/us/en/singapore), und BIT nennt sich in der Rebranding-Mitteilung Singapore-headquartered (https://www.bit.com/blog/matrixport-rebrands-as-bit). Der enricher sollte eine Quelle fuer die Landespraesenz mitliefern.
- Bereich: grab.com laeuft als SG-Fintech, aber die einzige SG-Praktikumsstelle ist "Intern, Driver Operations" (kein Fintech). Die Karriereseite hat ein Team "Financial Services", ohne Praktikumsbeleg dort. Der Bereich ist fuer die Firma vertretbar, das Praktikum aber nicht fintech-spezifisch. Bei der Bewertung beachten.
- Matrixport hat sich in BIT umbenannt (bit.com). company_id und Website-Domain sollten das abbilden.
- Ohne Befund: grab.com (Intern-Stelle in Singapur belegt, internship_url korrekt), hitpayapp.com (Karriereseite korrekt, "headquartered in Singapore"), matrixport.com (careers_url bit.com/careers korrekt, kein Praktikum, nur Graduate-Programm wie angegeben).
