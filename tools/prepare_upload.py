#!/usr/bin/env python3
"""Prepare a clean static netcup upload after completing the owner's settings."""
import argparse
import datetime
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ['index.html', 'en', 'de', 'tracks', 'pentamaze', 'ropert', 'assets', 'styles.css', 'language.js']

def prepare(config, destination, preview=False):
    required = ['publisher', 'care_of', 'street', 'postcode', 'city', 'country', 'contact_email', 'effective_date', 'hosting_location_de', 'hosting_location_en']
    missing = [k for k in required if not str(config.get(k, '')).strip()]
    if not preview:
        if missing:
            raise ValueError('Noch ergänzen in site-settings.json: ' + ', '.join(missing))
        if config.get('hosting_setup_verified') is not True:
            raise ValueError('Zuerst netcup-Standort, AV-Vertrag, deaktivierte Webstatistik, Logrotation (täglich, höchstens 14 rotierte Dateien) und funktionierende Kontaktmail prüfen; dann hosting_setup_verified auf true setzen.')
        datetime.date.fromisoformat(config['effective_date'])
        if (config['hosting_location_de'].strip(), config['hosting_location_en'].strip()) not in [('Deutschland', 'Germany'), ('Österreich', 'Austria')]:
            raise ValueError('Der Datenschutztext ist für Hosting in Deutschland oder Österreich vorbereitet. Bei anderem Standort zuerst die Übermittlungsangaben prüfen lassen.')
        if config['contact_email'] != 'kontakt@pink-paper.de':
            raise ValueError('Eine andere Kontaktadresse muss zunächst auch in den Kontaktlinks aktualisiert werden.')
        if config['publisher'] != 'Henry Wegener':
            raise ValueError('Ein anderer Herausgeber muss zunächst auch in den Seitentexten aktualisiert werden.')
    destination = destination.resolve()
    if destination == ROOT or destination in ROOT.parents:
        raise ValueError('Ausgabe darf nicht das Quellverzeichnis oder ein übergeordnetes Verzeichnis sein.')
    destination.mkdir(parents=True, exist_ok=True)
    if any(destination.iterdir()):
        raise ValueError('Ausgabeordner ist nicht leer. Bitte einen neuen Ordner wählen.')
    for name in PUBLIC:
        src, dst = ROOT / name, destination / name
        if src.is_dir(): shutil.copytree(src, dst)
        else: shutil.copy2(src, dst)
    replacements = { '@@'+k.upper()+'@@':html.escape(str(config.get(k,''))) for k in required }
    if not preview:
        for path in destination.rglob('*.html'):
            text = path.read_text()
            for key, value in replacements.items(): text = text.replace(key, value)
            text = re.sub(r'<!-- PREVIEW-START -->.*?<!-- PREVIEW-END -->', '', text, flags=re.S)
            text = text.replace('<meta name="robots" content="noindex, nofollow">', '')
            if '@@' in text: raise ValueError('Unaufgelöster Platzhalter in '+str(path))
            path.write_text(text)
    headers = '''Options -Indexes
DirectoryIndex index.html
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteCond %{HTTP_HOST} ^www\\.pink-paper\\.de$ [NC]
  RewriteRule ^ https://pink-paper.de%{REQUEST_URI} [R=301,L]
</IfModule>
<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set X-Frame-Options "SAMEORIGIN"
</IfModule>
'''
    (destination / '.htaccess').write_text('Require all denied\n' if preview else headers)
    (destination / 'robots.txt').write_text('User-agent: *\nDisallow: /\n' if preview else 'User-agent: *\nAllow: /\nSitemap: https://pink-paper.de/sitemap.xml\n')
    if not preview:
        pages = ['en/','de/','tracks/en/','tracks/de/','pentamaze/en/','pentamaze/de/','ropert/en/','ropert/de/','en/legal/','de/legal/','en/privacy/','de/privacy/']
        (destination/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://pink-paper.de/'+p+'</loc></url>' for p in pages)+'</urlset>\n')
    return destination

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preview', action='store_true')
    parser.add_argument('--output', type=Path, default=ROOT/'upload')
    args = parser.parse_args()
    try:
        result = prepare(json.loads((ROOT/'site-settings.json').read_text()), args.output, args.preview)
    except (ValueError, OSError) as e:
        parser.exit(1, str(e)+'\n')
    print(('PRIVATE VORSCHAU: ' if args.preview else 'UPLOADFASSUNG: ')+str(result))
