#!/usr/bin/env python3
"""Check real local pages, links, anchors, asset dimensions and privacy-related code."""
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self): super().__init__(); self.ids=set(); self.refs=[]; self.images=[]; self.lang=''
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html': self.lang=a.get('lang','')
        if 'id' in a:self.ids.add(a['id'])
        for key in ('href','src'):
            if key in a:self.refs.append(a[key])
        if tag=='img':self.images.append(a)

pages={}
for file in ROOT.rglob('*.html'):
    if any(p in file.relative_to(ROOT).parts for p in ['.git','dist','upload','test-upload']):continue
    p=Page();p.feed(file.read_text());pages[file]=p
errors=[];refs=0
for file,p in pages.items():
    if p.lang not in ['en','de']:errors.append(f'{file}: language')
    if 'main' not in p.ids:errors.append(f'{file}: main anchor')
    for img in p.images:
        if not all(k in img for k in ['alt','width','height']):errors.append(f'{file}: image alt/dimensions')
    for ref in p.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc:continue
        if u.path.startswith('/'):
            target=ROOT/unquote(u.path.lstrip('/'))
        else:target=(file.parent/unquote(u.path)).resolve() if u.path else file
        if not target.is_relative_to(ROOT):errors.append(f'{file}: outside root: {ref}');continue
        if target.is_dir():target/= 'index.html'
        if not target.exists():errors.append(f'{file.relative_to(ROOT)}: missing {ref}');continue
        if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:errors.append(f'{file}: missing anchor {ref}')
        refs+=1
    text=file.read_text()
    if 'class="site-footer"' not in text or '/legal/' not in text or '/privacy/' not in text:errors.append(f'{file}: legal footer')
    if any(x in text for x in ['[POSTANSCHRIFT','[HOSTING-STANDORT','[EMPFÄNGER']):errors.append(f'{file}: obsolete draft marker')
code=(ROOT/'language.js').read_text()
if any(x in code for x in ['localStorage','sessionStorage','document.cookie','fetch(']):errors.append('Unexpected storage/network in language script')
if errors:
    print('\n'.join(errors));sys.exit(1)
print(f'{len(pages)} HTML routes checked; {refs} local references/anchors resolve; image alt/dimensions and legal footers present; no language storage/network.')
