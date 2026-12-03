# Renders Pinterest pins (1000x1500, /assets/pins/) and share images (1200x630, /assets/og/)
# with the site fonts. Run after build.py:  python3 tools/render.py   (needs Python Playwright)
import base64, html, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from playwright.sync_api import sync_playwright
from PIL import Image
import build
from build import ROOT, PROD, COPY, GUIDES, CATEGORIES, CAT_ORDER, TAGLINE

F = 'file://' + ROOT + '/assets/fonts/'
IMG = 'file://' + ROOT + '/images/'
TREE = 'data:image/svg+xml;base64,' + base64.b64encode(open(ROOT + '/assets/icons/oakmere-tree.svg', 'rb').read()).decode()
TONE = {'wood': ('#4a2b18', '#f5ead4', '#e2b04a'), 'kitchen': ('#1e3f2a', '#f5ead4', '#e2b04a'),
        'leather': ('#5c1a1b', '#f5ead4', '#e2b04a'), 'gold': ('#d9a640', '#2c1a0e', '#2c1a0e'), 'dark': ('#2c1a0e', '#f5ead4', '#e2b04a')}
E = html.escape
CSS = f'''@font-face{{font-family:Fraunces;src:url({F}fraunces-var.woff2);font-weight:100 900}}
@font-face{{font-family:Hanken;src:url({F}hanken-grotesk-var.woff2);font-weight:100 900}}
@font-face{{font-family:Cinzel;src:url({F}cinzel-600.woff2);font-weight:600}}
*{{box-sizing:border-box;margin:0}}body{{width:var(--w);height:var(--h);overflow:hidden;font-family:Hanken;background:var(--bg);color:var(--fg)}}
.tree{{display:inline-block;aspect-ratio:200/131.4;background:var(--acc);-webkit-mask:url({TREE}) center/contain no-repeat}}
.lock{{display:flex;align-items:center;gap:14px}}.lock b{{font-family:Cinzel;font-weight:600;letter-spacing:.1em;text-transform:uppercase;line-height:1}}
.photo{{background-size:cover;background-position:center}}
h1{{font-family:Fraunces;font-weight:700;letter-spacing:-.015em;line-height:1.02}}'''

def vars_(tone, w, h):
    bg, fg, acc = TONE[tone]
    return f':root{{--w:{w}px;--h:{h}px;--bg:{bg};--fg:{fg};--acc:{acc}}}'

def pin_html(title, sub, photo, tone):
    fs = 84 if len(title) < 32 else 70
    return f'''<html><head><style>{CSS}{vars_(tone, 1000, 1500)}
.panel{{position:absolute;left:0;right:0;bottom:0;height:600px;padding:60px 70px 54px;display:flex;flex-direction:column}}
.panel::before{{content:"";position:absolute;left:70px;right:70px;top:0;height:6px;background:var(--acc)}}
h1{{font-size:{fs}px;margin:24px 0 20px}}p{{font-size:36px;line-height:1.25;opacity:.88}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;font-size:27px;font-weight:700;color:var(--acc)}}</style></head><body>
<div class="photo" style="width:1000px;height:900px;background-image:url({IMG}{photo})"></div>
<div class="panel"><div class="lock"><span class="tree" style="width:62px"></span><b style="font-size:34px">Oakmere</b></div>
<h1>{E(title)}</h1><p>{E(sub)}</p><div class="foot">oakmerewoodcare.com<span>{E(TAGLINE)}</span></div></div></body></html>'''

def og_html(title, sub, photo, tone):
    fs = 62 if len(title) < 34 else (52 if len(title) < 52 else 44)
    return f'''<html><head><style>{CSS}{vars_(tone, 1200, 630)}
body{{display:flex}}.l{{width:620px;padding:54px 52px 48px 58px;display:flex;flex-direction:column}}
h1{{font-size:{fs}px;margin:auto 0 16px}}p{{font-size:24px;opacity:.88}}.u{{margin-top:22px;font-weight:700;font-size:21px;color:var(--acc)}}
.r{{position:relative;width:580px;height:630px}}.r::before{{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:var(--acc);z-index:2}}</style></head><body>
<div class="l"><div class="lock"><span class="tree" style="width:56px"></span><b style="font-size:30px">Oakmere</b></div>
<h1>{E(title)}</h1><p>{E(sub)}</p><div class="u">oakmerewoodcare.com</div></div>
<div class="r photo" style="background-image:url({IMG}{photo})"></div></body></html>'''

def tone_of(pid): return CATEGORIES[PROD[pid]['category']]['tone']
JOBS = []
for pid, c in COPY.items():
    p = PROD[pid]; slug = p['page'].strip('/').split('/')[-1]
    JOBS.append(('pins', slug + '-pin', pin_html('Oakmere ' + p['name'], c['tagline'], p['images'][0], tone_of(pid)), 1000, 1500))
    JOBS.append(('og', 'products-' + slug, og_html('Oakmere ' + p['name'], p['size'] + '. ' + c['tagline'], p['images'][0], tone_of(pid)), 1200, 630))
for path, g in GUIDES.items():
    slug = path.strip('/').split('/')[-1]
    ctas = g.get('ctas') or [x for x in [g.get('product'), g.get('product2')] if x]
    tone = tone_of(ctas[0]) if ctas else 'wood'
    JOBS.append(('pins', slug + '-pin', pin_html(g['pin'][0], g['pin'][1], g['photo'], tone), 1000, 1500))
    t = build.cap(g['h1'])
    JOBS.append(('og', path.strip('/').replace('/', '-'), og_html(t if len(t) < 64 else g['pin'][0], g['pin'][1] + '.', g['photo'], tone), 1200, 630))
for k in CAT_ORDER:
    c = CATEGORIES[k]
    JOBS.append(('og', k, og_html(c['h1'], c['title'].split(' | ')[0] + '.', c['image'], c['tone']), 1200, 630))
for slug, t, sub, ph in [('home', TAGLINE, 'Natural beeswax care for wood, kitchen and leather.', 'hero-home.jpg'),
                         ('products', 'All Oakmere products', 'Wood polish, kitchen care and leather care.', 'wood-polish-200g-2.jpg'),
                         ('guides', 'How-to guides', 'Wood furniture, cutting boards and leather boots.', 'guide-wood-polish.jpg'),
                         ('faq', 'Oakmere questions, answered', 'Ingredients, where to buy and how to use.', 'butcher-block-conditioner-200g-1.jpg'),
                         ('about', 'About Oakmere', 'Small-batch beeswax care from Canada.', 'about-oakmere-workshop.jpg'),
                         ('contact', 'Contact Oakmere', TAGLINE, 'boot-wax-200g-2.jpg')]:
    JOBS.append(('og', slug, og_html(t, sub, ph, 'dark'), 1200, 630))

if __name__ == '__main__':
    only = sys.argv[1:]
    os.makedirs(ROOT + '/assets/pins', exist_ok=True); os.makedirs(ROOT + '/assets/og', exist_ok=True)
    tmp = os.path.join(HERE, '_render.html')
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        for folder, name, h, w, hh in JOBS:
            if only and name not in only: continue
            pg.set_viewport_size({'width': w, 'height': hh})
            open(tmp, 'w').write(h); pg.goto('file://' + tmp); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(120)
            png = tmp.replace('.html', '.png'); pg.screenshot(path=png)
            Image.open(png).convert('RGB').save(f'{ROOT}/assets/{folder}/{name}.jpg', quality=84, optimize=True, progressive=True)
        b.close()
    for f in (tmp, tmp.replace('.html', '.png')):
        if os.path.exists(f): os.remove(f)
    print(len(JOBS), 'images rendered')
