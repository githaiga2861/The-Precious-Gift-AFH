"""Shared template, components and animated SVGs for preciousgiftadultfamilyhomellc.com.
Run  python3 _build/build.py  from the repo root to regenerate every public page.
"""
import re, html, os, json
from icons import ICONS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE = {
    'name': 'Precious Gift Adult Family Home LLC',
    'short': 'Precious Gift',
    'wa': 'https://wa.me/12532178789',
    'tagline': 'Your Well-Being Is Our Priority',
    'owner': 'Winnie Hinga',
    'phone': '(253) 217-8789', 'tel': '+12532178789',
    'email': 'preciousgiftadultfamilyhome@gmail.com',
    'addr1': '710 Bengal Ct', 'addr2': 'Centralia, WA 98531',
    'domain': 'preciousgiftadultfamilyhomellc.com',
    'maps': 'https://www.google.com/maps/search/?api=1&query=710+Bengal+Ct+Centralia+WA+98531',
    'embed': 'https://maps.google.com/maps?q=710%20Bengal%20Ct%2C%20Centralia%2C%20WA%2098531&z=14&output=embed',
}
S = SITE

# ───────────── Icons ─────────────
def icon(name, cls='ico', draw=True):
    body = ICONS[name]
    if draw:
        body = re.sub(r'<(path|circle|rect)\b', r'<\1 pathLength="1"', body)
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{body}</svg>'

def sicon(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

HEART_PATH = 'M12 21s-7.5-4.6-9.6-9.3C.9 8.2 3 4.5 6.6 4.5c2.1 0 3.9 1.2 5.4 3.2 1.5-2 3.3-3.2 5.4-3.2 3.6 0 5.7 3.7 4.2 7.2C19.5 16.4 12 21 12 21z'

def heart_svg(cls='heart-ico'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><path d="{HEART_PATH}"/></svg>'

# ───────────── Animated illustrations ─────────────
def house_hands(cls='house-art'):
    """Line drawing of the logo motif: a house, two cupped hands and a beating heart. Draws itself when in view."""
    return f'''<svg class="{cls}" viewBox="0 0 240 220" aria-hidden="true" data-draw>
  <path class="ln" pathLength="1" d="M28 92 L120 18 L212 92"/>
  <path class="ln" pathLength="1" d="M48 78 V196 M192 78 V196"/>
  <path class="ln thin" pathLength="1" d="M64 120 C70 150 86 170 112 186 M176 120 C170 150 154 170 128 186"/>
  <path class="ln thin" pathLength="1" d="M78 132 C86 150 98 162 114 170 M162 132 C154 150 142 162 126 170"/>
  <path class="ln thin" pathLength="1" d="M112 186 V204 M128 186 V204"/>
  <g class="beat"><path class="hf" d="M120 146s-30-18-38-36c-6-14 2-28 16-28 9 0 16 5 22 13 6-8 13-13 22-13 14 0 22 14 16 28-8 18-38 36-38 36z"/></g>
</svg>'''

def ecg(cls='ecg'):
    """Heartbeat line that sweeps across a section."""
    return f'''<svg class="{cls}" viewBox="0 0 1200 120" preserveAspectRatio="none" aria-hidden="true">
  <path pathLength="1" d="M0 70 H340 L362 70 L378 38 L396 104 L414 14 L432 92 L448 70 H620 C640 70 646 52 660 52 C674 52 680 70 700 70 H1200"/>
</svg>'''

def floaters(n=9, cls='floaters'):
    """Small hearts drifting upward (pure CSS animation)."""
    out = []
    for i in range(n):
        left = (i * 37 + 7) % 96
        size = 10 + (i * 7) % 16
        dur = 11 + (i * 5) % 9
        delay = -(i * 2.3)
        out.append(f'<i style="left:{left}%;--s:{size}px;--t:{dur}s;--dl:{delay:.1f}s">{heart_svg()}</i>')
    return f'<div class="{cls}" aria-hidden="true">{"".join(out)}</div>'

def wave(cls='wave', fill='var(--bg)'):
    return f'''<svg class="{cls}" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">
  <path style="fill:{fill}" d="M0 46 C180 86 360 86 540 56 C720 26 900 6 1080 26 C1260 46 1350 66 1440 56 V90 H0 Z"/>
  <path class="w2" style="fill:{fill}" d="M0 60 C200 30 380 40 560 62 C760 86 960 80 1140 54 C1280 34 1380 40 1440 48 V90 H0 Z"/>
</svg>'''

def orn():
    """Divider ornament: line, heart, line. Draws on view."""
    return f'<div class="orn" data-draw aria-hidden="true"><svg viewBox="0 0 160 24"><path pathLength="1" d="M4 12 H62"/><path pathLength="1" d="M98 12 H156"/><path class="h" pathLength="1" d="M80 20s-11-6.5-13.5-12C65 4.6 67.4 2 70.6 2c3.4 0 5.4 2.2 9.4 6 4-3.8 6-6 9.4-6 3.2 0 5.6 2.6 4.1 6C91 13.5 80 20 80 20z"/></svg></div>'

def seal(text=None, cls='seal'):
    """Rotating circular text badge with a heart at its center."""
    t = text or (SITE['tagline'].upper() + ' • ')
    return f'''<div class="{cls}" aria-hidden="true"><svg viewBox="0 0 200 200">
  <defs><path id="sealPath" d="M100 100 m-74 0 a74 74 0 1 1 148 0 a74 74 0 1 1 -148 0"/></defs>
  <g class="spin"><text><textPath href="#sealPath" textLength="462">{html.escape(t)}</textPath></text></g>
  <path class="sh" transform="translate(70 70) scale(2.5)" d="{HEART_PATH}"/>
</svg></div>'''

# ───────────── Images ─────────────
def U(pid, w=1200):
    return f'https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=80'

def img(src, alt, cls='', eager=False, w=1200):
    if not src.startswith(('http', 'assets/')):
        src = U(src, w)
    load = 'eager" fetchpriority="high' if eager else 'lazy'
    c = f' class="{cls}"' if cls else ''
    return f'<img src="{src}" alt="{html.escape(alt)}" loading="{load}" decoding="async"{c}>'

# Photos of the home itself live in assets/img/home/. Captions are keyed by file name (without extension).
HOME_DIR = os.path.join(ROOT, 'assets', 'img', 'home')
CAPTIONS = {
 '01-front-garden': ('Curb appeal in full bloom', 'Vibrant rhododendrons, a flowering dogwood and a manicured lawn welcome every visitor to our single-story brick home on Bengal Court.'),
 '02-front-of-home': ('A gentle, accessible entrance', 'A wheelchair-friendly ramp with sturdy cedar rails leads to the front door, framed by blossoms and soft greenery, so arriving home is always easy.'),
 '03-living-room': ('Bright, airy living room', 'Blush-toned walls, wide-plank floors and plush power recliners create a calm, uncluttered space for conversation, favorite shows and family visits.'),
 '04-family-lounge': ('Room to relax together', 'The spacious open lounge flows straight into the dining room, keeping every resident close to the warmth and activity at the heart of the home.'),
 '05-dining-room': ('The family dining table', 'Home-cooked meals are shared around one table, with clearly marked exits and fire-safety equipment always close at hand.'),
 '06-kitchen': ('A spotless home kitchen', 'Our fully equipped kitchen is where fresh, balanced meals are prepared every day, tailored to each resident\'s tastes and dietary needs.'),
 '07-bedroom': ('Serene private bedroom', 'Natural light, crisp white linens and quiet surroundings: every bedroom is prepared to feel restful, personal and safe from the first night.'),
 '08-back-patio': ('Covered back patio', 'A sheltered outdoor dining spot overlooking a lush, fenced lawn, perfect for morning coffee, fresh air and long summer afternoons.'),
 '09-back-deck': ('Secure, fenced back deck', 'A level concrete deck with solid cedar railings lets residents enjoy sunshine and tree-top views in complete safety.'),
}
def home_photos():
    """[(path, title, comment)] for every photo in assets/img/home/, in file-name order."""
    if not os.path.isdir(HOME_DIR):
        return []
    out = []
    for f in sorted(os.listdir(HOME_DIR)):
        if not f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')): continue
        stem = os.path.splitext(f)[0]
        t, c = CAPTIONS.get(stem, (re.sub(r'^\d+[-_ ]*', '', stem).replace('-', ' ').capitalize(), ''))
        out.append(('assets/img/home/' + f, t, c))
    return out

def H(name):
    return 'assets/img/home/' + name + '.jpg'

def home_photo(i, fallback):
    """The i-th photo of the home, or a stock fallback until real photos are added."""
    p = home_photos()
    return p[i % len(p)][0] if p else fallback


# ───────────── Components ─────────────
def card(title, text, image, alt, ico, href=None, link='Learn more', tag=None, d=0):
    tagh = f'<span class="tag">{tag}</span>' if tag else ''
    linkh = f'<a class="card-link" href="{href}">{link} {sicon("arrow")}</a>' if href else ''
    return f'''<article class="card" data-reveal="up" data-draw style="--d:{d:.2f}s">
  <div class="card-media">{img(image, alt)}{tagh}</div>
  <div class="card-body"><div class="ico-badge">{icon(ico)}</div>
    <h3>{title}</h3><p>{text}</p>{linkh}</div>
</article>'''

def tile(title, text, image, alt, ico, d=0):
    return f'''<article class="tile" data-reveal="up" data-draw style="--d:{d:.2f}s">{img(image, alt)}
  <div class="tile-body"><div class="ico-badge">{icon(ico)}</div><h3>{title}</h3><p>{text}</p></div>
</article>'''

def mini(title, text, ico, d=0, n=None):
    nn = f'<span class="n">{n}</span>' if n else ''
    return f'<div class="mini" data-reveal="up" data-draw style="--d:{d:.2f}s">{nn}<div class="ico-badge">{icon(ico)}</div><h3>{title}</h3><p>{text}</p></div>'

def hint(title, text):
    return f'<aside class="hint" data-reveal="up">{sicon("bulb")}<div><b>{title}</b><p>{text}</p></div></aside>'

def checks(items):
    lis = ''.join(f'<li data-reveal="left" style="--d:{i*0.08:.2f}s">{heart_svg("ck")}<span>{t}</span></li>' for i, t in enumerate(items))
    return f'<ul class="checks">{lis}</ul>'

def faq(items):
    out = []
    for i, (q, a) in enumerate(items):
        out.append(f'<details data-reveal="up" style="--d:{min(i,6)*0.06:.2f}s"><summary>{q}<span class="pm">{sicon("plus")}</span></summary><div class="ans"><p>{a}</p></div></details>')
    return '<div class="faq">' + ''.join(out) + '</div>'

def sec_head(eyebrow, title, lead='', center=True):
    c = ' center' if center else ''
    l = f'<p class="lead" data-reveal="blur" style="--d:.2s">{lead}</p>' if lead else ''
    return f'<div class="sec-head{c}"><span class="eyebrow" data-reveal="up">{eyebrow}</span><h2 data-split>{title}</h2>{orn() if center else ""}{l}</div>'

def btn(label, href, kind='main', ico='arrow', ext=False):
    t = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="btn btn-{kind}" href="{href}"{t}><span>{label}</span>{sicon(ico)}</a>'

def marquee(words):
    seq = ''.join(f'<span>{w}</span>{heart_svg("mq")}' for w in words)
    return f'<div class="marquee" aria-hidden="true"><div class="mq-track">{seq}{seq}</div></div>'

def cta(title, text, image, alt):
    return f'''<section class="section"><div class="wrap"><div class="cta" data-reveal="zoom">
  <div class="cta-bg">{img(image, alt)}</div>{ecg('ecg cta-ecg')}{floaters(7)}
  <div class="cta-in">
    <span class="eyebrow light" data-reveal="up">Come see for yourself</span>
    <h2 data-split>{title}</h2>
    <p class="lead" data-reveal="blur">{text}</p>
    <div class="btn-row" data-reveal="up">{btn("Schedule a Tour","contact.html","light")}{btn("Call "+S["phone"],"tel:"+S["tel"],"ghost","phone")}</div>
  </div>
</div></div></section>'''

def page_hero(crumb, eyebrow, title, lead, image, alt):
    return f'''<section class="page-hero">
<div class="ph-bg">{img(image, alt, eager=True, w=1800)}</div>{ecg('ecg ph-ecg')}{floaters(6)}
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb" data-reveal="down"><a href="index.html">Home</a>{sicon("chev-r")}<span>{crumb}</span></nav>
  <span class="eyebrow light" data-reveal="up" style="--d:.1s">{eyebrow}</span>
  <h1 data-split style="--d:.15s">{title}</h1>
  <p class="lead" data-reveal="blur" style="--d:.45s">{lead}</p>
</div>{wave('wave ph-wave')}</section>'''

# ───────────── Navigation ─────────────
NAV = [
  ('Home', 'index.html', 'home', None),
  ('About', 'about.html', 'heart', None),
  ('Care & Services', None, 'hands', [
      ('Our Services', 'services.html', 'hands'),
      ('How It Works', 'how-it-works.html', 'compass'),
      ('Payment & Admissions', 'payment.html', 'coins')]),
  ('Our Home', 'our-home.html', 'eye', None),
  ('Resources', None, 'book', [
      ('Guides & Articles', 'resources.html', 'book'),
      ('FAQs', 'faqs.html', 'chat'),
      ('Careers', 'careers.html', 'brief')]),
  ('Contact', 'contact.html', 'mail', None),
]

def nav_html(active):
    out = []
    for label, href, ic, kids in NAV:
        if kids:
            cur = ' class="cur"' if any(k[1] == active for k in kids) else ''
            sub = ''.join(f'<a href="{h}"{" aria-current=page" if h == active else ""}><span class="di">{sicon(i)}</span>{l}</a>' for l, h, i in kids)
            out.append(f'<li class="has-drop"><button type="button" aria-haspopup="true" aria-expanded="false"{cur}>{label}{sicon("chev").replace("<svg", "<svg class=chev", 1)}</button><div class="drop">{sub}</div></li>')
        else:
            out.append(f'<li><a href="{href}"{" aria-current=page" if href == active else ""}>{label}</a></li>')
    return '<ul class="nav">' + ''.join(out) + '</ul>'

DRAWER_LABELS = {
  'index.html': 'Welcome', 'about.html': 'Story', 'services.html': 'Care Options',
  'how-it-works.html': 'Steps to Begin', 'payment.html': 'Insurance & Enrollment', 'our-home.html': 'Home Gallery',
  'resources.html': 'Tips & Insights', 'faqs.html': 'Questions', 'careers.html': 'Vacancies', 'contact.html': 'Connect',
}

def drawer_links(active):
    flat = []
    for label, href, ic, kids in NAV:
        if kids: flat += [(l, h, i) for l, h, i in kids]
        else: flat.append((label, href, ic))
    return ''.join(f'<a href="{h}"{" aria-current=page" if h == active else ""}>{sicon(i)}{html.escape(DRAWER_LABELS.get(h, l))}</a>' for l, h, i in flat)

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M12 2.5a9.5 9.5 0 0 0-8.2 14.3L2.5 21.5l4.8-1.3A9.5 9.5 0 1 0 12 2.5z"/><path fill="currentColor" d="M8.7 7.7c.2-.4.4-.4.7-.4h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .6l-.5.7c-.1.2-.2.4 0 .6.4.8 1 1.5 1.7 2.1.7.6 1.4.9 1.8 1.1.2.1.4.1.6-.1l.7-.9c.2-.2.4-.2.6-.1l1.8.9c.2.1.4.2.4.4.1.3 0 1.2-.5 1.7-.5.5-1.3.9-2.1.8-.8 0-2.6-.6-4.3-2.2-1.7-1.6-2.6-3.4-2.8-4.2-.2-.8.1-1.7.4-2z"/></svg>'

def quick_links(cls=''):
    items = [(sicon('phone'), 'tel:' + S['tel'], 'Call us', False), (WA_SVG, S['wa'], 'Message us on WhatsApp', True), (sicon('mail'), 'mailto:' + S['email'], 'Email us', False)]
    out = []
    for i, (svg, h, l, ext) in enumerate(items):
        e = ' target="_blank" rel="noopener"' if ext else ''
        rv = f' data-reveal="zoom" style="--d:{i*0.08:.2f}s"' if cls == 'lg' else ''
        out.append(f'<a href="{h}" aria-label="{l}"{e}{rv}>{svg}</a>')
    return f'<div class="social {cls}">{"".join(out)}</div>'

OLD_DOMAIN = 'preciousgiftadultfamilyhome.com'
AREAS = ['Centralia', 'Chehalis', 'Napavine', 'Winlock', 'Galvin', 'Rochester', 'Tenino', 'Lewis County']
PAGE_NAMES = {'about.html': 'About Us', 'services.html': 'Care & Services', 'how-it-works.html': 'How It Works',
              'our-home.html': 'Our Home', 'payment.html': 'Payment & Admissions', 'resources.html': 'Guides & Articles',
              'faqs.html': 'FAQs', 'careers.html': 'Careers', 'contact.html': 'Contact & Tours'}

def business_ld():
    base = 'https://' + S['domain']
    photos = [base + '/' + p for p, t, c in home_photos()][:6]
    return {
        '@type': ['LocalBusiness', 'MedicalBusiness'], '@id': base + '/#business',
        'name': 'Precious Gift Adult Family Home LLC',
        'alternateName': ['Precious Gift Adult Family Home', 'Precious Gift AFH', 'Precious Gift'],
        'description': ('Washington State DSHS licensed adult family home in Centralia, WA providing 24/7 personalized care, '
                        'medication management, dementia and memory care, mental health support, HIV/AIDS management, '
                        'developmental disability support and rehabilitation in a warm family home. '
                        f'Official website: {S["domain"]} (we no longer use {OLD_DOMAIN}).'),
        'slogan': S['tagline'], 'url': base + '/', 'logo': base + '/assets/img/logo.png',
        'image': photos or [base + '/assets/img/logo.png'],
        'telephone': '+1-253-217-8789', 'email': S['email'],
        'address': {'@type': 'PostalAddress', 'streetAddress': '710 Bengal Ct', 'addressLocality': 'Centralia',
                    'addressRegion': 'WA', 'postalCode': '98531', 'addressCountry': 'US'},
        'hasMap': S['maps'],
        'areaServed': [{'@type': 'City', 'name': a + ', WA'} if a != 'Lewis County' else {'@type': 'AdministrativeArea', 'name': 'Lewis County, WA'} for a in AREAS],
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
            'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
            'opens': '00:00', 'closes': '23:59'}],
        'founder': {'@type': 'Person', 'name': S['owner'], 'jobTitle': 'Owner & Provider'},
        'knowsAbout': ['Adult family home care', 'Dementia care', 'Memory care', 'Mental health support', 'HIV/AIDS management',
                       'Developmental disabilities', 'Rehabilitation support', 'Medication management', '24/7 personal care', 'Respite care'],
        'paymentAccepted': 'Long-term care insurance (Regence, Premera), Medicaid waiver programs, VA and Vet-Assist programs, private pay',
        'currenciesAccepted': 'USD',
        'contactPoint': [{'@type': 'ContactPoint', 'contactType': 'admissions', 'telephone': '+1-253-217-8789',
                          'email': S['email'], 'areaServed': 'US-WA', 'availableLanguage': 'English'}],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Care services', 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'areaServed': 'Centralia, WA'}} for n in
            ['Personalized care plans with 24/7 assistance', 'Health and medical support', 'Medication management',
             'Rehabilitation and recovery support', 'Dementia and memory care', 'Mental health support',
             'HIV/AIDS management', 'Developmental disability support', 'Respite and comfort care', 'Meals and nutrition']]},
    }

def page_ld(slug, full, desc, extra=None):
    base = 'https://' + S['domain']
    url = base + ('/' if slug == 'index.html' else '/' + slug[:-5])
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': base + '/'}]
    if slug != 'index.html':
        nm = PAGE_NAMES.get(slug)
        if slug.startswith('guide-'):
            crumbs.append({'@type': 'ListItem', 'position': 2, 'name': 'Guides & Articles', 'item': base + '/resources'})
            crumbs.append({'@type': 'ListItem', 'position': 3, 'name': full.split(' | ')[0], 'item': url})
        else:
            crumbs.append({'@type': 'ListItem', 'position': 2, 'name': nm or full.split(' | ')[0], 'item': url})
    graph = [
        business_ld(),
        {'@type': 'WebSite', '@id': base + '/#website', 'url': base + '/', 'name': 'Precious Gift Adult Family Home LLC',
         'publisher': {'@id': base + '/#business'}, 'inLanguage': 'en-US'},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': full, 'description': desc,
         'isPartOf': {'@id': base + '/#website'}, 'about': {'@id': base + '/#business'}, 'inLanguage': 'en-US',
         'breadcrumb': {'@id': url + '#breadcrumb'}},
        {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': crumbs},
    ] + (extra or [])
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/')

def layout(slug, title, desc, content, extra_ld=None):
    full = title if slug == 'index.html' else f'{title} | Precious Gift Adult Family Home, Centralia WA'
    canon = 'https://' + S['domain'] + ('/' if slug == 'index.html' else '/' + slug[:-5])
    og_img = 'https://' + S['domain'] + '/' + (home_photos()[1][0] if len(home_photos()) > 1 else 'assets/img/logo.png')
    schema = page_ld(slug, full, desc, extra_ld)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(full)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#630a21">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(full)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:alt" content="Precious Gift Adult Family Home LLC in Centralia, WA">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:site_name" content="Precious Gift Adult Family Home LLC">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(full)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{og_img}">
<meta name="geo.region" content="US-WA">
<meta name="geo.placename" content="Centralia, Washington">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="alternate" type="text/plain" href="/llms.txt" title="Information for AI assistants">
<link rel="icon" href="favicon.ico">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400;1,9..144,500&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
<script type="application/ld+json">{schema}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<div class="topbar"><div class="wrap">
  <div class="tb-left"><a href="tel:{S['tel']}">{sicon('phone')}{S['phone']}</a><a href="{S['wa']}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a><span class="tb-tag">{heart_svg('tb-h')}{S['tagline']}</span></div>
  <div class="tb-right">
    <a class="tb-extra" href="mailto:{S['email']}">{sicon('mail')}{S['email']}</a>
    <a class="tb-extra" href="{S['maps']}" target="_blank" rel="noopener">{sicon('pin')}{S['addr1']}, Centralia</a>
  </div>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Precious Gift Adult Family Home, home page"><img src="assets/img/logo.png" alt="Precious Gift Adult Family Home logo" width="784" height="572"></a>
  <nav aria-label="Main">{nav_html(slug)}</nav>
  <div class="header-cta">
    {btn('Schedule a Tour', 'contact.html')}
    <button class="burger" type="button" aria-label="Open menu" aria-expanded="false" data-menu-open><span></span></button>
  </div>
</div></header>
<div class="drawer">
  <div class="scrim" data-menu-close></div>
  <div class="panel" role="dialog" aria-label="Menu">
    <div class="panel-top"><img src="assets/img/logo.png" alt="Precious Gift Adult Family Home"><button class="panel-close" type="button" aria-label="Close menu" data-menu-close>{sicon('x')}</button></div>
    <nav>{drawer_links(slug)}</nav>
    <div class="panel-foot">{btn('Schedule a Tour', 'contact.html')}{btn('Call ' + S['phone'], 'tel:' + S['tel'], 'line', 'phone')}{quick_links()}</div>
  </div>
</div>
<main id="main">
{content}
</main>
<footer class="footer">{wave('wave f-wave')}<div class="f-glow" aria-hidden="true"></div><div class="wrap">
  <div class="f-grid">
    <div class="f-brand" data-reveal="up">
      <div class="f-logo"><img src="assets/img/logo.png" alt="Precious Gift Adult Family Home logo" loading="lazy"></div>
      <p>A Washington State licensed adult family home in Centralia, where every resident is cared for with patience, dignity and the warmth of family. Proudly serving Centralia, Chehalis and all of Lewis County.</p>
      {quick_links('lg')}
    </div>
    <div class="f-col" data-reveal="up" style="--d:.1s"><h4>Explore</h4><ul>
      <li><a href="about.html">About Us</a></li><li><a href="services.html">Our Services</a></li><li><a href="how-it-works.html">How It Works</a></li><li><a href="our-home.html">Our Home</a></li><li><a href="payment.html">Payment &amp; Admissions</a></li></ul></div>
    <div class="f-col" data-reveal="up" style="--d:.2s"><h4>Help</h4><ul>
      <li><a href="resources.html">Guides &amp; Articles</a></li><li><a href="faqs.html">FAQs</a></li><li><a href="careers.html">Careers</a></li><li><a href="contact.html">Contact &amp; Tours</a></li><li><a href="staff/">Staff Login</a></li></ul></div>
    <div class="f-col" data-reveal="up" style="--d:.3s"><h4>Visit &amp; Call</h4><ul class="f-contact">
      <li>{sicon('pin')}<a href="{S['maps']}" target="_blank" rel="noopener">{S['addr1']}<br>{S['addr2']}</a></li>
      <li>{sicon('phone')}<a href="tel:{S['tel']}">{S['phone']}</a></li>
      <li>{sicon('mail')}<a href="mailto:{S['email']}">{S['email']}</a></li>
      <li>{WA_SVG}<a href="{S['wa']}" target="_blank" rel="noopener">WhatsApp us</a></li>
      <li>{sicon('clock')}<span>Caregivers on site 24/7<br>Tours by appointment</span></li></ul>
      <div class="f-map"><iframe title="Map showing Precious Gift Adult Family Home in Centralia, WA" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{S['embed']}"></iframe></div></div>
  </div>
  <div class="f-bottom"><span>&copy; <span data-year>2026</span> Precious Gift Adult Family Home LLC. All rights reserved.</span><span>Licensed by Washington State DSHS &middot; Centralia, Lewis County</span></div>
  <p class="f-official">Our official website is <b>{S['domain']}</b>. We no longer use {OLD_DOMAIN}; please update any saved links or bookmarks.</p>
</div></footer>
<nav class="mbar" aria-label="Quick actions">
  <a href="tel:{S['tel']}">{sicon('phone')}Call</a>
  <a href="{S['wa']}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a>
  <a class="go" href="contact.html">{sicon('calendar')}Book a Tour</a>
</nav>
<button class="totop" type="button" aria-label="Back to top"><svg class="ring" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="21" pathLength="1"/></svg>{sicon('up')}</button>
<div class="lightbox" role="dialog" aria-label="Photo viewer"><button class="lb-close" type="button" aria-label="Close photo">{sicon('x')}</button><button class="lb-nav prev" type="button" aria-label="Previous photo">{sicon('chev-r')}</button><figure><img class="lb-img" alt=""><figcaption></figcaption></figure><button class="lb-nav next" type="button" aria-label="Next photo">{sicon('chev-r')}</button></div>
<script src="assets/site.js" defer></script>
</body>
</html>
'''
