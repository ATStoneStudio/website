# ATStoneStudio — Deployment Guide

A complete static site: homepage, 12 material pages, 404, sitemap, robots,
security headers. No build step, no dependencies. Deploy the folder as-is.

## Before deploying — 2 minutes, required

All contact links are generated from `build.py`. The numbers are placeholders:

1. Open `build.py`, edit `CONFIG` at the top:
   - `wa`  : WhatsApp Business number — digits only, e.g. `9230012345678`
   - `tel` : the dial number, e.g. `+92 300 1234567`
2. Run `python3 build.py` (only stdlib needed) — regenerates every page.

No Python handy? Find-and-replace across all .html files:
`923000000000` → your WhatsApp number, `+923000000000` → your dial number.

## Deploy to Cloudflare Pages (recommended, free)

1. Create a free account at dash.cloudflare.com
2. **Workers & Pages → Create → Pages → Upload assets**
3. Drag the contents of this folder in. Live in ~1 minute at
   `<project>.pages.dev`.

Better: push this folder to a GitHub repo and use **Connect to Git** instead —
every push auto-deploys, and you get preview URLs per branch. As an engineer
you'll prefer this within a week.

(Netlify and Vercel work identically — drag-and-drop or Git. `_headers` is
Cloudflare/Netlify syntax; on Vercel move those rules into `vercel.json`.)

## Connect www.atstonestudio.com

Your domain is registered at Squarespace. You do NOT need to transfer it.

**Option A — point it (fast, registration stays at Squarespace):**
1. Cloudflare Pages → your project → **Custom domains → add** `www.atstonestudio.com`
2. Squarespace: **Settings → Domains → your domain → DNS settings → Custom Records**
3. Delete the Squarespace Defaults (the A records pointing at Squarespace and
   the www CNAME), then add:
   `CNAME  www  <project>.pages.dev`
4. For the bare domain `atstonestudio.com`: Squarespace DNS can't CNAME an apex.
   Simplest: in Squarespace, forward the bare domain → `https://www.atstonestudio.com`.
5. Propagation: minutes to 48h.

**Option B — move DNS to Cloudflare (cleaner long-term):**
Add the domain as a site in Cloudflare (free plan), then change the nameservers
at Squarespace to the two Cloudflare gives you. Registration and billing stay
with Squarespace; DNS management moves to Cloudflare, which lets Pages handle
both apex and www natively, with CDN and analytics included.

⚠ If you use the domain for email (asad@atstonestudio.com), copy the MX records
into Cloudflare BEFORE switching nameservers, or mail stops arriving.

## After it's live

- Google Search Console → add property → submit `/sitemap.xml`
- Meta Pixel: paste the pixel snippet into the `shell()` head in `build.py`,
  rebuild, redeploy — that's your ad tracking for the lead-gen campaigns
- Test every WhatsApp link from a real phone

## Content warnings (unchanged from before)

- Finishes/thickness specs are industry-standard placeholders — confirm with
  your operations manager before launch
- Lot codes are the proposed scheme, not real inventory
- `/#craft` "Ask for the catalogue" points at WhatsApp until the Shopify store
  exists; swap the href when it does

## Structure

```
index.html                 homepage
collection/<slug>/         12 material pages (Product JSON-LD included)
css/site.css  js/site.js
img/                       58 files — every image in JPEG + WebP, SEO-named
sitemap.xml  robots.txt  404.html  _headers
build.py                   regenerate everything from one data source
```
