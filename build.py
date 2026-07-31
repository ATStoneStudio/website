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

MATERIALS = [
 dict(slug='new-york-lilac',   name='New York Lilac',   img='new-york-lilac-marble-slab',          stone='Marble', spec='Violet vein on white',      lot='ATS-MRB-NYL-01', fin='Polished · Honed', thk='18 / 20 mm', use='Feature walls, vanities',
      desc="A white Turkish marble webbed with violet-black veining that no two slabs repeat. The most photographed stone in our collection and the one designers ask about first."),
 dict(slug='silver-portoro',   name='Silver Portoro',   img='silver-portoro-black-marble-slab',    stone='Marble', spec='Silver burst on black',     lot='ATS-MRB-SPR-02', fin='Polished · Honed', thk='18 / 20 mm', use='Islands, reception desks',
      desc="Deep black ground broken by horizontal bursts of silver-white. Made for the one surface in a room that everything else defers to."),
 dict(slug='emperador-dark',   name='Emperador Dark',   img='emperador-dark-brown-marble-slab',    stone='Marble', spec='Brecciated brown',          lot='ATS-MRB-EMD-01', fin='Polished · Honed · Leathered', thk='18 / 20 / 30 mm', use='Floors, cladding',
      desc="Rich chocolate brown shot with fine tan veining. Forgiving in traffic, warm under light, and one of the few marbles that suits a leathered finish beautifully."),
 dict(slug='athens-wood',      name='Athens Wood',      img='athens-wood-vein-cut-marble-slab',    stone='Marble', spec='Vein-cut brown',            lot='ATS-MRB-ATW-01', fin='Polished · Honed', thk='18 / 20 mm', use='Wall runs, staircases',
      desc="Sawn with the bedding so the grain runs straight, like timber cut from stone. Calm and directional — it makes long walls feel taller and corridors feel intentional."),
 dict(slug='silver-wave-cross',name='Silver Wave',      img='silver-wave-cross-cut-charcoal-marble',stone='Marble', spec='Cross-cut charcoal',       lot='ATS-MRB-SWC-02', fin='Polished · Honed', thk='18 / 20 mm', use='Feature walls',
      desc="The same quarry as our vein-cut Silver Wave, sawn against the bedding instead — open, cloudy, unrepeatable movement. Compare the two and you understand why cut matters."),
 dict(slug='silver-wave-vein', name='Silver Wave',      img='silver-wave-vein-cut-charcoal-marble',stone='Marble', spec='Vein-cut charcoal',         lot='ATS-MRB-SWV-01', fin='Polished · Honed', thk='18 / 20 mm', use='Cladding, long runs',
      desc="Charcoal grey in tight linear bands. The disciplined sibling of our cross-cut Silver Wave — specify this cut for continuity across large runs."),
 dict(slug='grey-wooden',      name='Grey Wooden',      img='grey-wooden-vein-cut-marble-slab',    stone='Marble', spec='Vein-cut grey',             lot='ATS-MRB-GRW-01', fin='Polished · Honed', thk='18 / 20 mm', use='Floors, bathrooms',
      desc="Soft grey with a fine timber grain. The quiet workhorse of modern bathrooms — neutral enough to disappear, textured enough never to look flat."),
 dict(slug='diana-royal',      name='Diana Royal',      img='diana-royal-travertine-slab',         stone='Travertine', spec='Warm beige',            lot='ATS-TRV-DNR-01', fin='Honed · Filled', thk='20 / 30 mm', use='Floors, exteriors',
      desc="Warm beige travertine with the soft, pitted character the stone is loved for. Honed and filled for interiors; equally at home outdoors."),
 dict(slug='emperador-light',  name='Emperador Light',  img='emperador-light-marble-slab',         stone='Marble', spec='Golden tan',                lot='ATS-MRB-EML-01', fin='Polished · Honed', thk='18 / 20 mm', use='Floors, vanities',
      desc="Golden tan with soft cream veining. Reads as warmth rather than colour — pairs with brass, timber and linen without competing."),
 dict(slug='ziarat-white',     name='Ziarat White',     img='ziarat-white-pakistani-marble-slab',  stone='Marble', spec='Pakistani white',           lot='ATS-MRB-ZRW-01', fin='Polished · Honed', thk='18 / 20 / 30 mm', use='Floors, stairs, cladding',
      desc="Pakistan's own white marble, quarried in Balochistan — clean ground with fine grey linear veining. Local provenance, shorter lead times, and a price that lets you use it generously."),
 dict(slug='bookmatched-white',name='Bookmatched White',img='bookmatched-white-marble-statement',  stone='Marble', spec='Mirrored pair',             lot='ATS-MRB-BMW-01', fin='Polished', thk='18 / 20 mm', use='Statement walls',
      desc="Adjacent slabs from the same block, opened like a book so the veining mirrors across the joint. The single most impressive thing natural stone can do — and it must be reserved as a pair."),
 dict(slug='cream-gold-vein',  name='Cream Gold Vein',  img='cream-gold-vein-marble-slab',         stone='Marble', spec='Gold on cream',             lot='ATS-MRB-CGV-01', fin='Polished · Honed', thk='18 / 20 mm', use='Vanities, tabletops',
      desc="Cream ground with branching black and ochre-gold veining. Ornate without tipping into heavy — a vanity stone above all."),
]

WA = lambda t: f"https://wa.me/{CONFIG['wa']}?text=" + t.replace(' ','%20').replace('—','%E2%80%94').replace("'", '%27').replace('(','%28').replace(')','%29').replace(',','%2C').replace('?','%3F')
GREET = WA("Hi ATStoneStudio — I'd like to talk about a project.")
TEL   = 'tel:' + CONFIG['tel'].replace(' ','')

ICONS = """<svg style="display:none"><symbol id="i-wa" viewBox="0 0 24 24"><path d="M17.47 14.38c-.3-.15-1.75-.86-2.02-.96-.27-.1-.47-.15-.67.15-.2.3-.77.96-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.25-.46-2.38-1.47-.88-.78-1.47-1.75-1.65-2.05-.17-.3-.02-.46.13-.6.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.01-1.04 2.47s1.06 2.87 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.75-.72 2-1.41.25-.69.25-1.28.17-1.41-.07-.13-.27-.2-.57-.35M12.05 21.8h-.02a9.8 9.8 0 01-4.99-1.37l-.36-.21-3.71.97.99-3.62-.23-.37a9.78 9.78 0 01-1.5-5.22c0-5.4 4.4-9.8 9.82-9.8a9.75 9.75 0 016.94 2.88 9.72 9.72 0 012.87 6.93c0 5.4-4.4 9.8-9.81 9.8M20.52 3.45A11.66 11.66 0 0012.05 0C5.6 0 .35 5.25.34 11.7c0 2.06.54 4.08 1.56 5.86L.24 24l6.59-1.73a11.7 11.7 0 005.21 1.33h.01c6.45 0 11.7-5.25 11.7-11.7a11.63 11.63 0 00-3.43-8.28"/></symbol><symbol id="i-tel" viewBox="0 0 24 24"><path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.02-.24c1.12.37 2.33.57 3.57.57a1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.24.2 2.45.57 3.57a1 1 0 01-.25 1.02l-2.2 2.2z"/></symbol><symbol id="i-mail" viewBox="0 0 24 24"><path d="M20 4H4a2 2 0 00-2 2v12a2 2 0 002 2h16a2 2 0 002-2V6a2 2 0 00-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/></symbol><symbol id="i-ar" viewBox="0 0 24 24"><path d="M8.6 5.4L15.2 12l-6.6 6.6" fill="none" stroke="currentColor" stroke-width="1.6"/></symbol></svg>"""

def pic(img, alt, cls='', large=False, lazy=True):
    n = img + ('-large' if large else '')
    return (f'<picture{f" class=\"{cls}\"" if cls else ""}>'
            f'<source srcset="/img/{n}.webp" type="image/webp">'
            f'<img src="/img/{n}.jpg" alt="{html.escape(alt)}"{" loading=\"lazy\"" if lazy else ""}>'
            f'</picture>')

def shell(title, desc, body, canon, extra_head=''):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{CONFIG['domain']}/img/new-york-lilac-marble-hero-karachi.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Archivo:wght@400;500;600&family=DM+Mono&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
{extra_head}
</head>
<body>
<div class="grain"></div>
{ICONS}
<nav id="nav">
  <a class="brand" href="/">AT<i>·</i>StoneStudio</a>
  <div class="navlinks">
    <a href="/#collection">Collection</a><a href="/#cut">Cut &amp; finish</a>
    <a href="/#process">How it works</a><a href="/#craft">Handicraft</a>
  </div>
  <div class="navcta">
    <a class="btn sm" href="{TEL}"><svg class="icon"><use href="#i-tel"/></svg><span>Call</span></a>
    <a class="btn sm solid-gold" href="{GREET}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg><span>WhatsApp</span></a>
  </div>
</nav>
{body}
<footer>
  <div class="wrap">
    <div class="fgrid">
      <div><a class="brand" href="/" style="font-size:1.8rem">AT<i>·</i>StoneStudio</a>
        <p style="margin-top:18px;max-width:34ch;color:#ABA79F;font-size:.92rem">Natural stone and surfaces for architects, interior designers and builders. {CONFIG['city']}, Pakistan.</p></div>
      <div><h5>Explore</h5><ul>
        <li><a href="/#collection">Collection</a></li><li><a href="/#cut">Cut &amp; finish</a></li>
        <li><a href="/#process">How it works</a></li><li><a href="/#craft">Handicraft shop</a></li></ul></div>
      <div><h5>Get in touch</h5><ul>
        <li><a href="{GREET}" target="_blank" rel="noopener">WhatsApp</a></li>
        <li><a href="{TEL}">Call the studio</a></li>
        <li><a href="mailto:{CONFIG['mail']}">{CONFIG['mail']}</a></li>
        <li>Showroom by appointment</li></ul></div>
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

marq = ''.join(f'<span>{m["name"]}</span>' for m in MATERIALS)*2

index_body = f"""
<header class="hero">
  <div class="hero-img">{pic('new-york-lilac-marble-hero-karachi','New York Lilac marble slab with violet veining','',False,False)}</div>
  <div class="hero-in wrap">
    <span class="micro fade" style="display:block;margin-bottom:28px">{CONFIG['city']} · Natural stone &amp; surfaces</span>
    <h1><span class="ln"><span>No two slabs</span></span><span class="ln"><span>are <em>ever</em></span></span><span class="ln"><span>the same.</span></span></h1>
    <p class="fade">Marble, granite, travertine and engineered surfaces — sourced from Pakistan's quarries and the world's, and held by lot so what you specify is what gets installed.</p>
    <div class="hero-actions fade">
      <a class="btn solid-gold" href="{GREET}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>Message us on WhatsApp</a>
      <a class="btn" href="#collection">See the collection</a>
    </div>
  </div>
</header>
<div class="marq"><div class="marq-in">{marq}</div></div>
<section class="wrap statement">
  <div class="rev">
    <div class="eyebrow"><span class="micro">What we do</span></div>
    <h2>A studio, not a stockyard.</h2>
    <p class="lede">Most suppliers sell you whatever is on the floor that week. We work the other way round — you tell us what you're building, we send physical samples, and only once you've held the stone do we reserve your quantity from a single block, so the veining runs continuously across the finished floor.</p>
    <p class="lede">One point of contact from selection through to fixing. No coordinating three vendors and hoping the shades match.</p>
  </div>
  <figure class="rev">{pic('bookmatched-white-marble-pair','Bookmatched white marble slab pair')}</figure>
</section>
<section id="collection" class="wrap">
  <div class="colhead rev">
    <div>
      <div class="eyebrow"><span class="micro">The collection</span></div>
      <h2>Twelve materials, held by lot.</h2>
      <p class="lede">Tap any slab for its full page. Pricing depends on thickness, finish, edge profile and area — so we quote against your drawings rather than publish a rate that won't hold.</p>
    </div>
    <div class="railnav">
      <button class="arrow" data-nudge="-1" aria-label="Previous"><svg class="icon" style="transform:rotate(180deg)"><use href="#i-ar"/></svg></button>
      <button class="arrow" data-nudge="1" aria-label="Next"><svg class="icon"><use href="#i-ar"/></svg></button>
    </div>
  </div>
  <div class="rail" id="rail">{cards}</div>
  <div class="prog"><i id="prog"></i></div>
</section>
<section id="cut" class="cut"><div class="wrap">
  <div class="rev">
    <div class="eyebrow"><span class="micro">Cut &amp; finish</span></div>
    <h2>Same quarry. Same name. Completely different stone.</h2>
    <p class="lede">How a block is sawn changes the material more than most people expect. Specify the cut, or you may receive something technically correct and visually wrong.</p>
  </div>
  <div class="cutgrid rev">
    <div><figure>{pic('silver-wave-vein-cut-marble','Vein-cut marble with straight linear grain')}</figure>
      <span class="micro">Vein-cut · striato</span><h3>Sawn with the bedding</h3>
      <p>Straight, linear, wood-grain stripes. Calm and directional — the choice for long wall runs and anywhere the eye should travel quietly.</p></div>
    <div><figure>{pic('silver-wave-cross-cut-marble','Cross-cut marble with open cloudy pattern')}</figure>
      <span class="micro">Cross-cut · fleuri</span><h3>Sawn against the bedding</h3>
      <p>Open, cloudy, organic movement. Dramatic and unrepeatable — for feature walls, islands, and anywhere the stone is the event.</p></div>
  </div>
  <p class="note rev"><strong>Finish changes price and behaviour too.</strong> Polished saturates the veining and shows every water mark. Honed is matte, hides wear, and is standard for floors. Leathered adds texture with a soft sheen and suits darker stone. We'll walk you through it before you commit.</p>
</div></section>
<section id="process" class="wrap">
  <div class="rev"><div class="eyebrow"><span class="micro">How it works</span></div><h2>Five steps, in this order.</h2></div>
  <div class="steps rev">
    <div class="step"><span class="n">01</span><h4>Talk</h4><p>Send us your drawings, a mood board, or just a photo of the space. WhatsApp is fastest.</p></div>
    <div class="step"><span class="n">02</span><h4>Samples</h4><p>Physical pieces delivered across {CONFIG['city']}, couriered nationwide. Free on the first request.</p></div>
    <div class="step"><span class="n">03</span><h4>Measure</h4><p>Site measurements with a wastage allowance added, so cutting losses don't become your problem.</p></div>
    <div class="step"><span class="n">04</span><h4>Reserve</h4><p>Your full quantity held from one lot, photographed before it leaves the yard.</p></div>
    <div class="step"><span class="n">05</span><h4>Fabricate &amp; fix</h4><p>Cutting, edge profiling and installation, managed end to end.</p></div>
  </div>
</section>
<section class="band"><div class="wrap rev">
  <div class="eyebrow" style="justify-content:center"><span class="micro">Talk to us</span></div>
  <h2>Hold it in your hand before you decide.</h2>
  <p class="lede">Nobody specifies stone from a screen. Tell us what you're building and we'll send the pieces worth looking at.</p>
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
    <p class="lede">Basins, serving boards, vases and clocks — hand-finished from marble, onyx and travertine by the same workshops that supply our slabs. Ready to ship, priced online.</p>
    <a class="btn" href="{WA('Hi ATStoneStudio — I would like to see the handicraft catalogue.')}" target="_blank" rel="noopener">Ask for the catalogue</a>
  </div>
</section>"""

os.makedirs(ROOT, exist_ok=True)
open(f'{ROOT}/index.html','w').write(shell(
  'ATStoneStudio — Natural Stone & Surfaces, Karachi',
  'Marble, granite, travertine and engineered surfaces for architects, designers and builders in Pakistan. Held by lot. Talk to us on WhatsApp.',
  index_body, CONFIG['domain']+'/'))

# ---------------- material pages ----------------
for m in MATERIALS:
    ask = WA(f"Hi ATStoneStudio — I'm interested in {m['name']} ({m['lot']}). Could you send a sample and pricing?")
    others = [x for x in MATERIALS if x['slug']!=m['slug']][:3]
    rel = '\n'.join(f'''<a class="slab" href="/collection/{o['slug']}/">
      <figure>{pic(o['img'], o['name']+' slab')}</figure>
      <div class="slab-body"><h3>{o['name']}</h3><div class="spec">{o['stone']} · {o['spec']}</div></div></a>''' for o in others)
    ld = json.dumps({"@context":"https://schema.org","@type":"Product","name":m['name']+' '+m['stone'],
      "description":m['desc'],"sku":m['lot'],"image":f"{CONFIG['domain']}/img/{m['img']}-large.jpg",
      "brand":{"@type":"Brand","name":"ATStoneStudio"}})
    body = f"""
<main class="wrap detail">
  <div class="crumb micro"><a href="/">Home</a> / <a href="/#collection">Collection</a> / {m['name']}</div>
  <div class="detail-grid">
    <figure class="rev in">{pic(m['img'], m['name']+' '+m['stone'].lower()+' slab, large view', '', True, False)}</figure>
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
      extra_head=f'<script type="application/ld+json">{ld}</script>'))

# ---------------- 404, sitemap, robots, headers ----------------
open(f'{ROOT}/404.html','w').write(shell('Page not found — ATStoneStudio','This page does not exist.',
  '<main class="wrap detail" style="text-align:center"><h1 class="dname" style="margin-top:40px">Nothing here.</h1>'
  '<p class="lede" style="margin:20px auto 40px">The page you were after has moved or never existed.</p>'
  '<a class="btn gold" href="/">Back to the collection</a></main>', CONFIG['domain']+'/404'))

urls = [CONFIG['domain']+'/'] + [f"{CONFIG['domain']}/collection/{m['slug']}/" for m in MATERIALS]
open(f'{ROOT}/sitemap.xml','w').write(
  '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + '\n'.join(f'  <url><loc>{u}</loc></url>' for u in urls) + '\n</urlset>')
open(f'{ROOT}/robots.txt','w').write(f"User-agent: *\nAllow: /\nSitemap: {CONFIG['domain']}/sitemap.xml\n")
open(f'{ROOT}/_headers','w').write(
"""/*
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
print()
print('== CONFIG CHECK ==')
print('WhatsApp :', CONFIG['wa'])
print('Phone    :', CONFIG['tel'])
if CONFIG['wa'] == '923122121257':
    print('!! WARNING: WhatsApp is still the PLACEHOLDER number — edit CONFIG and re-run')
print('Rebuilt into:', ROOT)
