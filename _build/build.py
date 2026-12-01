"""Builds every public page of preciousgiftadultfamilyhomellc.com.  Usage: python3 _build/build.py
Photos of the home go in assets/img/home/ (they appear in the gallery automatically, in file-name order)."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from lib import layout, ROOT
from pages_a import PAGES_A
from pages_b import PAGES_B, FAQ_GROUPS, GUIDES
import lib, re as _re, datetime

def clean_links(html):
    # about.html -> about, index.html -> /  (GitHub Pages serves /about from about.html)
    def rep(m):
        name, anchor = m.group(1), m.group(2) or ''
        return f'href="{"/" if name == "index" else name}{anchor}"'
    return re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', rep, html)

PREVIEW = os.environ.get('PREVIEW') == '1'
BASE = 'https://' + lib.S['domain']
TODAY = datetime.date.today().isoformat()
strip = lambda h: _re.sub(r'<[^>]+>', '', h).replace('&amp;', '&').replace('&mdash;', '—').replace('&rsquo;', "'").strip()

def extra_ld(slug, title, desc):
    if slug == 'faqs.html':
        qa = [q for g, items in FAQ_GROUPS for q in items]
        return [{'@type': 'FAQPage', '@id': BASE + '/faqs#faq', 'mainEntity': [
            {'@type': 'Question', 'name': strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in qa]}]
    if slug.startswith('guide-'):
        g = [x for x in GUIDES if x[0] == slug][0]
        return [{'@type': 'Article', '@id': BASE + '/' + slug[:-5] + '#article', 'headline': g[1], 'description': g[2],
                 'image': lib.U(g[3], 1200), 'datePublished': '2026-11-28', 'dateModified': TODAY, 'inLanguage': 'en-US',
                 'author': {'@id': BASE + '/#business'}, 'publisher': {'@id': BASE + '/#business'},
                 'mainEntityOfPage': BASE + '/' + slug[:-5]}]
    if slug == 'our-home.html':
        return [{'@type': 'ImageGallery', '@id': BASE + '/our-home#gallery', 'name': 'Photos of Precious Gift Adult Family Home',
                 'about': {'@id': BASE + '/#business'},
                 'image': [{'@type': 'ImageObject', 'contentUrl': BASE + '/' + p, 'name': t, 'description': c} for p, t, c in lib.home_photos()]}]
    return None

for slug, title, desc, content in PAGES_A + PAGES_B:
    with open(os.path.join(ROOT, slug), 'w', encoding='utf-8') as f:
        out = layout(slug, title, desc, content, extra_ld(slug, title, desc))
        f.write(out.replace('href="staff/"', 'href="staff/index.html"') if PREVIEW else clean_links(out))
    print('built', slug)

urls = ['/' if sl == 'index.html' else '/' + sl[:-5] for sl, *_ in PAGES_A + PAGES_B]
imgs = {'/our-home': [BASE + '/' + p for p, t, c in lib.home_photos()], '/': [BASE + '/' + p for p, t, c in lib.home_photos()[:4]]}
with open(os.path.join(ROOT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n')
    for u in urls:
        im = ''.join(f'<image:image><image:loc>{i}</image:loc></image:image>' for i in imgs.get(u, []))
        f.write(f'  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod>{im}</url>\n')
    f.write('</urlset>\n')
