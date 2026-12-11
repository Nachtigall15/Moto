# Baufinanzierungsrechner

Eigenständige Web-App (eine HTML-Datei, keine Abhängigkeiten außer Google Fonts). `index.html` im Browser öffnen.

- Bis zu 6 Szenarien parallel, gelöschte Szenarien und Beispiele (5, 10, 15 Jahre, Bank + KfW) über „Wiederherstellen“ zurückholbar, je bis zu 3 Darlehen (z. B. Bank + KfW)
- Kaufnebenkosten mit Grunderwerbsteuer je Bundesland, Notar/Grundbuch, Makler
- Rate über anfängliche Tilgung, feste Monatsrate oder Gesamtlaufzeit; tilgungsfreie Anlaufjahre
- Sondertilgungen jährlich und einmalig, Prüfung gegen Sondertilgungsrecht
- Anschlussfinanzierung (Anschlusszins, Rate halten oder neue Tilgung)
- Beleihungsauslauf auf Marktwert oder Beleihungswert (Sicherheitsabschlag), inkl. Wertentwicklung
- Gezahlte Zinsen/Tilgung zu frei wählbaren Zeitpunkten und für einen Zeitraum von–bis
- Szenario-Vergleich mit Markierung des günstigsten Werts, Tilgungsplan jährlich/monatlich, CSV-Export
- **BORIS-NRW-Abfrage:** Adresse, Objektart, Grundstücks- und Wohnfläche eingeben. Der Rechner fragt im Hintergrund ab:
  - aktuellen Bodenrichtwert (`wms_nw_brw`) und Immobilienrichtwert (`wms_nw_irw`) per WMS-GetFeatureInfo (GeoJSON)
  - historische Jahrgänge über die WMS-T-Dienste (`wms-t_nw_brw` ab 2011, `wms-t_nw_irw` ab 2020)
  - daraus Boden- und Objektwert, Veränderung zum Vorjahr, 5-/10-Jahres-Trend und Fortschreibung auf 1/3/5/10 Jahre
  - Objektwert und Trend lassen sich als Marktwert/Wertentwicklung ins aktive Szenario übernehmen
  - Adresssuche über Photon (Fallback Nominatim), © OpenStreetMap-Mitwirkende; BORIS-Daten unter dl-de/zero-2-0

Hinweis: Die BORIS-Abfrage braucht direkten Netzzugriff. Die Datei lokal im Browser öffnen (Doppelklick genügt) oder über einen Webserver ausliefern. In der Claude-Artifact-Vorschau sind Abfragen an fremde Server gesperrt.
- **KfW-Darlehen:** Programmnummer eingeben (z. B. 124, 300, 308, 261, 297) – Sollzins, Laufzeit, tilgungsfreie Jahre und Zinsbindung werden aus dem offiziellen KfW-Konditionenanzeiger übernommen; Variante und ggf. Preisklasse wählbar, Tilgungszuschuss optional. Die Konditionen sind eingebettet (der KfW-Anzeiger erlaubt keine Browser-Abfragen); aktualisieren mit `python3 kfw_update.py`.
- **Automatische Wertentwicklung:** Nach einer BORIS-Abfrage werden Grundstück (Bodenrichtwert-Trend) und Gebäude (Preistrend abzüglich Alterung über die Restnutzungsdauer, GND 80 J.) getrennt fortgeschrieben; Beleihungsquoten im Zeitverlauf rechnen damit.

Öffentlicher Link (jeder Browser, inklusive BORIS-Abfrage):
https://raw.githack.com/nachtigall15/Moto/claude/inspiring-lovelace-wi15ph/baufinanzierungsrechner/index.html
