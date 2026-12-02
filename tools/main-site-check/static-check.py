#!/usr/bin/env python3
"""Verify main and preview page links and the pre-click contact markup."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
ROOT = Path(__file__).resolve().parents[2]
class Page(HTMLParser):
    def __init__(self): super().__init__(); self.links=[]; self.attrs=[]; self.text=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); self.attrs.extend(v for v in a.values() if v)
        if tag == 'a' and a.get('href','').startswith('/'): self.links.append(a['href'])
    def handle_data(self, data): self.text.append(data)
files=[ROOT/'index.html', ROOT/'test.html', *(ROOT/'catalog').rglob('*.html'), *(ROOT/'test').rglob('*.html')]
for file in files:
    page=Page(); page.feed(file.read_text(encoding='utf8'))
    assert any(a.lower() == 'tel:+74950959599' for a in page.attrs) or file.name == 'test.html' or file == ROOT/'index.html', file
    for link in page.links:
        path=urlsplit(link).path; target=ROOT/path.lstrip('/')
        if path.endswith('/'): target=target/'index.html'
        assert target.is_file(), (file,link)
        if file.is_relative_to(ROOT/'test/catalog'): assert path != '/' and not path.startswith('/catalog/'), (file,link)
print(f'OK: {len(files)} main and test pages: phone links and local links resolve')
