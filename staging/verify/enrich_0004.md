batch: enrich_0004
checked_rows: 6
checked_fields: 14
field_errors: 0
error_rate: 0.0 %
verdict: pass
## Fehler
- keine
## Auffälligkeiten
- Stichprobe: simon-kucher.com (german_link=yes), asiamarketentry.com (internship_exists=no), ycp.com und lek.com (Adressprüfung), dazu zufällig kearney.com und dalberg.com. Nicht geprüft wurden argonandco.com, efeso.com und sia-partners.com.
- Zählweise wie in den bisherigen Batches: In checked_fields stehen nur Felder mit konkretem Wert (country/SG-Präsenz, careers_url, internship_exists, internship_url, german_link). simon-kucher hat 3 solche Felder, asiamarketentry 3, ycp, lek, kearney und dalberg je 2. Felder mit "unknown" oder leere Felder sind nicht mitgezählt.
- lek.com: Die SG-Präsenz ist belegt, die Notiz ist aber fehlerhaft. Sie sagt "Singapore 048621 per page (listed as 048619)". Die Quelle https://www.lek.com/global-offices nennt nur "9 Raffles Place, Republic Plaza, #30-01, 048619 Singapore". Die Postleitzahl 048621 steht nicht in der Quelle. Das ist kein Feldfehler, weil es nur die Notiz betrifft. Der enricher sollte Adressen in den Notizen wörtlich aus der Quelle übernehmen und keine zweite Postleitzahl ergänzen.
- ycp.com: Adresse wörtlich bestätigt (21 Collyer Quay, Level 11-108, 049320), Singapur ist als Headquarters ausgewiesen. Die Praktikumsangaben in der Notiz (mindestens 3 Monate, Intakes Jan-Apr und Aug-Dec, ab 2. Studienjahr, MBA/Master zulässig, Vollzeit, recruitment@ycp.com) stimmen mit https://ycp.com/career überein. Die Seite ist global. internship_exists=unknown ist deshalb vertretbar, wäre aber wegen des SG-Hauptsitzes ein Kandidat für eine gezielte Nachfrage.
- simon-kucher.com: german_link=yes ist korrekt belegt über die SGC-Mitgliederliste, Seite 19, Eintrag "Simon-Kucher & Partners - Strategy & Marketing Consultants LLP". Die SG-Adresse (3 Temasek Boulevard, Centennial Tower #20-02/03, 039190) ist bestätigt. Auch das Zitat "a couple of months on a full-time basis" ist bestätigt.
- asiamarketentry.com: Das Zitat "We do not offer permanent roles or internships." steht wörtlich auf der Karriereseite, internship_exists=no ist also korrekt. Adresse (20 Anson Road, 079912) und "Trading in Singapore since 2015" sind auf der Startseite bestätigt. Die Karriereseite richtet sich an Freelancer mit Tagessatz.
- kearney.com und dalberg.com: SG-Adressen wörtlich bestätigt. Beide careers_url sind echte Karriereseiten, auf beiden fehlen Hinweise auf Praktika und auf Singapur. unknown ist korrekt.
- lek.com: https://www.lek.com/careers nennt Singapur ausdrücklich unter Asia-Pacific. Die Notiz sagt dazu nichts, das ist aber kein Fehler.
- stratence.partners (excluded, keine Datenzeile): Der Ausschluss ist begründet. Die Startseite nennt keine Adresse und erwähnt Singapur nicht. Es gibt nur die Telefonnummer +44 (0) 770 030 93 63 und "London HQ" in einer Stellenanzeige. Die SG-Präsenz ist damit nicht belegt.
