"""Transparent text overlay for videos: two slanted ribbons, Barber black-gold over Beauty rose, crossed hard shadows.
Usage: build_overlay_teks.py FONTS_DIR OUT   (env TEKS="line one|line two|..." replaces LINES; ribbons alternate per line;
env SISI=kiri|kanan makes untilted tabs flush with that frame edge, to be placed at x=0 / the right edge of the video)"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
S = 2
LINES = tuple(os.environ['TEKS'].split('|')) if os.environ.get('TEKS') else ('Nemu pijatan barber', 'seserius ini di Garut')
ROSE, GOLD, INK, WHITE = (194, 24, 91), (232, 176, 70), (22, 23, 22), (255, 255, 255)
fonts, out = sys.argv[1:3]
f = ImageFont.truetype(fonts + '/dmsans.ttf', 104 * S); f.set_variation_by_axes([14, 800])
tmp = ImageDraw.Draw(Image.new('L', (1, 1)))

def label(text, fill, ink, shadow, h=170, pad=60, skew=34, off=14):
    w = int(tmp.textlength(text, font=f) + 2 * pad * S + skew * S); hh, o, k = h * S, off * S, skew * S
    im = Image.new('RGBA', (w + o + 8, hh + o + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    poly = lambda dx, dy: [(k + dx, dy), (w + dx, dy), (w - k + dx, hh + dy), (dx, hh + dy)]
    d.polygon(poly(o, o), fill=shadow); d.polygon(poly(0, 0), fill=fill)
    d.text((w / 2, hh / 2 - 4 * S), text, font=f, fill=ink, anchor='mm'); return im

SISI = os.environ.get('SISI')     # 'kiri' / 'kanan': ribbons cut flush against that frame edge, no tilt

def tab(text, fill, ink, shadow, h=170, pad=64, skew=46, off=14):
    """Ribbon whose flush end is square and bleeds off the frame edge; only the free end is slanted."""
    w = int(tmp.textlength(text, font=f) + 2 * pad * S + skew * S); hh, o, k = h * S, off * S, skew * S
    im = Image.new('RGBA', (w + o, hh + o), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, o), (w + o, o), (w - k + o, hh + o), (0, hh + o)], fill=shadow)
    d.polygon([(0, 0), (w, 0), (w - k, hh), (0, hh)], fill=fill)
    if SISI == 'kanan': im = im.transpose(Image.FLIP_LEFT_RIGHT)
    d = ImageDraw.Draw(im); y = hh / 2 - 4 * S
    if SISI == 'kanan': d.text((im.width - pad * S, y), text, font=f, fill=ink, anchor='rm')
    else: d.text((pad * S, y), text, font=f, fill=ink, anchor='lm')
    return im

if SISI:
    assert SISI in ('kiri', 'kanan'), SISI
    labs = [tab(t, INK, GOLD, ROSE) if n % 2 == 0 else tab(t, ROSE, WHITE, GOLD) for n, t in enumerate(LINES)]
    gap = 10 * S
    im = Image.new('RGBA', (max(l.width for l in labs), sum(l.height for l in labs) + gap * (len(labs) - 1) + 40 * S), (0, 0, 0, 0))
    y = 20 * S
    for l in labs:
        im.alpha_composite(l, (im.width - l.width if SISI == 'kanan' else 0, y)); y += l.height + gap
    im = im.resize((im.width // S, im.height // S), Image.LANCZOS)
    edge = 0 if SISI == 'kiri' else im.width - 1          # the flush column must be solid behind every ribbon
    assert sum(im.getpixel((edge, yy))[3] == 255 for yy in range(im.height)) >= 170 * len(labs) - 6, 'edge not flush'
    im.save(out); print(out, im.size); sys.exit()
labs = [label(t, INK, GOLD, ROSE) if n % 2 == 0 else label(t, ROSE, WHITE, GOLD) for n, t in enumerate(LINES)]
im = Image.new('RGBA', (max(l.width for l in labs) + (120 + 70 * len(labs)) * S, sum(l.height for l in labs) + 160 * S), (0, 0, 0, 0))
y = 60 * S
for n, l in enumerate(labs):      # each ribbon steps right and overlaps the one above
    im.alpha_composite(l, ((60 + 70 * (n % 2)) * S, y)); y += l.height - 22 * S
im = im.rotate(3, resample=Image.BICUBIC, expand=True); im = im.crop(im.getbbox())
pad = Image.new('RGBA', (im.width + 40 * S, im.height + 40 * S), (0, 0, 0, 0)); pad.alpha_composite(im, (20 * S, 20 * S))
im = pad.resize((pad.width // S, pad.height // S), Image.LANCZOS); im.save(out); print(out, im.size, im.getpixel((2, 2)))
