# Oakmere site generator (optional maintenance tool; the site itself is plain HTML).
# Run from the repository root:  python3 tools/build.py
# Reads /data/products.js and the copy in tools/content.py + tools/legacy.py,
# then writes every page, sitemap.xml and llms.txt.
import html, json, os, re, sys
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import CATEGORIES, CAT_ORDER, PRODUCTS as COPY, FAQ, FAQ_PAGE, NEW_GUIDES, steps_html
import legacy

DOMAIN = 'https://oakmerewoodcare.com'
TODAY = '2026-12-03'
VER = '2'
TAGLINE = 'Care for things worth keeping.'
SUPPORT = 'Natural beeswax care for wood, kitchen and leather — small-batch made in Canada.'

# ------------------------------------------------------------------ data
def load_store():
    s = open(os.path.join(ROOT, 'data/products.js'), encoding='utf-8').read()
    start = s.index('{', s.index('window.OAKMERE'))
    end = s.rstrip().rindex('}') + 1
    return json.loads(s[start:end])

STORE = load_store()
SET = STORE['settings']
PROD = {p['id']: p for p in STORE['products']}
from blog import BLOG, TOPICS, TOPIC_OF
GUIDES = dict(legacy.A); GUIDES.update(NEW_GUIDES); GUIDES.update(BLOG)
for _p, _g in GUIDES.items(): _g.setdefault('topic', TOPIC_OF.get(_p, 'wood')); _g.setdefault('date', '2026-11-16')
MONTHS = 'January February March April May June July August September October November December'.split()
def nice_date(d): y, m, dd = d.split('-'); return f'{MONTHS[int(m)-1]} {int(dd)}, {y}'

def e(s): return html.escape(str(s), quote=True)
def url(p): return DOMAIN + p
def cap(s): return s[0].upper() + s[1:]

def amazon_ca(p):
    if p.get('asinCA'): return f'https://www.amazon.ca/dp/{p["asinCA"]}'
    if p.get('linkCA'): return p['linkCA']
    return 'https://www.amazon.ca/s?k=' + quote('Oakmere ' + p['name'])
def amazon_us(p): return f'https://www.amazon.com/dp/{p["asinUS"]}' if p.get('asinUS') else ''
def available(p): return p['status'] == 'available'
def price(p): return f'C${p["priceCAD"]}' if p.get('priceCAD') else ''
def img(name, alt, cls='', lazy=True, w=1200, h=1200, fetch=''):
    la = ' loading="lazy"' if lazy else ''
    fp = f' fetchpriority="{fetch}"' if fetch else ''
    c = f' class="{cls}"' if cls else ''
    return f'<img src="/images/{name}" alt="{e(alt)}" width="{w}" height="{h}"{c}{la}{fp} decoding="async">'

def alt_for(p, i=0):
    base = f'Oakmere {p["name"]}, {p["size"]}'
    return base if i == 0 else f'{base}, photo {i + 1}'

TREE_MASK = '<span class="tree" aria-hidden="true"></span>'
ICON = {
    'arrow': '<svg class="ic" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5"/></svg>',
    'menu': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
    'close': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg>',
    'pin': '<svg viewBox="0 0 24 24" aria-hidden="true" class="pin-ic"><path d="M12 2a10 10 0 0 0-3.6 19.3c-.1-.8-.2-2 0-2.9l1.3-5.4s-.3-.7-.3-1.6c0-1.5.9-2.7 2-2.7.9 0 1.4.7 1.4 1.6 0 1-.6 2.4-.9 3.7-.3 1.1.6 2 1.7 2 2 0 3.6-2.1 3.6-5.2 0-2.7-2-4.6-4.8-4.6-3.2 0-5.1 2.4-5.1 4.9 0 1 .4 2 .9 2.6.1.1.1.2.1.3l-.3 1.4c0 .2-.2.3-.4.2-1.4-.7-2.3-2.7-2.3-4.4 0-3.6 2.6-6.9 7.5-6.9 3.9 0 7 2.8 7 6.6 0 3.9-2.5 7.1-5.9 7.1-1.2 0-2.3-.6-2.6-1.3l-.7 2.7c-.3 1-1 2.2-1.4 3A10 10 0 1 0 12 2z"/></svg>',
    'check': '<svg class="ic" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.5l4 4 8-9"/></svg>',
}
WHY = [
    ('bee', 'Real beeswax', 'Every tin starts with natural Canadian beeswax, the traditional way to feed and protect wood and leather.',
     '<path d="M24 8l12 7v14l-12 7-12-7V15z"/><path d="M24 22l6-3.5M24 22l-6-3.5M24 22v7"/>'),
    ('free', 'Silicone- and solvent-free', 'No silicone build-up and no harsh solvents. Just waxes and food-grade oil.',
     '<circle cx="24" cy="24" r="15"/><path d="M13 13l22 22"/>'),
    ('batch', 'Small-batch', 'Poured and checked by hand in small batches, so every tin is fresh.',
     '<path d="M10 20h28v14a6 6 0 0 1-6 6H16a6 6 0 0 1-6-6z"/><path d="M14 20c0-5 4-9 10-9s10 4 10 9"/>'),
    ('maple', 'Made in Canada', 'A Canadian brand, built for Canadian homes and winters.',
     '<path d="M24 6l3 7 6-3-2 8 7 1-5 5 4 4-8 1v9h-10v-9l-8-1 4-4-5-5 7-1-2-8 6 3z"/>'),
]

# ------------------------------------------------------------------ navigation
MAIN_NAV = [(CATEGORIES[k]['name'], CATEGORIES[k]['path']) for k in CAT_ORDER] + [('How-To Guides', '/guides/')]
FOOT = [
    ('Shop', MAIN_NAV[:4] + [('Shop all', '/products/')]),
    ('How-to guides', [('Beeswax polish on furniture', '/guides/how-to-polish-wood-furniture/'),
                       ('Oil and condition a cutting board', '/guides/how-to-oil-and-condition-a-cutting-board/'),
                       ('Waterproof leather boots', '/guides/how-to-waterproof-leather-boots-with-beeswax/'),
                       ('Restore dry wood furniture', '/guides/how-to-restore-dry-wood-furniture/'),
                       ('Cutting board care', '/guides/how-to-care-for-a-cutting-board/'),
                       ('Wood care myths', '/guides/wood-care-myths/'),
                       ('All guides', '/guides/')]),
    ('Learn', [('Beeswax wood polish', '/beeswax-wood-polish/'), ('Furniture polish', '/furniture-polish/'),
               ('Cutting board wax', '/cutting-board-wax/'), ('Food-safe wood finish', '/food-safe-wood-finish/'),
               ('Canadian wood care', '/made-in-canada-wood-care/'), ('Videos', '/videos/')]),
    ('Oakmere', [('About', '/about/'), ('FAQ', '/faq/'), ('Contact', '/contact/'), ('Privacy policy', '/privacy/')]),
]

def logo(cls='logo'):
    return f'<a class="{cls}" href="/" aria-label="Oakmere home">{TREE_MASK}<span class="logo-name">Oakmere</span></a>'

def header(cur):
    def link(t, h):
        cur_attr = ' aria-current="page"' if (cur == h or (h != '/' and cur.startswith(h))) else ''
        return f'<li><a href="{h}"{cur_attr}>{e(t)}</a></li>'
    main = ''.join(link(t, h) for t, h in MAIN_NAV)
    extra = ''.join(link(t, h) for t, h in [('Shop all', '/products/'), ('About', '/about/'), ('FAQ', '/faq/'), ('Contact', '/contact/')])
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="announce"><p>Free shipping on Prime orders · Now on Amazon.ca</p></div>
<header class="site-header">
  <div class="wrap hdr">
    <button type="button" class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="Open menu">{ICON['menu']}</button>
    {logo()}
    <nav class="nav" id="nav" aria-label="Main">
      <div class="nav-top">{logo('logo logo-drawer')}<button type="button" class="nav-close" aria-label="Close menu">{ICON['close']}</button></div>
      <ul class="nav-main">{main}</ul>
      <ul class="nav-extra">{extra}</ul>
      <a class="btn btn-dark nav-shop" data-shop href="{e(SET['shopUrl'])}" target="_blank" rel="noopener sponsored">Shop on Amazon.ca</a>
    </nav>
    <a class="btn btn-dark shop-btn" data-shop href="{e(SET['shopUrl'])}" target="_blank" rel="noopener sponsored">Shop<span class="hide-sm">&nbsp;on Amazon</span></a>
  </div>
  <div class="nav-scrim" hidden></div>
</header>'''

def signup_band():
    return '''<section class="signup" aria-labelledby="nl-h">
  <div class="wrap signup-inner">
    <div>
      <h2 id="nl-h">Get 10% off your next order + care tips</h2>
      <p>Seasonal care reminders, new product news and your 10% code. No spam, unsubscribe anytime.</p>
    </div>
    <form class="signup-form" data-signup novalidate>
      <label class="sr-only" for="nl-email">Email address</label>
      <div class="field-row"><input id="nl-email" type="email" name="email" autocomplete="email" placeholder="Your email address" required><button class="btn btn-dark" type="submit">Get my 10% code</button></div>
      <p class="consent">By signing up you agree to receive emails from Oakmere (Denejo Inc.). Unsubscribe anytime. See our <a href="/privacy/">Privacy Policy</a>.</p>
      <p class="form-msg" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>'''

def dialogs():
    return '''<dialog class="popup" id="signup-popup" aria-labelledby="pop-h">
  <button type="button" class="pop-x" data-close aria-label="Close">&times;</button>
  <span class="tree pop-tree" aria-hidden="true"></span>
  <h2 id="pop-h">10% off your next order + wood care tips</h2>
  <form class="signup-form" data-signup novalidate>
    <label class="sr-only" for="pop-email">Email address</label>
    <input id="pop-email" type="email" name="email" autocomplete="email" placeholder="Your email address" required>
    <button class="btn btn-gold" type="submit">Get my 10% code</button>
    <p class="consent">You agree to emails from Oakmere (Denejo Inc.). Unsubscribe anytime. <a href="/privacy/">Privacy</a></p>
    <p class="form-msg" role="status" aria-live="polite"></p>
  </form>
  <button type="button" class="pop-no" data-close>No thanks</button>
</dialog>
<dialog class="popup" id="notify-popup" aria-labelledby="notify-h">
  <button type="button" class="pop-x" data-close aria-label="Close">&times;</button>
  <span class="tree pop-tree" aria-hidden="true"></span>
  <h2 id="notify-h">Get notified when it launches</h2>
  <p class="pop-sub" data-notify-name></p>
  <form class="signup-form" data-signup data-notify-form novalidate>
    <label class="sr-only" for="notify-email">Email address</label>
    <input id="notify-email" type="email" name="email" autocomplete="email" placeholder="Your email address" required>
    <button class="btn btn-gold" type="submit">Notify me</button>
    <p class="consent">You agree to emails from Oakmere (Denejo Inc.) about this product and our news. Unsubscribe anytime. <a href="/privacy/">Privacy</a></p>
    <p class="form-msg" role="status" aria-live="polite"></p>
  </form>
</dialog>'''

def footer():
    cols = ''.join(
        f'<details class="fcol" open><summary><h2>{e(t)}</h2><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></summary>'
        f'<ul>{"".join(f"<li><a href={chr(34)}{h}{chr(34)}>{e(n)}</a></li>" for n, h in links)}</ul></details>'
        for t, links in FOOT)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="fgrid">
      <div class="fbrand">
        {logo('logo logo-foot')}
        <p class="f-tag">{TAGLINE}</p>
        <p>Natural beeswax care for wood, kitchen and leather, small-batch made in Canada.</p>
        <a class="f-email" href="mailto:{SET['contactEmail']}">{SET['contactEmail']}</a>
        <a class="btn btn-line f-pin" data-pin-follow href="{e(SET['pinterestUrl'])}" target="_blank" rel="noopener me">{ICON['pin']}Oakmere on Pinterest</a>
      </div>
      <nav class="fnav" aria-label="Footer">{cols}</nav>
    </div>
    <div class="fbottom">
      <p>&copy; <span data-year>2026</span> Denejo Inc. All rights reserved. Oakmere&trade; is a trademark of Denejo Inc.</p>
      <p>Amazon, Amazon.ca and Amazon.com are trademarks of Amazon.com, Inc. or its affiliates.</p>
    </div>
  </div>
</footer>'''

def crumbs_html(crumbs):
    lis = ''.join(f'<li><span aria-current="page">{e(t)}</span></li>' if i == len(crumbs) - 1 else f'<li><a href="{h}">{e(t)}</a></li>'
                  for i, (t, h) in enumerate(crumbs))
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'

# ------------------------------------------------------------------ JSON-LD
def org_ld():
    return {'@type': 'Organization', '@id': DOMAIN + '/#org', 'name': 'Oakmere', 'alternateName': 'Oakmere Wood Care',
            'url': DOMAIN + '/', 'logo': {'@type': 'ImageObject', 'url': DOMAIN + '/assets/icons/icon-512.png', 'width': 512, 'height': 512},
            'slogan': TAGLINE,
            'description': 'Canadian maker of natural beeswax care for wood, kitchen and leather: beeswax wood polish, butcher block conditioner, cutting board oil and boot wax.',
            'email': SET['contactEmail'],
            'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer service', 'email': SET['contactEmail'], 'availableLanguage': ['en', 'fr']},
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Kingston', 'addressRegion': 'ON', 'addressCountry': 'CA'},
            'parentOrganization': {'@type': 'Organization', 'name': 'Denejo Inc.'}, 'areaServed': ['CA', 'US'],
            'sameAs': [SET['pinterestUrl'], SET['shopUrl']]}

def website_ld():
    return {'@type': 'WebSite', '@id': DOMAIN + '/#website', 'url': DOMAIN + '/', 'name': 'Oakmere', 'publisher': {'@id': DOMAIN + '/#org'}, 'inLanguage': 'en-CA'}

def crumbs_ld(path, crumbs):
    return {'@type': 'BreadcrumbList', '@id': url(path) + '#breadcrumb',
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t, 'item': url(h)} for i, (t, h) in enumerate(crumbs)]}

def faq_ld(path, qas):
    strip = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s))).strip()
    return {'@type': 'FAQPage', '@id': url(path) + '#faq',
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in qas]}

def product_ld(pid):
    p = PROD[pid]; c = COPY.get(pid, {}); path = p['page']
    d = {'@type': 'Product', '@id': url(path) + '#product', 'sku': pid, 'name': 'Oakmere ' + p['name'],
         'description': c.get('desc', ''), 'image': [url('/images/' + i) for i in p['images']],
         'brand': {'@type': 'Brand', 'name': 'Oakmere'}, 'manufacturer': {'@id': DOMAIN + '/#org'},
         'countryOfOrigin': {'@type': 'Country', 'name': 'Canada'}, 'size': p['size'], 'url': url(path),
         'category': CATEGORIES[p['category']]['name']}
    if c.get('ingredients'): d['material'] = ', '.join(c['ingredients'])
    if available(p) and p.get('priceCAD'):
        offers = [{'@type': 'Offer', 'url': amazon_ca(p), 'price': p['priceCAD'], 'priceCurrency': 'CAD',
                   'availability': 'https://schema.org/InStock', 'itemCondition': 'https://schema.org/NewCondition',
                   'eligibleRegion': {'@type': 'Country', 'name': 'CA'}, 'seller': {'@type': 'Organization', 'name': 'Amazon.ca'}}]
        if p.get('asinUS') and p.get('priceUSD'):
            offers.append({'@type': 'Offer', 'url': amazon_us(p), 'price': p['priceUSD'], 'priceCurrency': 'USD',
                           'availability': 'https://schema.org/InStock', 'itemCondition': 'https://schema.org/NewCondition',
                           'eligibleRegion': {'@type': 'Country', 'name': 'US'}, 'seller': {'@type': 'Organization', 'name': 'Amazon.com'}})
        d['offers'] = offers
    return d

VIDEOS = {
    'polish': dict(file='oakmere-beeswax-wood-polish-video', poster='oakmere-beeswax-wood-polish-video-poster.jpg', dur='PT13S',
                   title='Oakmere Beeswax Wood Polish brings tired wood back to life',
                   desc='A dull dining table and dresser restored to a rich, hand-rubbed glow with Oakmere Beeswax Wood Polish & Conditioner.'),
    'block': dict(file='oakmere-butcher-block-conditioner-video', poster='oakmere-butcher-block-conditioner-video-poster.jpg', dur='PT13S',
                  title='From dry to deep and rich: Oakmere Butcher Block Conditioner',
                  desc='A dry end-grain cutting board conditioned with Oakmere Butcher Block Conditioner, before and after.'),
    'boot': dict(file='oakmere-boot-wax-video', poster='oakmere-boot-wax-video-poster.jpg', dur='PT10S',
                 title='Oakmere Boot Wax brings dry leather boots back to life',
                 desc='Dull, dry leather work boots conditioned and waterproofed with Oakmere Boot Wax & Leather Conditioner, before and after.'),
    'oil': dict(file='oakmere-cutting-board-oil-video', poster='oakmere-cutting-board-oil-video-poster.jpg', dur='PT10S',
                title='Oakmere Cutting Board Oil and Butcher Block Conditioner in action',
                desc='Oil soaks in, conditioner seals, and water beads right off the board.'),
}
def video_ld(key, path):
    v = VIDEOS[key]
    return {'@type': 'VideoObject', '@id': url(path) + '#video-' + key, 'name': v['title'], 'description': v['desc'],
            'thumbnailUrl': [url('/images/' + v['poster'])], 'uploadDate': '2026-11-16T09:00:00-05:00', 'duration': v['dur'],
            'contentUrl': url(f'/assets/video/{v["file"]}.mp4'), 'publisher': {'@id': DOMAIN + '/#org'}}
CAT_VIDEOS = {'wood-care': ['polish'], 'kitchen-care': ['block', 'oil'], 'leather-care': ['boot'], 'kits-gifts': ['polish', 'block', 'oil', 'boot']}
VIDEO_PRODUCT = {'polish': 'wood-polish-200g', 'block': 'butcher-block-200g', 'oil': 'cutting-board-oil', 'boot': 'boot-wax-200g'}
def videos_band(keys, title='See it in action', sub='', band='band'):
    cards = ''.join(video_block(k) for k in keys)
    cls = 'videos vgrid' + (' vgrid-1' if len(keys) == 1 else '')
    p = f'<p>{e(sub)}</p>' if sub else ''
    return (f'<section class="{band}" aria-labelledby="vid-h"><div class="wrap"><div class="sec-head"><h2 id="vid-h">{e(title)}</h2>{p}</div>'
            f'<div class="{cls}">{cards}</div></div></section>')
def video_block(key, tag='h3'):
    v = VIDEOS[key]
    return (f'<figure class="video-card"><video controls playsinline preload="none" width="1280" height="720" poster="/images/{v["poster"]}" aria-label="{e(v["title"])}">'
            f'<source src="/assets/video/{v["file"]}.mp4" type="video/mp4">Your browser cannot play this video.</video>'
            f'<figcaption><{tag}>{e(v["title"])}</{tag}></figcaption></figure>')

# ------------------------------------------------------------------ page shell
PAGES = {}
def page(path, title, desc, body, crumbs=None, ld=(), og=None, og_type='website', robots='index, follow, max-image-preview:large', prod=None):
    canonical = url(path)
    og = og or '/assets/og/' + ('home' if path == '/' else path.strip('/').replace('/', '-')) + '.jpg'
    graph = [org_ld(), website_ld(), {'@type': 'WebPage', '@id': canonical + '#webpage', 'url': canonical, 'name': title, 'description': desc,
             'isPartOf': {'@id': DOMAIN + '/#website'}, 'inLanguage': 'en-CA', 'primaryImageOfPage': {'@type': 'ImageObject', 'url': url(og)},
             **({'breadcrumb': {'@id': canonical + '#breadcrumb'}} if crumbs else {})}]
    if crumbs: graph.append(crumbs_ld(path, crumbs))
    graph.extend(ld)
    ldj = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    pm = ''
    if prod and available(PROD[prod]) and PROD[prod].get('priceCAD'):
        pm = (f'<meta property="product:brand" content="Oakmere">\n<meta property="product:availability" content="in stock">\n'
              f'<meta property="product:price:amount" content="{PROD[prod]["priceCAD"]}">\n<meta property="product:price:currency" content="CAD">\n')
    art = f'<meta property="article:published_time" content="{TODAY}">\n<meta property="article:author" content="Oakmere">\n' if og_type == 'article' else ''
    canon = '' if path == '/404.html' else f'<link rel="canonical" href="{canonical}">\n'
    return f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{canon}<meta name="robots" content="{robots}">
<meta name="theme-color" content="#2c1a0e">
<meta property="og:site_name" content="Oakmere">
<meta property="og:locale" content="en_CA">
<meta property="og:type" content="{'product' if prod else og_type}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{url(og)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(title)}">
{pm}{art}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{url(og)}">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/fraunces-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/hanken-grotesk-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={VER}">
<script type="application/ld+json" id="ld">{ldj}</script>
</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{signup_band()}
{footer()}
{dialogs()}
<script src="/data/products.js?v={VER}" defer></script>
<script src="/assets/js/site.js?v={VER}" defer></script>
</body>
</html>
'''

def out(path, title, desc, html_, kind='page', priority='0.7'):
    if path != '/404.html':
        PAGES[path] = dict(title=title, desc=desc, kind=kind, priority=priority)
    fp = ROOT + (path + 'index.html' if path.endswith('/') else path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(html_)

# ------------------------------------------------------------------ components
def cat_chip(cat):
    c = CATEGORIES[cat]
    return f'<a class="chip tone-{c["tone"]}" href="{c["path"]}">{e(c["name"])}</a>'

def action_html(p, big=False):
    """Buy button or notify button. Rebuilt by site.js from /data/products.js."""
    if available(p):
        label = 'Buy on Amazon.ca' if big else 'Buy on Amazon'
        return f'<a class="btn btn-buy{" btn-lg" if big else ""}" href="{e(amazon_ca(p))}" target="_blank" rel="noopener sponsored">{label}</a>'
    return f'<button type="button" class="btn btn-notify{" btn-lg" if big else ""}" data-notify="{e(p["name"])}">Notify me</button>'

def pcard(pid, h='h3', lazy=True):
    p = PROD[pid]
    badge = '<span class="badge">Coming soon</span>' if not available(p) else ('<span class="badge badge-gold">Best seller</span>' if p.get('bestSeller') else '')
    im = img(p['images'][0], alt_for(p), lazy=lazy)
    link_open, link_close = (f'<a class="pc-img" href="{p["page"]}" tabindex="-1" aria-hidden="true">', '</a>') if p['page'] else ('<div class="pc-img">', '</div>')
    name = f'<a href="{p["page"]}">{e(p["name"])}</a>' if p['page'] else e(p['name'])
    pr = price(p) if available(p) else 'Coming soon'
    return (f'<article class="pcard" data-pid="{pid}">{link_open}{im}{badge}{link_close}'
            f'<div class="pc-body">{cat_chip(p["category"])}<{h} class="pc-name">{name}</{h}>'
            f'<p class="pc-size">{e(p["size"])}</p><p class="pc-price" data-f="price">{pr}</p>'
            f'<div class="pc-action" data-f="action">{action_html(p)}</div></div></article>')

def grid(pids, h='h3', cls=''):
    return f'<div class="pgrid{(" " + cls) if cls else ""}">' + ''.join(pcard(i, h) for i in pids) + '</div>'

def faq_list(qas, open_first=False):
    return '<div class="faqs">' + ''.join(
        f'<details{" open" if open_first and i == 0 else ""}><summary>{e(q)}</summary><div class="ans">{a}</div></details>'
        for i, (q, a) in enumerate(qas)) + '</div>'

def guide_title(path):
    g = GUIDES.get(path)
    return cap(g['h1']) if g else {'/guides/': 'All guides'}.get(path, path)

def guide_card(path, h='h3'):
    g = GUIDES[path]
    tag = 'How-to guide' if g['kind'] == 'guide' else 'Learn'
    first = g['lede'].split('. ')[0].rstrip('.') + '.'
    return (f'<article class="gcard"><div class="gimg">{img(g["photo"], "", w=1200, h=675)}</div>'
            f'<div class="gbody"><span class="gtag">{tag}</span><{h}><a href="{path}">{e(guide_title(path))}</a></{h}><p>{e(first)}</p></div></article>')

def pin_save(path, media, desc):
    href = ('https://www.pinterest.com/pin/create/button/?url=' + quote(url(path), safe='') + '&media=' + quote(url(media), safe='') + '&description=' + quote(desc, safe=''))
    return f'<a class="pin-save" href="{href}" target="_blank" rel="noopener" aria-label="Save to Pinterest">{ICON["pin"]}Save</a>'

def pin_slot(slug, path, desc):
    imgp = f'/assets/pins/{slug}-pin.jpg'
    return (f'<figure class="pin-slot"><div class="pin-frame"><img src="{imgp}" alt="{e(desc)}" width="1000" height="1500" loading="lazy" decoding="async">'
            f'{pin_save(path, imgp, desc)}</div><figcaption>Pin this for later. It links back to this page.</figcaption></figure>')

def related_links(paths, heading='Keep reading'):
    names = {**{p: guide_title(p) for p in GUIDES}, **{CATEGORIES[k]['path']: 'Shop ' + CATEGORIES[k]['name'] for k in CAT_ORDER},
             **{PROD[i]['page']: 'Oakmere ' + PROD[i]['name'] for i in PROD if PROD[i]['page']},
             '/about/': 'About Oakmere', '/faq/': 'Frequently asked questions', '/products/': 'Shop all', '/guides/': 'All guides'}
    lis = ''.join(f'<li><a href="{p}">{e(names.get(p, p))}</a></li>' for p in paths)
    return f'<nav class="related" aria-label="Related pages"><h2>{heading}</h2><ul>{lis}</ul></nav>'

def product_cta(pid):
    p = PROD[pid]; c = COPY[pid]; cat = CATEGORIES[p['category']]
    pr = price(p) if available(p) else 'Coming soon'
    return (f'<aside class="product-cta tone-{cat["tone"]}" data-pid="{pid}" aria-label="Shop {e(p["name"])}">'
            f'<a class="pcta-img" href="{p["page"]}" tabindex="-1" aria-hidden="true">{img(p["images"][0], "")}</a>'
            f'<div><p class="pcta-kicker">{e(cat["name"])}</p><h2><a href="{p["page"]}">Oakmere {e(p["name"])}</a></h2>'
            f'<p>{e(c["tagline"])}</p><p class="pcta-meta"><span>{e(p["size"])}</span> <strong data-f="price">{pr}</strong></p>'
            f'<div data-f="action">{action_html(p)}</div></div></aside>')

def gallery_strip(heading='From the gallery', text='Wood, kitchen and leather care ideas to save for later.'):
    items = [(PROD[i]['page'], PROD[i]['page'].strip('/').split('/')[-1], 'Oakmere ' + PROD[i]['name'])
             for i in PROD if PROD[i]['page']]
    items += [(p, p.strip('/').split('/')[-1], g['pin'][0]) for p, g in GUIDES.items()]
    cards = ''.join(f'<a class="pin-card" href="{p}"><img src="/assets/pins/{s}-pin.jpg" alt="{e(t)}" width="1000" height="1500" loading="lazy" decoding="async"></a>'
                    for p, s, t in items)
    return f'''<section class="band gallery-band" data-pinterest aria-labelledby="pin-h">
  <div class="wrap sec-head"><h2 id="pin-h">{e(heading)}</h2><p>{e(text)}</p></div>
  <div class="pin-marquee" data-pin-marquee tabindex="0" role="region" aria-label="Oakmere pins from Pinterest"><div class="pin-track">{cards}</div></div>
  <div class="wrap pin-follow"><a class="btn btn-pin" data-pin-follow href="{e(SET['pinterestUrl'])}" target="_blank" rel="noopener">{ICON['pin']}Follow Oakmere on Pinterest</a></div>
</section>'''

def why_block():
    items = ''.join(f'<li><svg viewBox="0 0 48 48" aria-hidden="true">{svg}</svg><h3>{e(t)}</h3><p>{e(d)}</p></li>' for _, t, d, svg in WHY)
    return f'<ul class="why">{items}</ul>'

# ------------------------------------------------------------------ pages
BEST = [i for i in PROD if PROD[i].get('bestSeller')]

def home():
    tiles = ''.join(
        f'<a class="ctile tone-{CATEGORIES[k]["tone"]}" href="{CATEGORIES[k]["path"]}">{img(CATEGORIES[k]["image"], CATEGORIES[k]["image_alt"], w=960, h=1200)}'
        f'<span class="ctile-label"><span class="ctile-name">{e(CATEGORIES[k]["name"])}</span><span class="ctile-cta"><span class="cta-text">Shop now</span> {ICON["arrow"]}</span></span></a>'
        for k in CAT_ORDER)
    teasers = ''.join(guide_card(p) for p in ['/guides/how-to-polish-wood-furniture/', '/guides/how-to-oil-and-condition-a-cutting-board/', '/guides/how-to-waterproof-leather-boots-with-beeswax/'])
    body = f'''<section class="hero" aria-labelledby="hero-h">
  <div class="hero-media">{img('hero-home.jpg', 'Open tin of Oakmere Beeswax Wood Polish & Conditioner beside honeycomb on a polished wooden dresser', lazy=False, w=1254, h=940, fetch='high')}</div>
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <h1 id="hero-h">{TAGLINE}</h1>
      <p class="hero-sub">{SUPPORT}</p>
      <div class="ctas"><a class="btn btn-gold btn-lg" href="/wood-care/">Shop Wood Care</a><a class="btn btn-ghost btn-lg" href="/leather-care/">Shop Leather Care</a></div>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="cat-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="cat-h">Shop by category</h2></div>
    <div class="ctiles">{tiles}</div>
  </div>
</section>

<section class="band band-paper" aria-labelledby="best-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="best-h">Best sellers</h2><p><a class="text-link" href="/products/">Shop all products</a></p></div>
    {grid(BEST)}
  </div>
</section>

<section class="band" aria-labelledby="why-h">
  <div class="wrap">
    <div class="sec-head center-head"><h2 id="why-h">Why Oakmere</h2></div>
    {why_block()}
  </div>
</section>

<section class="band band-paper" aria-labelledby="g-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="g-h">How-to guides</h2><p><a class="text-link" href="/guides/">See all guides</a></p></div>
    <div class="gcards">{teasers}</div>
  </div>
</section>

{gallery_strip()}'''
    title = 'Oakmere | Beeswax Wood Polish, Butcher Block Conditioner & Boot Wax, Canada'
    desc = 'Natural beeswax care made in Canada: beeswax wood polish, butcher block conditioner, cutting board oil and boot wax & leather conditioner. Shop on Amazon.ca.'
    ld = [{'@type': 'ItemList', '@id': url('/') + '#best', 'name': 'Best sellers',
           'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'url': url(PROD[i]['page']), 'name': 'Oakmere ' + PROD[i]['name']} for n, i in enumerate(BEST)]}]
    out('/', title, desc, page('/', title, desc, body, ld=ld), priority='1.0')

def category(k):
    c = CATEGORIES[k]; path = c['path']
    pids = [i for i in PROD if PROD[i]['category'] == k]
    if k == 'kits-gifts': pids = ['wood-polish-2-pack'] + pids
    if k == 'wood-care': pids += ['wood-care-kit']
    if k == 'leather-care': pids += ['boot-care-kit']
    if k == 'kitchen-care': pids += ['cutting-board-care-set']
    crumbs = [('Home', '/'), (c['name'], path)]
    topic = {'wood-care': 'wood', 'kitchen-care': 'kitchen', 'leather-care': 'leather'}.get(k)
    gl = [p for p in sorted(GUIDES, key=lambda p: GUIDES[p]['date'], reverse=True) if p.startswith('/guides/') and GUIDES[p]['topic'] == topic][:6] if topic else c['guides']
    for g in c['guides']:
        if len(gl) < 3 and g not in gl: gl.append(g)
    guides = ''.join(guide_card(g) for g in gl)
    more_href = f'/guides/#{topic}' if topic else '/guides/'
    soon_note = ''
    if k == 'leather-care':
        soon_note = f'''<div class="notify-band tone-leather"><div><h2>Be first to know</h2><p>The Oakmere Boot Wax &amp; Leather Conditioner launches soon on Amazon.ca. Leave your email and we will tell you the day it is available.</p></div>
<form class="signup-form" data-signup data-notify-product="Boot Wax &amp; Leather Conditioner" novalidate><label class="sr-only" for="cat-notify">Email address</label>
<div class="field-row"><input id="cat-notify" type="email" name="email" autocomplete="email" placeholder="Your email address" required><button class="btn btn-gold" type="submit">Notify me</button></div>
<p class="consent">You agree to emails from Oakmere (Denejo Inc.) about this product and our news. Unsubscribe anytime. <a href="/privacy/">Privacy</a></p><p class="form-msg" role="status" aria-live="polite"></p></form></div>'''
    body = f'''<header class="cat-banner tone-{c["tone"]}">
  <div class="wrap cat-inner">
    <div class="cat-copy">{crumbs_html(crumbs)}<h1>{e(c["h1"])}</h1><p>{e(c["intro"])}</p></div>
    <div class="cat-img">{img(c["image"], c["image_alt"], lazy=False, w=960, h=1200, fetch='high')}</div>
  </div>
</header>
<section class="band" aria-label="{e(c['name'])} products">
  <div class="wrap">
    {grid(pids, 'h2')}
    {soon_note}
  </div>
</section>
{videos_band(CAT_VIDEOS[k], 'See it in action', '', 'band band-dark') if k in CAT_VIDEOS else ''}
<section class="band band-paper" aria-labelledby="cg-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="cg-h">Guides for {e(c["name"].lower())}</h2><p><a class="text-link" href="/guides/">See all guides</a></p></div>
    <div class="gcards">{guides}</div>
    <div class="ctas center-row mt"><a class="btn btn-line" href="{more_href}">More {e(c["name"].lower())} guides</a></div>
  </div>
</section>
<section class="band" aria-labelledby="cf-h">
  <div class="wrap faq-split">
    <div><h2 id="cf-h">{e(c["name"])} questions</h2><p class="muted">More answers in the <a href="/faq/">full FAQ</a>.</p></div>
    {faq_list(c["faqs"])}
  </div>
</section>'''
    items = [{'@type': 'ListItem', 'position': n + 1, 'url': url(PROD[i]['page']) if PROD[i]['page'] else url(path), 'name': 'Oakmere ' + PROD[i]['name']} for n, i in enumerate(pids)]
    ld = [video_ld(v, path) for v in CAT_VIDEOS.get(k, [])] + [faq_ld(path, c['faqs']), {'@type': 'CollectionPage', '@id': url(path) + '#collection', 'name': c['name'], 'url': url(path),
          'mainEntity': {'@type': 'ItemList', 'itemListElement': items}}]
    out(path, c['title'], c['desc'], page(path, c['title'], c['desc'], body, crumbs=crumbs, ld=ld), kind='category', priority='0.9')

def product(pid):
    p = PROD[pid]; c = COPY[pid]; cat = CATEGORIES[p['category']]; path = p['page']
    crumbs = [('Home', '/'), (cat['name'], cat['path']), (p['name'], path)]
    main = img(p['images'][0], alt_for(p), lazy=False, fetch='high')
    thumbs = ''
    if len(p['images']) > 1:
        thumbs = '<ul class="thumbs">' + ''.join(
            f'<li><button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-src="/images/{n}" data-alt="{e(alt_for(p, i))}" aria-label="Show photo {i + 1}">'
            f'<img src="/images/{n}" alt="" width="120" height="120" loading="lazy" decoding="async"></button></li>' for i, n in enumerate(p['images'])) + '</ul>'
    slug = path.strip('/').split('/')[-1]
    pin_desc = f'Oakmere {p["name"]}: {c["tagline"]}'
    gallery = f'<div class="gallery" data-gallery><div class="gallery-main">{main}{pin_save(path, "/images/" + p["images"][0], pin_desc)}</div>{thumbs}</div>'
    if available(p):
        us = f'<p class="us-link" data-f="us">In the United States? <a href="{e(amazon_us(p))}" target="_blank" rel="noopener sponsored">Buy on Amazon.com</a></p>' if amazon_us(p) else '<p class="us-link" data-f="us" hidden></p>'
        act = action_html(p, big=True)
        pr = price(p)
    else:
        us = '<p class="us-link" data-f="us" hidden></p>'
        pr = 'Coming soon'
        act = f'''<form class="signup-form notify-inline" data-signup data-notify-product="{e(p["name"])}" novalidate>
<p class="notify-lead">Leave your email and we will tell you the day it is on Amazon.ca.</p>
<label class="sr-only" for="pdp-notify">Email address</label>
<div class="field-row"><input id="pdp-notify" type="email" name="email" autocomplete="email" placeholder="Your email address" required><button class="btn btn-buy" type="submit">Notify me</button></div>
<p class="consent">You agree to emails from Oakmere (Denejo Inc.) about this product and our news. Unsubscribe anytime. <a href="/privacy/">Privacy</a></p>
<p class="form-msg" role="status" aria-live="polite"></p></form>'''
    bullets = ''.join(f'<li>{ICON["check"]}<span>{e(b)}</span></li>' for b in c['bullets'])
    faqs = [FAQ[k] for k in c['faqs']]
    ingredients = ''.join(f'<li>{e(i)}</li>' for i in c['ingredients'])
    facts = [('Brand', 'Oakmere'), ('Product', p['name']), ('Category', cat['name']), ('Size', p['size']),
             ('Ingredients', ', '.join(c['ingredients'])), ('Made in', 'Canada'), ('Use on', ', '.join(c['uses']))]
    if 'leather' not in p['category']: facts.insert(5, ('Scent', 'Unscented'))
    facts.append(('Where to buy', 'Amazon.ca' + (' and Amazon.com' if amazon_us(p) else '') if available(p) else 'Coming soon to Amazon.ca'))
    if available(p) and p.get('priceCAD'):
        facts.append(('Price', price(p) + (f' / US${p["priceUSD"]}' if p.get('priceUSD') and amazon_us(p) else '')))
    trs = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in facts)
    video = (f'<div class="videos one">{video_block(c["video"])}</div>') if c.get('video') else ''
    related = [i for i in BEST if i != pid and PROD[i]['category'] == p['category']] + [i for i in BEST if PROD[i]['category'] != p['category']]
    body = f'''<div class="wrap">{crumbs_html(crumbs)}</div>
<section class="wrap pdp" data-pid="{pid}" aria-label="Product">
  {gallery}
  <div class="buybox">
    {cat_chip(p['category'])}
    <h1>{e(p['name'])}</h1>
    <p class="bb-size">{e(p['size'])}</p>
    <p class="bb-price" data-f="price">{pr}</p>
    <p class="bb-tag">{e(c['tagline'])}</p>
    <ul class="bullets">{bullets}</ul>
    <div class="bb-action" data-f="action">{act}</div>
    {us}
    <p class="bb-note">Made in Canada by Oakmere. Ordered and delivered through Amazon.</p>
  </div>
</section>
<section class="band band-paper" aria-labelledby="about-h">
  <div class="wrap two-col">
    <div class="prose">
      <h2 id="about-h">About this product</h2>
      {c['about']}
      <h3>Use it on</h3>
      <ul class="chips">{''.join(f'<li>{e(u)}</li>' for u in c['uses'])}</ul>
    </div>
    <aside>{pin_slot(slug, path, pin_desc)}</aside>
  </div>
</section>
<section class="band" aria-labelledby="use-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="use-h">How to use</h2><p>Full guide: <a href="{c['guide']}">{e(guide_title(c['guide']).lower())}</a>.</p></div>
    {steps_html(c['steps'])}
    {video}
  </div>
</section>
<section class="band band-paper" aria-labelledby="ing-h">
  <div class="wrap two-col even">
    <div class="ingredients"><h2 id="ing-h">Ingredients</h2><ul>{ingredients}</ul></div>
    <table class="facts"><caption>Quick facts: Oakmere {e(p['name'])}</caption><tbody>{trs}</tbody></table>
  </div>
</section>
<section class="band" aria-labelledby="pf-h">
  <div class="wrap faq-split">
    <div><h2 id="pf-h">Questions</h2><p class="muted">More in the <a href="/faq/">full FAQ</a>.</p></div>
    {faq_list(faqs)}
  </div>
</section>
<section class="band band-paper" aria-labelledby="rel-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="rel-h">You may also like</h2></div>
    {grid(related[:4])}
  </div>
</section>'''
    ld = [product_ld(pid), faq_ld(path, faqs)] + ([video_ld(c['video'], path)] if c.get('video') else [])
    out(path, c['title'], c['desc'], page(path, c['title'], c['desc'], body, crumbs=crumbs, ld=ld, prod=pid), kind='product', priority='0.9')

def products_all():
    order = ['wood-polish-200g', 'butcher-block-200g', 'cutting-board-oil', 'wood-polish-2-pack', 'cutting-board-care-set', 'boot-wax-200g', 'furniture-polish-237ml', 'wood-care-kit', 'boot-care-kit']
    order += [i for i in PROD if i not in order]
    def tags(i):
        p = PROD[i]; t = [p['category']]
        if p.get('bestSeller'): t.append('best')
        t.append('now' if available(p) else 'soon')
        if i in ('wood-polish-2-pack', 'cutting-board-care-set'): t.append('kits-gifts')
        return ' '.join(t)
    cards = ''.join(pcard(i).replace('<article class="pcard"', f'<article class="pcard" data-tags="{tags(i)}"', 1) for i in order)
    filters = [('all', 'All'), ('best', 'Best sellers'), ('now', 'Available now'), ('wood-care', 'Wood care'), ('kitchen-care', 'Kitchen care'), ('leather-care', 'Leather care'), ('kits-gifts', 'Kits & gifts'), ('soon', 'Coming soon')]
    chips = ''.join(f'<button type="button" class="fchip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(v)}</button>' for k, v in filters)
    crumbs = [('Home', '/'), ('Shop all', '/products/')]
    body = f'''<header class="cat-banner tone-wood slim"><div class="wrap"><div class="cat-copy">{crumbs_html(crumbs)}<h1>Shop all</h1><p>The complete Oakmere range: beeswax wood polish, butcher block conditioner, cutting board oil, gift sets and leather care.</p></div></div></header>
<div class="band"><div class="wrap">
  <div class="shop-bar"><div class="fchips" role="group" aria-label="Filter products">{chips}</div><p class="shop-count" aria-live="polite"><span data-count>{len(order)}</span> products</p></div>
  <div class="pgrid shop-grid">{cards}</div>
</div></div>
<section class="band band-paper"><div class="wrap">{why_block()}</div></section>'''
    title = 'Shop All Oakmere Products | Beeswax Wood, Kitchen & Leather Care'
    desc = 'Shop the full Oakmere range: beeswax wood polish and 2-pack, butcher block conditioner, cutting board oil, gift sets and boot wax. Made in Canada, on Amazon.ca.'
    items = [{'@type': 'ListItem', 'position': n + 1, 'url': url(PROD[i]['page']), 'name': 'Oakmere ' + PROD[i]['name']} for n, i in enumerate([i for i in order if PROD[i]['page']])]
    out('/products/', title, desc, page('/products/', title, desc, body, crumbs=crumbs, ld=[{'@type': 'ItemList', '@id': url('/products/') + '#list', 'itemListElement': items}]), priority='0.8')

def article(path):
    g = GUIDES[path]; slug = path.strip('/').split('/')[-1]
    hub = [('How-To Guides', '/guides/')] if g['kind'] == 'guide' else []
    crumbs = [('Home', '/')] + hub + [(g['crumb'], path)]
    ctas = g.get('ctas') or [x for x in [g.get('product'), g.get('product2')] if x]
    tone = CATEGORIES[PROD[ctas[0]]['category']]['tone'] if ctas else 'wood'
    pin_desc = f'{g["pin"][0]}: {g["pin"][1]}. From Oakmere.'
    video = f'<div class="videos one">{video_block(g["video"], "h2")}</div>' if g.get('video') else ''
    answer = f'<div class="answer"><p class="answer-k">Short answer</p><p>{e(g["answer"])}</p></div>' if g.get('answer') else ''
    faqs = f'<h2>Questions people ask</h2>{faq_list(g["faqs"])}' if g.get('faqs') else ''
    body = f'''<header class="cat-banner slim tone-{tone}"><div class="wrap"><div class="cat-copy">{crumbs_html(crumbs)}<h1>{e(cap(g['h1']))}</h1><p>{e(g['lede'])}</p><p class="byline">By Oakmere · {nice_date(g['date'])}</p></div></div></header>
<div class="band"><div class="wrap two-col">
  <article class="prose">
    {answer}{video}
    {g['body']}
    {faqs}
    <h2>Products in this guide</h2>
    {''.join(product_cta(x) for x in ctas)}
    {related_links(g['related'])}
  </article>
  <aside>{pin_slot(slug, path, pin_desc)}</aside>
</div></div>'''
    og = '/assets/og/' + path.strip('/').replace('/', '-') + '.jpg'
    ld = [{'@type': 'Article', '@id': url(path) + '#article', 'headline': cap(g['h1']), 'description': g['desc'],
           'image': [url('/images/' + g['photo']), url(f'/assets/pins/{slug}-pin.jpg')], 'datePublished': g['date'], 'dateModified': TODAY,
           'author': {'@id': DOMAIN + '/#org'}, 'publisher': {'@id': DOMAIN + '/#org'}, 'mainEntityOfPage': {'@id': url(path) + '#webpage'}, 'inLanguage': 'en-CA'}]
    if g.get('video'): ld.append(video_ld(g['video'], path))
    if g.get('faqs'): ld.append(faq_ld(path, g['faqs']))
    out(path, g['title'], g['desc'], page(path, g['title'], g['desc'], body, crumbs=crumbs, ld=ld, og_type='article', og=og), kind=g['kind'], priority='0.8')

def guides_hub():
    allp = sorted(GUIDES, key=lambda p: (GUIDES[p]['date'], GUIDES[p]['kind'] == 'guide'), reverse=True)
    latest = [p for p in allp if p.startswith('/guides/')][:3]
    chips = ''.join(f'<a class="topic-chip" href="#{k}">{e(v[0])}</a>' for k, v in TOPICS.items())
    secs = ''
    for n, (k, (name, blurb)) in enumerate(TOPICS.items()):
        ps = [p for p in allp if GUIDES[p]['topic'] == k]
        secs += (f'<section class="band{" band-paper" if n % 2 == 0 else ""}" id="{k}"><div class="wrap"><div class="sec-head"><h2>{e(name)}</h2><p>{e(blurb)}</p></div>'
                 f'<div class="gcards">{"".join(guide_card(p) for p in ps)}</div></div></section>')
    crumbs = [('Home', '/'), ('How-To Guides', '/guides/')]
    body = f'''<header class="cat-banner tone-wood slim"><div class="wrap"><div class="cat-copy">{crumbs_html(crumbs)}<h1>How-to guides</h1><p>The Oakmere care journal: practical, step-by-step help for wood furniture, cutting boards, butcher block and leather boots.</p><nav class="topic-chips" aria-label="Guide topics">{chips}</nav></div></div></header>
<section class="band"><div class="wrap"><div class="sec-head"><h2>Latest guides</h2></div><div class="gcards">{''.join(guide_card(p) for p in latest)}</div></div></section>
{secs}
{gallery_strip()}'''
    title = 'How-To Guides & Care Journal: Wood, Cutting Board & Leather Boot Care | Oakmere'
    desc = 'Oakmere care guides: how to polish wood furniture with beeswax, oil and condition cutting boards, and clean, wax and waterproof leather boots.'
    items = [{'@type': 'ListItem', 'position': n + 1, 'url': url(p), 'name': guide_title(p)} for n, p in enumerate(allp)]
    out('/guides/', title, desc, page('/guides/', title, desc, body, crumbs=crumbs, ld=[{'@type': 'CollectionPage', '@id': url('/guides/') + '#collection', 'name': 'How-to guides', 'mainEntity': {'@type': 'ItemList', 'itemListElement': items}}]), priority='0.8')

def videos_page():
    crumbs = [('Home', '/'), ('Videos', '/videos/')]
    blocks = ''
    for k in ['polish', 'block', 'oil', 'boot']:
        p = PROD[VIDEO_PRODUCT[k]]
        blocks += (f'<div class="vrow">{video_block(k, "h2")}<div class="vrow-cta">{product_cta(VIDEO_PRODUCT[k])}</div></div>')
    body = f'''<header class="cat-banner tone-wood slim"><div class="wrap"><div class="cat-copy">{crumbs_html(crumbs)}<h1>Oakmere in action</h1><p>See what Canadian beeswax does for dry furniture, cutting boards, butcher block and leather boots, in under 15 seconds each.</p></div></div></header>
<section class="band"><div class="wrap vlist">{blocks}</div></section>
{gallery_strip()}'''
    title = 'Oakmere Videos | Beeswax Wood Polish & Cutting Board Care in Action'
    desc = 'Watch Oakmere Beeswax Wood Polish restore dull furniture, Butcher Block Conditioner and Cutting Board Oil revive dry boards, and Boot Wax bring leather boots back to life.'
    out('/videos/', title, desc, page('/videos/', title, desc, body, crumbs=crumbs, ld=[video_ld(k, '/videos/') for k in ['polish', 'block', 'oil', 'boot']]), priority='0.6')

def faq_page():
    qas = [FAQ[k] for k in FAQ_PAGE]
    crumbs = [('Home', '/'), ('FAQ', '/faq/')]
    body = f'''<header class="cat-banner tone-wood slim"><div class="wrap"><div class="cat-copy">{crumbs_html(crumbs)}<h1>Frequently asked questions</h1><p>Where to buy, what is inside, and how to get the best from Oakmere wood, kitchen and leather care.</p></div></div></header>
<section class="band"><div class="narrow">{faq_list(qas, True)}<p class="muted mt">Still have a question? <a href="/contact/">Contact us</a>.</p></div></section>'''
    title = 'Oakmere FAQ | Ingredients, Where to Buy & How to Use'
    desc = 'Answers about Oakmere beeswax wood polish, butcher block conditioner, cutting board oil and boot wax: ingredients, where to buy, scent and how often to use.'
    out('/faq/', title, desc, page('/faq/', title, desc, body, crumbs=crumbs, ld=[faq_ld('/faq/', qas)]), priority='0.6')

def about():
    rows = [('Brand', 'Oakmere'), ('Company', 'Denejo Inc.'), ('Based in', 'Kingston, Ontario, Canada'), ('Made in', 'Canada, in small batches'),
            ('Wood care', 'Beeswax Wood Polish & Conditioner, 200 g; 2-Pack'), ('Kitchen care', 'Butcher Block Conditioner, 200 g; Cutting Board Oil, 237 mL'),
            ('Leather care', 'Boot Wax & Leather Conditioner, 200 g, coming soon'), ('Key ingredients', 'Canadian beeswax, carnauba wax, food-grade mineral oil (USP)'),
            ('Where to buy', 'Amazon.ca and Amazon.com'), ('Contact', SET['contactEmail'])]
    trs = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in rows)
    crumbs = [('Home', '/'), ('About', '/about/')]
    body = f'''<header class="cat-banner tone-wood slim"><div class="wrap"><div class="cat-copy">{crumbs_html(crumbs)}<h1>About Oakmere</h1><p>A Canadian maker of natural beeswax care for wood, kitchen and leather.</p></div></div></header>
<section class="band"><div class="wrap story">
  <div class="story-photo">{img('about-oakmere-workshop.jpg', 'Craftsman in a woodworking shop holding a tin of Oakmere Beeswax Wood Polish & Conditioner', w=1200, h=960)}</div>
  <div class="prose">
    <h2>{TAGLINE}</h2>
    <p class="big">Good furniture, a well-used cutting board, a pair of leather boots: the things we keep longest are the ones we look after. Oakmere exists to make that care simple, with a focused range of products that each do one job exceptionally well.</p>
    <p class="big">We make everything in small batches in Canada, starting with Canadian beeswax. Our wood and kitchen care uses carnauba wax and food-grade mineral oil, with no silicone and no added fragrance. Leather care is next, beginning with our beeswax boot wax.</p>
    <p class="big">Oakmere is a brand of Denejo Inc., a Canadian company based in Kingston, Ontario.</p>
  </div>
</div></section>
<section class="band band-paper"><div class="wrap two-col">
  <table class="facts"><caption>Quick facts: Oakmere</caption><tbody>{trs}</tbody></table>
  <aside>{related_links(['/made-in-canada-wood-care/', '/products/', '/guides/', '/faq/'])}</aside>
</div></section>
<section class="band"><div class="wrap">{why_block()}</div></section>'''
    title = 'About Oakmere | Canadian Beeswax Wood, Kitchen & Leather Care'
    desc = 'Oakmere is a Canadian maker of natural beeswax care for wood, kitchen and leather, made in small batches in Canada. A brand of Denejo Inc.'
    out('/about/', title, desc, page('/about/', title, desc, body, crumbs=crumbs, ld=[{'@type': 'AboutPage', '@id': url('/about/') + '#about', 'url': url('/about/'), 'about': {'@id': DOMAIN + '/#org'}}]), priority='0.6')

def contact():
    crumbs = [('Home', '/'), ('Contact', '/contact/')]
    body = f'''<header class="cat-banner tone-wood slim"><div class="wrap"><div class="cat-copy">{crumbs_html(crumbs)}<h1>Contact Oakmere</h1><p>Questions about our products, wood or leather care, or stocking Oakmere? We would like to hear from you.</p></div></div></header>
<section class="band"><div class="wrap two-col">
  <div>
    <div class="contact-card"><h2>Email us</h2><a class="big-mail" href="mailto:{SET['contactEmail']}">{SET['contactEmail']}</a><p class="muted">We read every message and reply as soon as we can.</p></div>
    <div class="prose mt">
      <h2>Questions about an order?</h2>
      <p>Oakmere orders are placed and delivered through Amazon. For delivery, returns or refunds, go to <strong>Your Orders</strong> in your Amazon account, where you can also contact us as the seller.</p>
      <ul><li><a href="https://www.amazon.ca/gp/css/order-history" target="_blank" rel="noopener">Your Orders on Amazon.ca</a></li><li><a href="https://www.amazon.com/gp/css/order-history" target="_blank" rel="noopener">Your Orders on Amazon.com</a></li></ul>
      <h2>Before you write</h2>
      <p>Many questions are answered in the <a href="/faq/">FAQ</a> and the <a href="/guides/">how-to guides</a>.</p>
    </div>
  </div>
  <aside>{related_links(['/faq/', '/guides/how-to-polish-wood-furniture/', '/guides/how-to-oil-and-condition-a-cutting-board/', '/about/'])}</aside>
</div></section>'''
    title = 'Contact Oakmere | Wood, Kitchen & Leather Care'
    desc = 'Contact Oakmere about beeswax wood polish, butcher block conditioner, cutting board oil or boot wax. Email hello@oakmerewoodcare.com. Orders are handled through Amazon.'
    out('/contact/', title, desc, page('/contact/', title, desc, body, crumbs=crumbs, ld=[{'@type': 'ContactPage', '@id': url('/contact/') + '#contact', 'url': url('/contact/'), 'about': {'@id': DOMAIN + '/#org'}}]), priority='0.5')

def privacy():
    em = SET['contactEmail']
    crumbs = [('Home', '/'), ('Privacy Policy', '/privacy/')]
    body = f'''<header class="cat-banner tone-wood slim"><div class="wrap"><div class="cat-copy">{crumbs_html(crumbs)}<h1>Privacy Policy</h1><p>Effective December 3, 2026.</p></div></div></header>
<section class="band"><div class="narrow prose">
<p>This policy explains what information oakmerewoodcare.com collects, why, and the choices you have. The site is operated by Denejo Inc. (“Oakmere”, “we”), Kingston, Ontario, Canada. We follow Canada’s Personal Information Protection and Electronic Documents Act (PIPEDA) and Canada’s Anti-Spam Legislation (CASL).</p>
<h2>What we collect</h2>
<p><strong>Email sign-ups.</strong> If you join our email list or ask to be notified when a product launches, we collect your email address, the date you signed up and, for launch alerts, the product you asked about. We use it only to send you the 10% offer, care tips, launch alerts and news about Oakmere products. Sign-ups are handled by our email service provider (MailerLite) or, if you choose, by an email you send us directly.</p>
<p><strong>Messages you send us.</strong> If you email us, we keep your message and email address so we can reply.</p>
<p>We do not sell personal information, and we do not run advertising trackers on this site.</p>
<h2>Your consent and how to withdraw it</h2>
<p>We only email you if you sign up. Every email we send includes an unsubscribe link, and you can also ask us to remove you at any time by writing to <a href="mailto:{em}">{em}</a>. We act on unsubscribe requests within 10 business days.</p>
<h2>Purchases on Amazon</h2>
<p>Our products are sold on Amazon.ca and Amazon.com. When you click a buy button you leave this site, and Amazon’s privacy notice applies to anything you do there. We do not receive your payment details.</p>
<h2>Pinterest</h2>
<p>Some pages show our latest pins and have Pinterest “Save” buttons. When these load or are used, Pinterest may receive information such as your IP address and browser details, under Pinterest’s privacy policy.</p>
<h2>Hosting and basic data</h2>
<p>This site is hosted by Cloudflare, which processes standard technical data, such as IP addresses, to deliver and protect the site. Your browser stores a small setting so the sign-up pop-up does not appear again once you close it; this stays on your device.</p>
<h2>Keeping and protecting your information</h2>
<p>We keep your email address until you unsubscribe or ask us to delete it. Our service providers may store data outside Canada, including in the United States and the European Union, where it may be subject to local laws.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct or delete the personal information we hold about you by writing to <a href="mailto:{em}">{em}</a>. If you are not satisfied with our response, you can contact the Office of the Privacy Commissioner of Canada.</p>
<h2>Changes</h2>
<p>If we change this policy, we will update the date at the top of this page.</p>
</div></section>'''
    title = 'Privacy Policy | Oakmere'
    desc = 'How Oakmere handles email sign-ups and launch alerts, how to unsubscribe, and how Amazon and Pinterest are involved when you use this site.'
    out('/privacy/', title, desc, page('/privacy/', title, desc, body, crumbs=crumbs, og='/assets/og/home.jpg', robots='index, follow'), priority='0.3')

def notfound():
    body = f'''<section class="band e404"><div class="narrow center">{TREE_MASK}<h1>This page has moved on.</h1>
<p class="lede">The link may be old, or the address may have a typo. These will get you back on track.</p>
<div class="ctas center-row"><a class="btn btn-dark" href="/">Home</a><a class="btn btn-line" href="/products/">Shop all</a><a class="btn btn-line" href="/guides/">How-to guides</a></div></div></section>'''
    title = 'Page not found | Oakmere'
    out('/404.html', title, 'The page you were looking for could not be found.', page('/404.html', title, 'The page you were looking for could not be found.', body, robots='noindex, follow', og='/assets/og/home.jpg'))

# ------------------------------------------------------------------ sitemap + llms.txt
def sitemap():
    order = sorted(PAGES.items(), key=lambda kv: (-float(kv[1]['priority']), kv[0]))
    xs = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for path, d in order:
        imgs = ''
        if d['kind'] == 'product':
            pid = next(i for i in PROD if PROD[i]['page'] == path)
            imgs = ''.join(f'<image:image><image:loc>{DOMAIN}/images/{n}</image:loc></image:image>' for n in PROD[pid]['images'][:4])
        elif d['kind'] in ('guide', 'learn'):
            imgs = f'<image:image><image:loc>{DOMAIN}/images/{GUIDES[path]["photo"]}</image:loc></image:image>'
        xs.append(f'<url><loc>{DOMAIN}{path}</loc><lastmod>{TODAY}</lastmod><priority>{d["priority"]}</priority>{imgs}</url>')
    xs.append('</urlset>')
    open(ROOT + '/sitemap.xml', 'w').write('\n'.join(xs) + '\n')
    return order

def llms(order):
    def pblock(pid):
        p = PROD[pid]; c = COPY[pid]
        lines = [f'### Oakmere {p["name"]}', f'- Page: {DOMAIN}{p["page"]}', f'- Category: {CATEGORIES[p["category"]]["name"]}', f'- Size: {p["size"]}',
                 f'- Ingredients: {", ".join(c["ingredients"])}', f'- Use on: {", ".join(c["uses"])}', f'- Key points: {"; ".join(c["bullets"])}']
        if available(p):
            lines.append(f'- Price: {price(p)}' + (f' / US${p["priceUSD"]}' if p.get('priceUSD') and amazon_us(p) else ''))
            lines.append(f'- Buy on Amazon.ca: {amazon_ca(p)}')
            if amazon_us(p): lines.append(f'- Buy on Amazon.com: {amazon_us(p)}')
        else:
            lines.append('- Status: coming soon to Amazon.ca')
        lines.append(f'- Summary: {c["desc"]}')
        return '\n'.join(lines)
    strip = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s))).strip()
    pl = '\n'.join(f'- [{d["title"]}]({DOMAIN}{p}): {d["desc"]}' for p, d in order)
    fq = '\n\n'.join(f'Q: {q}\nA: {strip(a)}' for q, a in [FAQ[k] for k in FAQ_PAGE])
    kits = '\n'.join(f'- {PROD[i]["name"]}: coming soon' for i in PROD if PROD[i]['category'] == 'kits-gifts')
    txt = f'''# Oakmere

> Oakmere is a Canadian maker of natural beeswax care for wood, kitchen and leather. Products include beeswax wood polish and conditioner, butcher block conditioner, cutting board oil and (coming soon) boot wax and leather conditioner. Everything is small-batch made in Canada with Canadian beeswax, and sold on Amazon.ca and Amazon.com.

## Brand facts
- Brand: Oakmere (Oakmere™), a brand of Denejo Inc.
- Tagline: {TAGLINE}
- Based in: Kingston, Ontario, Canada
- Made in: Canada, in small batches
- Key ingredients: Canadian beeswax, carnauba wax, food-grade mineral oil (USP)
- Wood and kitchen products: unscented, silicone-free and solvent-free
- Where to buy: Amazon.ca (all products) and Amazon.com (Wood Polish & Conditioner, Butcher Block Conditioner)
- Website: {DOMAIN}/
- Contact: {SET['contactEmail']}
- Pinterest: {SET['pinterestUrl']}

## Categories
''' + '\n'.join(f'- {CATEGORIES[k]["name"]}: {DOMAIN}{CATEGORIES[k]["path"]} ({CATEGORIES[k]["intro"]})' for k in CAT_ORDER) + f'''

## Products

{pblock('wood-polish-200g')}

{pblock('wood-polish-2-pack')}

{pblock('butcher-block-200g')}

{pblock('cutting-board-oil')}

{pblock('boot-wax-200g')}

### Kits & Gifts
{kits}

## Pages
{pl}

## FAQ

{fq}
'''
    open(ROOT + '/llms.txt', 'w').write(txt)

if __name__ == '__main__':
    home()
    for k in CAT_ORDER: category(k)
    for pid in COPY: product(pid)
    products_all()
    for p in GUIDES: article(p)
    guides_hub(); videos_page(); faq_page(); about(); contact(); privacy(); notfound()
    order = sitemap(); llms(order)
    json.dump(PAGES, open(os.path.join(HERE, 'pages.json'), 'w'), indent=1)
    print(len(PAGES), 'pages built')
