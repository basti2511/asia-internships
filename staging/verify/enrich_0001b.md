batch: enrich_0001b
checked_rows: 6
checked_fields: 25
field_errors: 0
error_rate: 0 %
verdict: pass
## Fehler
- keine
## Auffälligkeiten
- Stichprobe: grab.com, m-daq.com, reddotpayment.com (alle internship_exists=yes), mastercard.com, dazu zufaellig traxx.asia und nium.com. coinbase.com nicht geprueft (keine Quelle, abgelehnt).
- Geprueft wurden je Zeile Existenz/company_id, country (SG-Praesenz) und careers_url, ausserdem internship_exists, internship_url und duration, wo sie gefuellt sind. Felder mit "unknown" wurden nicht gezaehlt.
- grab.com: Die Internships-Seite listet "Intern, Driver Operations" mit Standort Singapore (https://www.grab.careers/en/teams/internships/). Belegt.
- m-daq.com: Fuenf Intern-Stellen mit Standort Singapore, "Singapore-headquartered", Adresse 15 Playfair Road (https://www.m-daq.com/careers). Belegt.
- reddotpayment.com: Wortlaut "3 - 6 month internships for tertiary students for IT or Finance" und "Positions in Singapore only" (https://reddotpayment.com/join-us/). Belegt. Hinweis: Die "Join Us"-Buttons fuehren auf careers.payu.in (PayU-Konzern). Moeglicher Konzernbezug, nicht als Fehler gewertet.
- mastercard.com: Die SG-Karriereseite nennt das "Asia Pacific headquarters", 3 Fraser Street (https://careers.mastercard.com/us/en/singapore). Dort wird kein Praktikum erwaehnt, internship_exists=unknown ist also korrekt.
- nium.com: Weder careers_url noch die Startseite nennen Singapur, nur "Nium Pte. Ltd.". Die SG-Praesenz ist extern belegt, z. B. durch https://www.nium.com/newsroom/nium-opens-new-headquarters-in-singapore, deshalb kein Fehler. Die Zeile hat aber keine presence-Quelle.
- Systematisch: Viele Zeilen (u. a. nium.com, mastercard.com, traxx.asia, grab.com) fuehren nur careers_url als Quelle und keinen Beleg fuer die SG-Praesenz (field "presence"). Der enricher sollte bei jeder Zeile eine Quelle angeben, die Singapur ausdruecklich nennt.
- Die bei enrich_0001 beanstandeten Ueberdehnungen (globale Programme als SG-Praktikum) sind in der Stichprobe behoben (mastercard.com, wise.com stehen auf unknown).
