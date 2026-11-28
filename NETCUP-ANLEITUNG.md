> **Historisch, Stand 23.11.2026 vor der Veröffentlichung.** Die Website ist seit 25.11.2026 online. Überholt sind unter anderem: ausstehende Originalvollmacht (inzwischen aktiv), „höchstens 14 Tage Logs“ (tatsächlich tägliche Rotation mit höchstens 14 rotierten Dateien) und fehlende Angaben in site-settings.json. Aktuelle Pflege: README.md.

# Bei netcup online stellen

Kein WordPress, Baukasten oder eigener Server nötig. Das Paket enthält statische Webseiten. Es wurde noch nichts veröffentlicht.

## 1. Domain und Webspace

Im **Customer Control Panel (CCP) → Produkte** beim Webhosting auf die Lupe klicken. `pink-paper.de` muss dem gekauften Webspace zugeordnet sein und **Website-Hosting** verwenden. Das angezeigte **Dokumentenstammverzeichnis / Document root** notieren; genau dorthin kommen später die Dateien. Keine Pfade raten und die Verwaltungsdomain des Pakets nicht ändern. Als bevorzugte Domain `pink-paper.de` ohne www wählen; www kann dorthin weiterleiten. Bestehende netcup-DNS-Einträge nicht auf GitHub Pages umstellen. Den tatsächlichen Serverstandort im Produkt prüfen.

## 2. Kontaktadresse

Im Produkt **Auto-Login MAIL**, dann im WCP **E-Mail-Adresse erstellen**: `tracks` unter `pink-paper.de`, Postfach aktiviert. Passwort selbst im Panel vergeben und sicher aufbewahren; keine Zugangsdaten im Chat nötig. Über Webmail eine Nachricht von einer anderen eigenen Adresse empfangen und beantworten. Beide Richtungen und Spamordner prüfen. Ein Postfach genügt zunächst für Kontakt, Support und Datenschutz.

## 3. Hosting passend zum Datenschutztext

- CCP → **Stammdaten → Auftragsverarbeitung**: netcup-Vereinbarung prüfen und selbst abschließen. Betroffene sind hier Websitebesucher und Personen mit Kontakt-/Feedbacknachrichten. Datenarten: technische Zugriffsdaten und freiwillige Kontaktnachrichten; Angaben müssen der tatsächlichen Nutzung entsprechen.
- Bei `pink-paper.de` im WCP **Hosting-Einstellungen → Webstatistiken** deaktivieren.
- Unter **Logs/Protokolle → Protokollrotation** höchstens 14 Tage einstellen und die Archiv-/Rotationsregeln prüfen. Keine dauerhaften Kopien von Besucherlogs sammeln. Logs nur für konkrete Betriebsprobleme oder Sicherheitsvorfälle ansehen.
- Der vorbereitete Text setzt Hosting in Deutschland oder Österreich voraus. Bei anderem Standort die Übermittlungsangaben zuerst anpassen lassen. Der tatsächliche Standort und diese Einstellungen wurden von uns nicht im Konto geprüft.

## 4. HTTPS

WCP → **Websites & Domains → pink-paper.de → SSL/TLS-Zertifikate**. Kostenloses **Let’s-Encrypt-Zertifikat** installieren, Domain und www-Variante einschließen. Kein Wildcard-Zertifikat nötig. Nach erfolgreicher Ausstellung **HTTP auf HTTPS weiterleiten** aktivieren. HTTPS muss ohne Warnung funktionieren. HSTS ist für den ersten Start nicht erforderlich.

## 5. Noch fehlende Angaben eintragen

`site-settings.json` im Texteditor öffnen. Ergänzen:

| Feld | Inhalt |
| --- | --- |
| `care_of`, `street`, `postcode`, `city`, `country` | IMPREGO-c/o-Anschrift bereits exakt eingetragen; Wohnanschrift nicht verwenden |
| `address_formal_delivery_confirmed` | erst `true`, wenn IMPREGO die besondere Zustellungsvertretung nach Eingang und Prüfung der Originalvollmacht ausdrücklich freigegeben hat |
| `effective_date` | tatsächliches Veröffentlichungsdatum, z. B. `2026-11-23` |
| `hosting_location` | bestätigtes Serverland: `Deutschland` oder `Österreich` |
| `hosting_setup_verified` | erst `true`, wenn Schritte 2–4 und die Hostingannahmen tatsächlich passen |

Henry Wegener, die freigegebene IMPREGO-Anschrift, tracks@pink-paper.de und die bestätigte Supportpraxis sind bereits eingetragen. Die Kundennummer gehört nicht in den öffentlichen Adressblock, da die ausdrückliche Freigabe keine Kundennummer in der Schreibweise nennt. Persönliche Angaben nicht vorzeitig in das öffentliche GitHub-Repository übernehmen. Alternativ können die restlichen Angaben später im Chat per Dialogbox ergänzt und ein fertiges Uploadpaket daraus erstellt werden.

Im entpackten Paketordner ausführen:

```bash
python3 tools/prepare_upload.py
```

Das erzeugt `upload/`. Ein vorhandener nicht leerer Ausgabeordner wird nicht überschrieben; dann beispielsweise `--output upload-neu` ergänzen. Solange Angaben fehlen, wird absichtlich keine Uploadfassung erzeugt.

## 6. Dateien übertragen

Im WCP-Dateimanager in das unter Schritt 1 notierte Dokumentenstammverzeichnis wechseln. Die vorhandene Platzhalterdatei vorher lokal sichern. Dann **den Inhalt von `upload/` mit unveränderter Verzeichnisstruktur** dort ablegen — nicht den Projektordner als zusätzliche Ebene.

Wenn der Dateimanager bei einem hochgeladenen ZIP eine Entpacken-Funktion anbietet, kann der Inhalt der Uploadfassung so übertragen werden; das ZIP danach vom Webspace entfernen. Andernfalls die Ordner mit SFTP übertragen: Host und Hauptbenutzer aus dem netcup-Panel verwenden. Zusätzliche FTP-Benutzer verwenden laut netcup FTPES statt SFTP. Passwort selbst eingeben.

Nicht hochladen: `site-settings.json`, `tools/`, diese Anleitung, Prüfberichte, Git-Daten oder private Entwürfe. Der Generator lässt diese automatisch weg. Die `.htaccess` der Quelldateien ist eine Vorschau-Sperre und darf nicht manuell anstelle der generierten Datei verwendet werden.

## 7. Nach dem Upload

`https://pink-paper.de/` und `/tracks/` öffnen. Deutsch/Englisch, Bilder, Kontakt, Impressum und Datenschutz am Handy/Rechner ansehen. Keine `@@...@@`-Platzhalter oder Vorschauhinweise dürfen erscheinen. HTTP und www sollen auf die gewählte HTTPS-Variante führen. App-Datenschutzadressen: `/de/privacy/` und `/en/privacy/` unter pink-paper.de.

Die alte GitHub-Pages-Seite wird dabei nicht automatisch umgestellt; ihr Übergang bleibt ein separater Schritt.

Offizielle Anleitungen: [Webhosting](https://www.netcup.com/en/helpcenter/documentation/web-hosting/interface), [Mail](https://www.netcup.com/en/helpcenter/documentation/web-hosting/email-setup-manage), [Dateimanager](https://www.netcup.com/en/helpcenter/documentation/web-hosting/file-manager), [HTTPS](https://www.netcup.com/en/helpcenter/documentation/web-hosting/enabling-ssl-tls), [AV-Vertrag](https://www.netcup.com/en/helpcenter/documentation/general/dpa), [Logs](https://www.netcup.com/en/helpcenter/documentation/security/log-policy).
