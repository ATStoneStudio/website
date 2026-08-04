#!/usr/bin/env python3
"""ATStoneStudio static site generator.
Edit MATERIALS / CONFIG, run `python3 build.py`, deploy the /deploy folder.
"""
import json, os, html

# Writes output next to this file, wherever it lives.
ROOT = os.path.dirname(os.path.abspath(__file__))

CONFIG = {
  'domain'  : 'https://www.atstonestudio.com',
  'wa'      : '923122121257',          # WhatsApp Business: digits only, country code first
  'tel'     : '+92 312 2121257',       # display + dial number
  'mail'    : 'asad@atstonestudio.com',
  'city'    : 'Karachi',
}

CATEGORIES = [
 dict(id='white',  name='White & Light Marble',  blurb='Bright grounds, fine veining — the stones that make rooms feel larger.'),
 dict(id='dark',   name='Black & Charcoal',      blurb='Statement darks. Islands, feature walls, the surface everything defers to.'),
 dict(id='warm',   name='Warm & Brown Marble',   blurb='Chocolate, tan and timber-grain — the warm side of the library.'),
 dict(id='trav',   name='Travertine',            blurb='Soft, pitted, honest stone. Interiors and courtyards alike.'),
 dict(id='gran',   name='Granite',               blurb='Local Pakistani and imported granite — sourced on request through our vendor network.'),
 dict(id='terr',   name='Terrazzo',              blurb='Exposed terrazzo tiles by AFinishes — speckled, durable, endlessly combinable.'),
]

MATERIALS = [
 dict(slug='new-york-lilac', cat='white',   name='New York Lilac',   img='new-york-lilac-marble-slab',          stone='Marble', spec='Violet vein on white',      lot='ATS-MRB-NYL-01', fin='Polished · Honed', thk='18 / 20 mm', use='Feature walls, vanities',
      desc="A white Turkish marble webbed with violet-black veining that no two slabs repeat. The most photographed stone in our collection and the one designers ask about first."),
 dict(slug='silver-portoro', cat='dark',   name='Silver Portoro',   img='silver-portoro-black-marble-slab',    stone='Marble', spec='Silver burst on black',     lot='ATS-MRB-SPR-02', fin='Polished · Honed', thk='18 / 20 mm', use='Islands, reception desks',
      desc="Deep black ground broken by horizontal bursts of silver-white. Made for the one surface in a room that everything else defers to."),
 dict(slug='emperador-dark', cat='warm',   name='Emperador Dark',   img='emperador-dark-brown-marble-slab',    stone='Marble', spec='Brecciated brown',          lot='ATS-MRB-EMD-01', fin='Polished · Honed · Leathered', thk='18 / 20 / 30 mm', use='Floors, cladding',
      desc="Rich chocolate brown shot with fine tan veining. Forgiving in traffic, warm under light, and one of the few marbles that suits a leathered finish beautifully."),
 dict(slug='athens-wood', cat='warm',      name='Athens Wood',      img='athens-wood-vein-cut-marble-slab',    stone='Marble', spec='Vein-cut brown',            lot='ATS-MRB-ATW-01', fin='Polished · Honed', thk='18 / 20 mm', use='Wall runs, staircases',
      desc="Sawn with the bedding so the grain runs straight, like timber cut from stone. Calm and directional — it makes long walls feel taller and corridors feel intentional."),
 dict(slug='silver-wave-cross', cat='dark',name='Silver Wave',      img='silver-wave-cross-cut-charcoal-marble',stone='Marble', spec='Cross-cut charcoal',       lot='ATS-MRB-SWC-02', fin='Polished · Honed', thk='18 / 20 mm', use='Feature walls',
      desc="The same quarry as our vein-cut Silver Wave, sawn against the bedding instead — open, cloudy, unrepeatable movement. Compare the two and you understand why cut matters."),
 dict(slug='silver-wave-vein', cat='dark', name='Silver Wave',      img='silver-wave-vein-cut-charcoal-marble',stone='Marble', spec='Vein-cut charcoal',         lot='ATS-MRB-SWV-01', fin='Polished · Honed', thk='18 / 20 mm', use='Cladding, long runs',
      desc="Charcoal grey in tight linear bands. The disciplined sibling of our cross-cut Silver Wave — specify this cut for continuity across large runs."),
 dict(slug='grey-wooden', cat='dark',      name='Grey Wooden',      img='grey-wooden-vein-cut-marble-slab',    stone='Marble', spec='Vein-cut grey',             lot='ATS-MRB-GRW-01', fin='Polished · Honed', thk='18 / 20 mm', use='Floors, bathrooms',
      desc="Soft grey with a fine timber grain. The quiet workhorse of modern bathrooms — neutral enough to disappear, textured enough never to look flat."),
 dict(slug='diana-royal', cat='trav',      name='Diana Royal',      img='diana-royal-travertine-slab',         stone='Travertine', spec='Warm beige',            lot='ATS-TRV-DNR-01', fin='Honed · Filled', thk='20 / 30 mm', use='Floors, exteriors',
      desc="Warm beige travertine with the soft, pitted character the stone is loved for. Honed and filled for interiors; equally at home outdoors."),
 dict(slug='emperador-light', cat='warm',  name='Emperador Light',  img='emperador-light-marble-slab',         stone='Marble', spec='Golden tan',                lot='ATS-MRB-EML-01', fin='Polished · Honed', thk='18 / 20 mm', use='Floors, vanities',
      desc="Golden tan with soft cream veining. Reads as warmth rather than colour — pairs with brass, timber and linen without competing."),
 dict(slug='ziarat-white', cat='white',     name='Ziarat White',     img='ziarat-white-pakistani-marble-slab',  stone='Marble', spec='Pakistani white',           lot='ATS-MRB-ZRW-01', fin='Polished · Honed', thk='18 / 20 / 30 mm', use='Floors, stairs, cladding',
      desc="Pakistan's own white marble, quarried in Balochistan — a bright white ground crossed with fine rust-gold and grey veining. Local provenance, shorter lead times, and a price that lets you use it generously."),
 dict(slug='bookmatched-white', cat='white',name='Bookmatched White',img='bookmatched-white-marble-statement',  stone='Marble', spec='Mirrored pair',             lot='ATS-MRB-BMW-01', fin='Polished', thk='18 / 20 mm', use='Statement walls',
      desc="Adjacent slabs from the same block, opened like a book so the veining mirrors across the joint. The single most impressive thing natural stone can do — and it must be reserved as a pair."),
 dict(slug='cream-gold-vein', cat='white',  name='Cream Gold Vein',  img='cream-gold-vein-marble-slab',         stone='Marble', spec='Gold on cream',             lot='ATS-MRB-CGV-01', fin='Polished · Honed', thk='18 / 20 mm', use='Vanities, tabletops',
      desc="Cream ground with branching black and ochre-gold veining. Ornate without tipping into heavy — a vanity stone above all."),
]


# ---- Terrazzo range (AFinishes exposed terrazzo tiles) ----
_TERR_FAMS = {
 'ATW':('White','white ground with mixed aggregate','Bright rooms, courtyards, stairs'),
 'ATG':('Grey','grey ground with tonal aggregate','Floors, terraces, commercial space'),
 'ATY':('Cream','warm cream ground','Verandas, warm-palette interiors'),
 'ATR':('Rose','soft rose ground','Feature floors, courtyards'),
 'ATMG':('Multi-grey','mixed grey aggregate blend','High-traffic floors'),
 'ATB':('Stone','deep-toned ground','Entrances, outdoor walkways'),
}
_TERR_CODES = ['ATW-1002','ATW-1003','ATW-1006','ATW-1007','ATW-1009','ATW-1010',
 'ATG-2001','ATG-2004','ATG-2007','ATG-2009','ATY-3001','ATY-3002',
 'ATR-4001','ATR-4002','ATMG-5001','ATMG-5004','ATB-6001']
# Paused pending clean vendor photography (catalogue source too watermarked
# to clean fully). To re-enable a code: remove it from this list and rebuild.
_TERR_DISABLED = ['ATW-1006','ATG-2001','ATG-2009','ATB-6001']
_TERR_CODES = [c for c in _TERR_CODES if c not in _TERR_DISABLED]
for _c in _TERR_CODES:
    _fam = _c.split('-')[0]
    _fname, _fdesc, _fuse = _TERR_FAMS[_fam]
    MATERIALS.append(dict(
        slug='terrazzo-'+_c.lower(), cat='terr',
        name=_c, img='afinishes-terrazzo-'+_c.lower(),
        stone='Terrazzo', spec=f'Exposed · {_fname} family',
        lot='AFN-'+_c, fin='Exposed · Ground & sealed', thk='Confirm on enquiry',
        use=_fuse,
        desc=f"Exposed terrazzo tile from the AFinishes range — {_fdesc}. "
             f"Marble and stone aggregate set in a cement matrix, ground back and sealed. "
             f"Durable, repairable, and at home indoors or out. Catalogue swatch shown — "
             f"colour and aggregate confirmed by physical sample."))


# ---- Granite range (Israr & Sons vendor catalogue; sourced on request) ----
_GRAN = [
 ('Jet Black','black','Pakistani','Floors, counters, monuments'),
 ('Tropical Grey','grey','Pakistani','Floors, exteriors, stairs'),
 ('Imperial White','white','Pakistani','Floors, counters, cladding'),
 ('Thar Red','red','Pakistani','Feature floors, exteriors'),
 ('China Pink','pink','Pakistani','Floors, stairs, landscaping'),
 ('Black Galaxy','black','Imported','Kitchen counters, vanities'),
 ('Tan Brown','brown','Imported','Kitchen counters, floors'),
 ('Tiger Skin','gold','Imported','Counters, floors'),
 ('Rosy Pink','pink','Imported','Floors, cladding'),
 ('Blue Pearl','blue','Imported','Counters, feature walls'),
 ('Silver Pearl','grey','Imported','Counters, vanities'),
 ('Baltic Brown','brown','Imported','Counters, floors'),
 ('Baltic Red','red','Imported','Counters, feature walls'),
 ('Marinace Black','black','Imported','Statement counters, walls'),
 ('Forest Black','black','Pakistani','Floors, counters'),
 ('Ubatuba','green','Imported','Kitchen counters'),
 ('Emerald Pearl','green','Imported','Counters, feature walls'),
]
# Paused pending visual check of cleaned vendor swatches — remove a name to go live.
_GRAN_DISABLED = ['Forest Black','Ubatuba','Emerald Pearl']
for _n,_fam,_org,_use in _GRAN:
    if _n in _GRAN_DISABLED: continue
    _slug=_n.lower().replace(' ','-')
    MATERIALS.append(dict(
        slug='granite-'+_slug, cat='gran',
        name=_n, img='israr-granite-'+_slug,
        stone='Granite', spec=f'{_org} · {_fam.capitalize()} family',
        lot='ISR-GRN-'+''.join(w[0] for w in _n.split()).upper()+'-01',
        fin='Polished · Flamed on request', thk='Confirm on enquiry', use=_use,
        desc=f"{_org} granite, sourced on request through our vendor network — we hold "
             f"relationships, not warehouses, so you get current stock at current prices. "
             f"Igneous stone: acid-proof, scratch-hard, the working surface marble cannot be. "
             f"Vendor catalogue swatch shown — colour and grain confirmed by physical sample."))


WA = lambda t: f"https://wa.me/{CONFIG['wa']}?text=" + t.replace(' ','%20').replace('—','%E2%80%94').replace("'", '%27').replace('(','%28').replace(')','%29').replace(',','%2C').replace('?','%3F')
GREET = WA("Hi ATStoneStudio — I'd like to talk about a project.")
TEL   = 'tel:' + CONFIG['tel'].replace(' ','')

ICONS = """<svg style="display:none"><symbol id="i-wa" viewBox="0 0 24 24"><path d="M17.47 14.38c-.3-.15-1.75-.86-2.02-.96-.27-.1-.47-.15-.67.15-.2.3-.77.96-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.25-.46-2.38-1.47-.88-.78-1.47-1.75-1.65-2.05-.17-.3-.02-.46.13-.6.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.01-1.04 2.47s1.06 2.87 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.75-.72 2-1.41.25-.69.25-1.28.17-1.41-.07-.13-.27-.2-.57-.35M12.05 21.8h-.02a9.8 9.8 0 01-4.99-1.37l-.36-.21-3.71.97.99-3.62-.23-.37a9.78 9.78 0 01-1.5-5.22c0-5.4 4.4-9.8 9.82-9.8a9.75 9.75 0 016.94 2.88 9.72 9.72 0 012.87 6.93c0 5.4-4.4 9.8-9.81 9.8M20.52 3.45A11.66 11.66 0 0012.05 0C5.6 0 .35 5.25.34 11.7c0 2.06.54 4.08 1.56 5.86L.24 24l6.59-1.73a11.7 11.7 0 005.21 1.33h.01c6.45 0 11.7-5.25 11.7-11.7a11.63 11.63 0 00-3.43-8.28"/></symbol><symbol id="i-tel" viewBox="0 0 24 24"><path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.02-.24c1.12.37 2.33.57 3.57.57a1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.24.2 2.45.57 3.57a1 1 0 01-.25 1.02l-2.2 2.2z"/></symbol><symbol id="i-mail" viewBox="0 0 24 24"><path d="M20 4H4a2 2 0 00-2 2v12a2 2 0 002 2h16a2 2 0 002-2V6a2 2 0 00-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/></symbol><symbol id="i-ar" viewBox="0 0 24 24"><path d="M8.6 5.4L15.2 12l-6.6 6.6" fill="none" stroke="currentColor" stroke-width="1.6"/></symbol></svg>"""

def pic(img, alt, cls='', large=False, lazy=True):
    n = img + ('-large' if large else '')
    cls_attr  = ' class="%s"' % cls if cls else ''
    lazy_attr = ' loading="lazy"' if lazy else ''
    # Only emit the webp <source> when the file actually exists — a missing webp
    # does NOT fall back to the jpg in <picture>, it just breaks the image.
    webp = ('<source srcset="/img/%s.webp" type="image/webp">' % n
            if os.path.exists(f'{ROOT}/img/{n}.webp') else '')
    return ('<picture%s>%s<img src="/img/%s.jpg" alt="%s"%s></picture>'
            % (cls_attr, webp, n, html.escape(alt), lazy_attr))

def detail_images(m):
    """Ordered image candidates for the product-detail carousel.
    Only images that actually exist in /img are included, so adding a new
    file (e.g. {img}-detail.jpg or {img}-insitu.jpg) and rebuilding is all
    it takes to grow a product's carousel."""
    # Lifestyle (-insitu) leads when it exists: the hook first, the material
    # verification second, the studio presentation last.
    cands = [
        (m['img'] + '-insitu',  f"{m['name']} — installed interior application"),
        (m['img'] + '-large',   f"{m['name']} {m['stone'].lower()} slab, large view"),
        (m['img'] + '-detail',  f"{m['name']} — close-up of surface texture and veining"),
        (m['img'] + '-studio',  f"{m['name']} {m['stone'].lower()} slab, studio view"),
    ]
    out = [(n, alt) for n, alt in cands if os.path.exists(f'{ROOT}/img/{n}.jpg')]
    return out or [(m['img'], f"{m['name']} {m['stone'].lower()} slab")]

def shell(title, desc, body, canon, extra_head='', og_img=None, preload=None):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{og_img or CONFIG['domain']+'/img/silver-wave-marble-hero.jpg'}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Archivo:wght@400;500;600&family=DM+Mono&display=swap" rel="stylesheet">
{f'<link rel="preload" as="image" href="{preload}" type="image/webp">' if preload else ''}\n<link rel="icon" type="image/png" sizes="192x192" href="/img/favicon-192.png">\n<link rel="apple-touch-icon" href="/img/favicon-512.png">\n<link rel="stylesheet" href="/css/site.css">\n<noscript><style>#grid .slab figure img{{opacity:1!important}}</style></noscript>
{extra_head}
</head>
<body>
<div class="grain"></div>
{ICONS}
<nav id="nav">
  <a class="brand" href="/"><img class="brand-mark" src="/img/at-monogram-gold.png" alt="" width="30" height="29"><span class="brand-gold">Stone Studio</span></a>
  <div class="navlinks">
    <a href="/#collection">Collection</a><a href="/#cut">Cut &amp; finish</a>
    <a href="/#process">How it works</a><a href="/#craft">Handicraft</a>
  </div>
  <div class="navcta">
    <a class="btn sm" href="{TEL}"><svg class="icon"><use href="#i-tel"/></svg><span>Call</span></a>
    <a class="btn sm solid-gold" href="{GREET}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg><span>WhatsApp</span></a>
    <button class="burger" id="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</nav>
<div class="mnav" id="mnav">
  <a href="/#collection">Collection</a>
  <a href="/#cut">Cut &amp; finish</a>
  <a href="/#process">How it works</a>
  <a href="/#craft">Handicraft</a>
  <a href="/collection/">The full library</a>
  <div class="mnav-cta">
    <a class="btn solid-gold" href="{GREET}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>WhatsApp us</a>
    <a class="btn" href="{TEL}"><svg class="icon"><use href="#i-tel"/></svg>Call the studio</a>
  </div>
</div>
{body}
<footer>
  <div class="wrap">
    <div class="fgrid">
      <div><a class="brand" href="/" style="font-size:1.8rem"><img class="brand-mark" src="/img/at-monogram-gold.png" alt="" width="40" height="38"><span class="brand-gold">Stone Studio</span></a>
        <p style="margin-top:18px;max-width:34ch;color:#ABA79F;font-size:.92rem">Natural stone and surfaces for architects, interior designers and builders. {CONFIG['city']}, Pakistan.</p></div>
      <div><h5>Explore</h5><ul>
        <li><a href="/#collection">Collection</a></li><li><a href="/#cut">Cut &amp; finish</a></li>
        <li><a href="/#process">How it works</a></li><li><a href="/#craft">Handicraft shop</a></li></ul></div>
      <div><h5>Get in touch</h5><ul>
        <li><a href="{GREET}" target="_blank" rel="noopener">WhatsApp</a></li>
        <li><a href="{TEL}">Call the studio</a></li>
        <li><a href="mailto:{CONFIG['mail']}">{CONFIG['mail']}</a></li></ul></div>
    </div>
    <div class="fbot"><span>© 2026 ATStoneStudio</span>
      <span class="lot">Material shown is representative — natural stone varies by block and lot.</span></div>
  </div>
</footer>
<div class="fab show" id="fab">
  <a class="ghost" href="{TEL}" aria-label="Call"><svg class="icon"><use href="#i-tel"/></svg><span>Call</span></a>
  <a href="{GREET}" target="_blank" rel="noopener" aria-label="WhatsApp"><svg class="icon"><use href="#i-wa"/></svg><span>WhatsApp</span></a>
</div>
<script src="/js/site.js" defer></script>
</body></html>"""

# ---------------- index ----------------
cards = '\n'.join(
  f'''<a class="slab" href="/collection/{m['slug']}/">
    <span class="view">View</span>
    <figure>{pic(m['img'], m['name']+' '+m['stone'].lower()+' slab')}</figure>
    <div class="slab-body"><h3>{m['name']}</h3><div class="spec">{m['stone']} · {m['spec']}</div><span class="lot">{m['lot']}</span></div>
  </a>''' for m in MATERIALS)

_seen=[]; 
for _m in MATERIALS:
    if _m.get('cat')=='terr': continue
    if _m['name'] not in _seen: _seen.append(_m['name'])
marq = ''.join(f'<span>{n}</span>' for n in _seen)*2

# category chip row + grouped grid
def cat_of(m): return m.get('cat','white')
chips = '<button class="chip on" data-cat="all">All materials</button>' + ''.join(
  f'<button class="chip" data-cat="{c["id"]}">{c["name"]}</button>' for c in CATEGORIES
) + '<button class="chip" data-cat="req">Engineered · More</button>'

def hover_src(m):
    """Lifestyle image URL for grid hover preview, if one exists."""
    n = m['img'] + '-insitu'
    if os.path.exists(f'{ROOT}/img/{n}.webp'): return f'/img/{n}.webp'
    if os.path.exists(f'{ROOT}/img/{n}.jpg'):  return f'/img/{n}.jpg'
    return None

def card(m):
    cname = next(c['name'] for c in CATEGORIES if c['id']==cat_of(m))
    hv = hover_src(m)
    hattr = f' data-hover="{hv}"' if hv else ''
    return f"""<a class="slab" data-cat="{cat_of(m)}"{hattr} href="/collection/{m['slug']}/">
    <span class="cat-tag">{cname}</span>
    <figure>{pic(m['img'], m['name']+' '+m['stone'].lower()+' slab')}</figure>
    <div class="slab-body"><h3>{m['name']}</h3><div class="spec">{m['stone']} · {m['spec']}</div><span class="lot">{m['lot']}</span></div>
    <span class="slab-cta">View stone <svg class="icon"><use href="#i-ar"/></svg></span>
  </a>"""

request_card = f"""<a class="slab req-card" data-cat="req" href="{WA('Hi ATStoneStudio — please send me the engineered surface catalogues.')}" target="_blank" rel="noopener">
    <div class="req-in">
      <span class="micro" style="color:var(--ochre)">Also available</span>
      <h3>Engineered surfaces &amp; more</h3>
      <p>Full vendor catalogues on request — hundreds of options we haven't photographed yet.</p>
      <span class="btn solid-gold sm" style="margin-top:18px"><svg class="icon"><use href="#i-wa"/></svg>Get the catalogues</span>
    </div>
  </a>"""

more_tile = """<a class="slab more-card" id="moretile" href="/collection/">
    <div class="more-in">
      <span class="micro">The full library</span>
      <b id="moretile-label">View all</b>
      <svg class="icon"><use href="#i-ar"/></svg>
    </div></a>"""

cards = '\n'.join(card(m) for m in MATERIALS) + more_tile + request_card
_seen=[]; 
for _m in MATERIALS:
    if _m.get('cat')=='terr': continue
    if _m['name'] not in _seen: _seen.append(_m['name'])
marq = ''.join(f'<span>{n}</span>' for n in _seen)*2

index_body = f"""
<header class="hero">
  <div class="hero-img">{pic('silver-wave-marble-hero','Silver Wave charcoal marble slab, cross-cut','',False,False)}</div>
  <div class="hero-in wrap">
    <span class="micro fade" style="display:block;margin-bottom:24px">Natural stone &amp; surfaces</span>
    <h1><span class="ln"><span>No two slabs</span></span><span class="ln"><span>are <em>ever</em></span></span><span class="ln"><span>the same.</span></span></h1>
    <p class="fade">Marble, granite, travertine and engineered surfaces — held by lot, sampled in your hand before you spend a rupee.</p>
    <div class="hero-actions fade">
      <a class="btn wa-green" href="{GREET}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>WhatsApp us — replies in minutes</a>
      <a class="btn" href="#collection">Browse the collection</a>
    </div>
    <div class="trust fade">
      <span>✓ Free first sample box</span><span>✓ Reserved from one block</span><span>✓ Fixing managed end-to-end</span>
    </div>
  </div>
</header>
<div class="marq"><div class="marq-in">{marq}</div></div>

<section class="stats wrap">
  <div class="stat rev"><b data-count="12">0</b><span>materials in the library, growing monthly</span></div>
  <div class="stat rev"><b data-count="1">0</b><span>block — your whole order, one lot, unbroken veining</span></div>
  <div class="stat rev"><b>Free</b><span>first sample box, delivered across {CONFIG['city']}</span></div>
  <div class="stat rev"><b>Minutes</b><span>typical WhatsApp reply time, Mon–Sat</span></div>
</section>

<section id="collection" class="wrap">
  <div class="rev">
    <div class="eyebrow"><span class="micro">The collection</span></div>
    <h2>Find your stone by family.</h2>
    <p class="lede">Filter by category, tap any slab for its full page. We quote against your drawings — thickness, finish and cut all change the price, so no fantasy rates here.</p>
  </div>
  <div class="chips rev">{chips}</div>
  <div class="grid" id="grid">{cards}</div>
</section>

<section id="cut" class="cut"><div class="wrap">
  <div class="rev">
    <div class="eyebrow"><span class="micro">Cut &amp; finish</span></div>
    <h2>Same quarry. Same name. Completely different stone.</h2>
    <p class="lede">How a block is sawn changes the material more than most people expect. Specify the cut — or work with someone who does it for you.</p>
  </div>
  <div class="cutgrid rev">
    <div><figure>{pic('silver-wave-vein-cut-marble','Vein-cut marble with straight linear grain')}</figure>
      <span class="micro">Vein-cut · striato</span><h3>Sawn with the bedding</h3>
      <p>Straight, linear, wood-grain stripes. Calm and directional — for long walls and spaces that should feel ordered.</p></div>
    <div><figure>{pic('silver-wave-cross-cut-marble','Cross-cut marble with open cloudy pattern')}</figure>
      <span class="micro">Cross-cut · fleuri</span><h3>Sawn against the bedding</h3>
      <p>Open, cloudy, organic movement. Dramatic and unrepeatable — for the wall everyone photographs.</p></div>
  </div>
  <p class="note rev"><strong>Finish changes price and behaviour too.</strong> Polished saturates the veining and shows water marks. Honed hides wear — the default for floors. Leathered suits darker stone. We walk you through it before you commit.</p>
</div></section>

<section id="process" class="wrap">
  <div class="rev"><div class="eyebrow"><span class="micro">How it works</span></div><h2>Five steps. You hold the stone before you decide.</h2></div>
  <div class="steps rev">
    <div class="step"><span class="n">01</span><h4>Talk</h4><p>Drawings, a mood board, or a photo of the space — WhatsApp is fastest.</p></div>
    <div class="step"><span class="n">02</span><h4>Samples</h4><p>Physical pieces across {CONFIG['city']}, couriered nationwide. Free first box.</p></div>
    <div class="step"><span class="n">03</span><h4>Measure</h4><p>Site measurement plus a wastage allowance — cutting losses aren't your problem.</p></div>
    <div class="step"><span class="n">04</span><h4>Reserve</h4><p>Full quantity held from one lot, photographed before dispatch.</p></div>
    <div class="step"><span class="n">05</span><h4>Fabricate &amp; fix</h4><p>Cutting, edges and installation, managed end to end.</p></div>
  </div>
</section>

<section class="band"><div class="wrap rev">
  <div class="eyebrow" style="justify-content:center"><span class="micro">Talk to us</span></div>
  <h2>Hold it in your hand before you decide.</h2>
  <p class="lede">Tell us what you're building. We'll send the pieces worth looking at — free, this week.</p>
  <div class="chans">
    <a class="chan" href="{GREET}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg><b>WhatsApp</b><small>Fastest reply</small></a>
    <a class="chan" href="{TEL}"><svg class="icon"><use href="#i-tel"/></svg><b>Call the studio</b><small>Mon–Sat, 10–7</small></a>
    <a class="chan" href="mailto:{CONFIG['mail']}"><svg class="icon"><use href="#i-mail"/></svg><b>Email</b><small>{CONFIG['mail']}</small></a>
  </div>
</div></section>

<section id="craft" class="wrap craft">
  <figure class="rev">{pic('travertine-homeware-studio','Travertine homeware on dark studio backdrop')}</figure>
  <div class="rev">
    <div class="eyebrow"><span class="micro">ATStoneStudio Home</span></div>
    <h2>The offcuts become objects.</h2>
    <p class="lede">Basins, serving boards, vases and clocks — hand-finished from marble, onyx and travertine by the same workshops that supply our slabs.</p>
    <a class="btn" href="{WA('Hi ATStoneStudio — I would like to see the handicraft catalogue.')}" target="_blank" rel="noopener">Ask for the catalogue</a>
  </div>
</section>"""

os.makedirs(ROOT, exist_ok=True)
open(f'{ROOT}/index.html','w').write(shell(
  'ATStoneStudio — Natural Stone & Surfaces, Karachi',
  'Marble, granite, travertine and engineered surfaces for architects, designers and builders in Pakistan. Held by lot. Talk to us on WhatsApp.',
  index_body, CONFIG['domain']+'/', preload='/img/silver-wave-marble-hero.webp'))

# ---------------- material pages ----------------
for m in MATERIALS:
    ask = WA(f"Hi ATStoneStudio — I'm interested in {m['name']} ({m['lot']}). Could you send a sample and pricing?")
    same = [x for x in MATERIALS if x.get('cat')==m.get('cat') and x['slug']!=m['slug']]
    rest = [x for x in MATERIALS if x.get('cat')!=m.get('cat')]
    others = (same + rest)[:3]
    rel = '\n'.join(f'''<a class="slab"{f' data-hover="{hover_src(o)}"' if hover_src(o) else ''} href="/collection/{o['slug']}/">
      <figure>{pic(o['img'], o['name']+' slab')}</figure>
      <div class="slab-body"><h3>{o['name']}</h3><div class="spec">{o['stone']} · {o['spec']}</div></div></a>''' for o in others)
    ld = json.dumps({"@context":"https://schema.org","@type":"Product","name":m['name']+' '+m['stone'],
      "description":m['desc'],"sku":m['lot'],"image":f"{CONFIG['domain']}/img/{m['img']}-large.jpg",
      "brand":{"@type":"Brand","name":"ATStoneStudio"}})
    imgs = detail_images(m)
    if len(imgs) > 1:
        slides = ''.join(
            f'<figure class="car-slide">{pic(n, alt, "", False, i > 0)}</figure>'
            for i, (n, alt) in enumerate(imgs))
        dots = ''.join(
            f'<button class="car-dot{" on" if i == 0 else ""}" data-i="{i}" '
            f'aria-label="Image {i+1} of {len(imgs)}"></button>' for i in range(len(imgs)))
        media = f'''<div class="carousel rev in" tabindex="0" aria-roledescription="carousel" aria-label="{html.escape(m['name'])} images">
      <div class="car-track">{slides}</div>
      <button class="car-btn car-prev" aria-label="Previous image"><svg class="icon"><use href="#i-ar"/></svg></button>
      <button class="car-btn car-next" aria-label="Next image"><svg class="icon"><use href="#i-ar"/></svg></button>
      <div class="car-dots">{dots}</div>
    </div>'''
    else:
        media = f'<figure class="rev in">{pic(imgs[0][0], imgs[0][1], "", False, False)}</figure>'
    body = f"""
<main class="wrap detail">
  <div class="crumb micro"><a href="/">Home</a> / <a href="/#collection">Collection</a> / {m['name']}</div>
  <div class="detail-grid">
    {media}
    <div class="rev in">
      <span class="micro">{m['stone']}</span>
      <h1 class="dname">{m['name']}</h1>
      <p class="lede">{m['desc']}</p>
      <span class="lot" style="display:block;margin-top:14px">{m['lot']}</span>
      <div class="dl">
        <div><span>Pattern</span><b>{m['spec']}</b></div>
        <div><span>Finishes</span><b>{m['fin']}</b></div>
        <div><span>Thickness</span><b>{m['thk']}</b></div>
        <div><span>Typical use</span><b>{m['use']}</b></div>
      </div>
      <div class="acts">
        <a class="btn solid-gold" href="{ask}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>Ask about this stone</a>
        <a class="btn" href="{TEL}"><svg class="icon"><use href="#i-tel"/></svg>Call</a>
      </div>
      <p class="note" style="margin-top:34px">Every enquiry starts with a physical sample — free on your first request. Natural stone varies by block and lot; we photograph your reserved lot before it leaves the yard.</p>
    </div>
  </div>
  <div class="relhead"><div class="eyebrow"><span class="micro">Also in the collection</span></div></div>
  <div class="relgrid">{rel}</div>
</main>"""
    d = f'{ROOT}/collection/{m["slug"]}'
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html','w').write(shell(
      f"{m['name']} — {m['stone']} | ATStoneStudio Karachi",
      f"{m['name']}: {m['desc'][:150]}",
      body, f"{CONFIG['domain']}/collection/{m['slug']}/",
      extra_head=f'<script type="application/ld+json">{ld}</script>', og_img=f"{CONFIG['domain']}/img/{m['img']}-large.jpg"))

     
# ---------------- collection listing pages ----------------
def listing_page(cat_id, path, title, blurb):
    items = [m for m in MATERIALS if cat_id is None or m.get('cat')==cat_id]
    chip_links = '<a class="chip%s" href="/collection/">All materials</a>' % (' on' if cat_id is None else '')
    for c in CATEGORIES:
        chip_links += '<a class="chip%s" href="/collection/family/%s/">%s</a>' % (
            ' on' if c['id']==cat_id else '', c['id'], c['name'])
    body = f"""
<main class="wrap detail listing">
  <div class="crumb micro"><a href="/">Home</a> / <a href="/collection/">Collection</a>{' / '+title if cat_id else ''}</div>
  <span class="micro">{'The collection' if cat_id is None else 'Family'}</span>
  <h1 class="dname">{title}</h1>
  <p class="lede">{blurb} <b style="color:var(--gold-a)">{len(items)} material{'s' if len(items)!=1 else ''}.</b></p>
  <div class="chips" style="position:static;background:none">{chip_links}</div>
  <div class="grid">{''.join(card(m) for m in items)}{request_card if cat_id is None else ''}</div>
</main>"""
    d = f'{ROOT}{path}'
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html','w').write(shell(
        f"{title} — ATStoneStudio Collection",
        f"{blurb} Browse {len(items)} materials, held by lot in Karachi.",
        body, f"{CONFIG['domain']}{path}/".replace('//','/').replace(':/','://')))

listing_page(None, '/collection', 'Every material we hold.',
    'Marble, travertine and terrazzo — the complete library, each one sampled in your hand before you commit.')
for c in CATEGORIES:
    listing_page(c['id'], f"/collection/family/{c['id']}", c['name'], c['blurb'])

# ---------------- 404, sitemap, robots, headers ----------------
open(f'{ROOT}/404.html','w').write(shell('Page not found — ATStoneStudio','This page does not exist.',
  '<main class="wrap detail" style="text-align:center"><h1 class="dname" style="margin-top:40px">Nothing here.</h1>'
  '<p class="lede" style="margin:20px auto 40px">The page you were after has moved or never existed.</p>'
  '<a class="btn gold" href="/">Back to the collection</a></main>', CONFIG['domain']+'/404'))

urls = [CONFIG['domain']+'/', CONFIG['domain']+'/collection/'] \
     + [f"{CONFIG['domain']}/collection/family/{c['id']}/" for c in CATEGORIES] \
     + [f"{CONFIG['domain']}/collection/{m['slug']}/" for m in MATERIALS]
open(f'{ROOT}/sitemap.xml','w').write(
  '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + '\n'.join(f'  <url><loc>{u}</loc></url>' for u in urls) + '\n</urlset>')
open(f'{ROOT}/robots.txt','w').write(f"User-agent: *\nAllow: /\nSitemap: {CONFIG['domain']}/sitemap.xml\n")
open(f'{ROOT}/_headers','w').write(
"""/*
  Cache-Control: no-cache
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
/img/*
  Cache-Control: public, max-age=31536000, immutable
/css/*
  Cache-Control: public, max-age=604800
/js/*
  Cache-Control: public, max-age=604800
""")
print('pages:', 1+len(MATERIALS)+1, '| sitemap urls:', len(urls))
