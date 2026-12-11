batch: enrich_0002
checked_rows: 6
checked_fields: 30
field_errors: 0
error_rate: 0 %
verdict: pass
## Fehler
- keine
## Auffälligkeiten
- Stichprobe (6 von 27): reedsmith.com, simmons-simmons.com, kpmg.com, allenandgledhill.com, deloitte.com (alle internship_exists=yes, mit duration/paid/application_window), milbank.com (zufällig). Gezählt wurden nur gefüllte Felder (nicht unknown/leer) plus die Präsenz in SG je Zeile.
- Alle geprüften Werte stehen wörtlich in der Quelle: Reed Smith ("three-week paid placement", 1 Feb-31 Mar / 1-31 Aug), Simmons ("four-week experience", "paid vacation schemes", Schluss 31 January 2027), KPMG (10 / 24-48 / 24 Wochen), Allen & Gledhill (3 Wochen, "modest honorarium"), Deloitte ("30 cumulative weeks", "rolling basis"), Milbank (Asia-Karriereseite, Büro in Singapur, Marina Bay Financial Centre).
- careers_url bleibt oft leer, obwohl eine SG-Karriereseite oder Praktikumsseite existiert (allenandgledhill, deloitte, kpmg, ey, rsm, forvismazars, bakertilly). Das ist kein Fehler, aber der enricher sollte die übergeordnete SG-Karriereseite eintragen, wenn sie erreichbar ist.
- Teilnahmebeschränkungen gehen nur in notes ein, für ausländische Bewerber sind sie aber entscheidend: Deloitte FasTrack nur für "Accountancy degree at our local university"; Simmons nur für "law students in Singapore who can start the practice training period in 2029"; Reed Smith und Allen & Gledhill für Jura-Studierende. Empfehlung: Einschränkung einheitlich in notes mit dem Stichwort "eligibility" festhalten oder ein eigenes Feld einführen. Deloitte FasTrack ist eher ein Work-Study-Programm mit Einstiegsjob als ein klassisches Praktikum.
- Deloitte duration "30 Wochen kumuliert": Die Quelle nennt zusätzlich eine 20-Wochen-Variante (nach mind. 12 Wochen Diplom-Praktikum). Das ist nicht falsch, aber unvollständig.
- Simmons application_window: Die Quelle nennt zwei Sommer-Intakes pro Jahr, Daten aber nur für Intake 1. Der Wert ist korrekt, das Datum gilt aber nur für 2027 und muss jährlich erneuert werden.
- Nicht geprüft, aber verdächtig: mayerbrown.com careers_url zeigt auf die Seite "students-and-graduates/americas". Für eine SG-Zeile ist das eine unpassende Karriereseite, besser leer lassen oder die globale Karriereseite nehmen.
