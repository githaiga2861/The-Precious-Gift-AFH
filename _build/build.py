"""Builds every public page of preciousgiftadultfamilyhomellc.com.  Usage: python3 _build/build.py
Photos of the home go in assets/img/home/ (they appear in the gallery automatically, in file-name order)."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from lib import layout, ROOT
from pages_a import PAGES_A
from pages_b import PAGES_B

def clean_links(html):
    # about.html -> about, index.html -> /  (GitHub Pages serves /about from about.html)
    def rep(m):
        name, anchor = m.group(1), m.group(2) or ''
        return f'href="{"/" if name == "index" else name}{anchor}"'
    return re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', rep, html)

PREVIEW = os.environ.get('PREVIEW') == '1'
for slug, title, desc, content in PAGES_A + PAGES_B:
    with open(os.path.join(ROOT, slug), 'w', encoding='utf-8') as f:
        out = layout(slug, title, desc, content)
        f.write(out.replace('href="staff/"', 'href="staff/index.html"') if PREVIEW else clean_links(out))
    print('built', slug)

urls = ['/' if s == 'index.html' else '/' + s[:-5] for s, *_ in PAGES_A + PAGES_B]
with open(os.path.join(ROOT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + ''.join(f'  <url><loc>https://preciousgiftadultfamilyhomellc.com{u}</loc></url>\n' for u in urls) + '</urlset>\n')
