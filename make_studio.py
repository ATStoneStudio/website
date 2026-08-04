#!/usr/bin/env python3
"""Regenerate all {img}-studio images: real slab texture composited onto a
light, warm studio backdrop (soft shadow + faint floor reflection).
Run from the deploy folder: python3 make_studio.py"""
import os, glob
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG  = os.path.join(ROOT, 'img')
W, H = 1500, 1000

def vgrad(size, top, bot):
    w, h = size
    g = Image.new('RGB', (1, h))
    for y in range(h):
        t = y / max(h - 1, 1)
        g.putpixel((0, y), tuple(int(a + (b - a) * t) for a, b in zip(top, bot)))
    return g.resize((w, h))

def alpha_fade(size, a0, a1):
    w, h = size
    g = Image.new('L', (1, h))
    for y in range(h):
        t = y / max(h - 1, 1)
        g.putpixel((0, y), int(a0 + (a1 - a0) * t))
    return g.resize((w, h))

made = 0
for large in sorted(glob.glob(os.path.join(IMG, '*-large.jpg'))):
    base = os.path.basename(large)[:-10]          # strip "-large.jpg"
    slab = Image.open(large).convert('RGB')
    slab.thumbnail((int(W * .78), int(H * .60)), Image.LANCZOS)
    sw, sh = slab.size
    x, y = (W - sw) // 2, int(H * .72) - sh

    canvas = vgrad((W, H), (246, 244, 240), (221, 217, 210))
    # floor: slightly deeper tone below slab line
    floor = vgrad((W, H - (y + sh)), (214, 210, 202), (198, 194, 186))
    canvas.paste(floor, (0, y + sh))

    # soft contact shadow
    shadow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(shadow).rectangle([x + 10, y + sh - 4, x + sw - 10, y + sh + 22], fill=115)
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    canvas = Image.composite(Image.new('RGB', (W, H), (78, 72, 64)), canvas, shadow)

    # faint reflection on the floor
    rh = max(int(sh * .20), 8)
    refl = slab.crop((0, sh - rh, sw, sh)).transpose(Image.FLIP_TOP_BOTTOM)
    refl = refl.filter(ImageFilter.GaussianBlur(2))
    canvas.paste(refl, (x, y + sh + 6), alpha_fade((sw, rh), 64, 0))

    # slab + polished edge hint
    canvas.paste(slab, (x, y))
    d = ImageDraw.Draw(canvas, 'RGBA')
    d.rectangle([x, y, x + sw - 1, y + 2], fill=(255, 255, 255, 90))
    d.rectangle([x, y + sh - 2, x + sw - 1, y + sh - 1], fill=(0, 0, 0, 60))

    canvas.save(os.path.join(IMG, base + '-studio.jpg'), quality=88)
    canvas.save(os.path.join(IMG, base + '-studio.webp'), quality=85)
    made += 1
print('studio images written:', made)
