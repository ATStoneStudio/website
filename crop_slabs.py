#!/usr/bin/env python3
"""One-off: crop uncropped slab photos to texture-only (NYL standard).
Writes cropped -large.jpg/.webp, refreshes base card image, keeps originals in _to_delete/originals/."""
import os, shutil
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG  = os.path.join(ROOT, 'img')
BAK  = os.path.join(ROOT, '_to_delete', 'originals')
os.makedirs(BAK, exist_ok=True)

# base-name: (left, top, right, bottom) as fractions to KEEP
CROPS = {
 'athens-wood-vein-cut-marble-slab':      (0.00, 0.08, 0.86, 0.90),
 'silver-wave-vein-cut-charcoal-marble':  (0.00, 0.20, 0.80, 0.83),
 'silver-wave-cross-cut-charcoal-marble': (0.04, 0.20, 0.90, 0.98),
 'grey-wooden-vein-cut-marble-slab':      (0.00, 0.10, 0.96, 0.86),
 'diana-royal-travertine-slab':           (0.00, 0.36, 0.94, 0.98),
 'emperador-light-marble-slab':           (0.20, 0.28, 0.93, 0.92),
 'bookmatched-white-marble-statement':    (0.05, 0.18, 0.84, 0.92),
 'cream-gold-vein-marble-slab':           (0.12, 0.16, 1.00, 1.00),
 'emperador-dark-brown-marble-slab':      (0.00, 0.08, 0.96, 1.00),
}

for base, (l, t, r, b) in CROPS.items():
    src = os.path.join(IMG, base + '-large.jpg')
    bak = os.path.join(BAK, base + '-large.jpg')
    if not os.path.exists(bak):
        shutil.copy2(src, bak)          # crop from pristine original on re-runs
    im = Image.open(bak).convert('RGB')
    w, h = im.size
    im = im.crop((int(w*l), int(h*t), int(w*r), int(h*b)))
    im.save(os.path.join(IMG, base + '-large.jpg'), quality=88)
    im.save(os.path.join(IMG, base + '-large.webp'), quality=85)
    card = im.copy(); card.thumbnail((1000, 1000), Image.LANCZOS)
    card.save(os.path.join(IMG, base + '.jpg'), quality=84)
    card.save(os.path.join(IMG, base + '.webp'), quality=82)
    print(base, im.size)
