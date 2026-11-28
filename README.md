# pink-paper.de – Website-Quellen

Quellen der Website https://pink-paper.de/ (Entwicklerseite pink-paper und Tracks), gehostet als statischer Webspace bei netcup. Stand dieser Quelle: 28. November 2026.

Dieses Repository ist die Quelle. Ausgeliefert wird nur die erzeugte Uploadfassung; ein automatischer Deploymentweg besteht nicht. GitHub Pages veröffentlicht **nicht** `main`, sondern den Branch `gh-pages`. Dieser enthält nur Weiterleitungen von der früheren Adresse pink-paper.github.io/tracks-website auf pink-paper.de/tracks/.

## Seiten

| Zweck | Einstieg | Deutsch | Englisch |
| --- | --- | --- | --- |
| Entwicklerseite | `/` | `/de/` | `/en/` |
| Tracks | `/tracks/` | `/tracks/de/` | `/tracks/en/` |
| Impressum | | `/de/legal/` | `/en/legal/` |
| Datenschutz | | `/de/privacy/` | `/en/privacy/` |

Die Datenschutz-URLs sind in Google Play hinterlegt und müssen stabil bleiben.

Die Einstiegsseiten enthalten vollständige englische Inhalte. `language.js` leitet nach der Browsersprache auf DE oder EN um, sonst EN. Query und Fragment bleiben erhalten. Es gibt keine Cookies, kein localStorage und keine gespeicherte Sprachwahl.

## Uploadfassung erzeugen

```
python3 tools/prepare_upload.py --output /pfad/zu/neuem/leerem/ordner
python3 tools/check_site.py /pfad/zu/neuem/leerem/ordner
```

`site-settings.json` enthält die öffentlich angezeigten Anbieterangaben (c/o-Anschrift, Kontakt, Stand-Datum, Hostingstandort DE/EN). Keine Wohnanschrift, Zugangsdaten oder Kundennummern eintragen. Rechtstexte stehen direkt in den HTML-Quellen unter `de/` und `en/`; Platzhalter `@@…@@` werden vom Generator ersetzt.

Der Generator ergänzt die gültige `.htaccess`, `robots.txt` und `sitemap.xml`. Die `.htaccess` und `robots.txt` im Repository sperren absichtlich eine versehentliche Auslieferung der Quellen.

Bei einer Änderung der Rechtstexte das Datum `effective_date` neu setzen.

## Upload bei netcup

1. Webspace-Backup im netcup-Panel sichern.
2. Dokumentenwurzel im aktuellen Panel abgleichen (bisher `pink-paper.de/httpdocs`).
3. Nur den Inhalt der erzeugten Uploadfassung hochladen, einschließlich `.htaccess`. Keine ZIPs, `site-settings.json`, `tools/`, `.github/`, Git-Daten oder Prüfberichte auf den Webspace.
4. Alle Routen DE/EN, Sprachwechsel, Bilder, Kontakt, Impressum und Datenschutz im Browser prüfen; mobil und Desktop.

## Weitere Dateien

- `.github/ISSUE_TEMPLATE/` – Feedbackvorlagen, auf die die Seiten verlinken (`bug_report.yml`, `idea.yml`).
- `NETCUP-ANLEITUNG.md`, `QUELLEN-UND-PRUEFUNG.md` – historische Einrichtungs- und Prüfdokumentation vom 23.11.2026, vor der Veröffentlichung.

## Herkunft

Basis `29e0de6`. Darauf aufgebaut: WEB01/WEB02, gemeinsame Entwicklerseite, Rechtstexte und netcup-Vorbereitung (Quellpaket vom 23.11.2026). Am 25.11.2026 auf netcup veröffentlicht. Am 28.11.2026 wurde die veröffentlichte Fassung in die Quellen zurückgeführt; der Generator erzeugt sie reproduzierbar. Einzige inhaltliche Änderung gegenüber der Live-Fassung vom 25.11.: Der englische Datenschutztext nennt den Serverstandort „Germany“ statt „Deutschland“.
