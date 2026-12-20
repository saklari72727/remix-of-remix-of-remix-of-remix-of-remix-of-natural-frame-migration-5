"""Transparent text overlay for videos: two slanted ribbons, Barber black-gold over Beauty rose, crossed hard shadows.
Usage: build_overlay_teks.py FONTS_DIR OUT   (edit LINES to change the words)"""
import sys
from PIL import Image, ImageDraw, ImageFont
S = 2
LINES = ('Nemu pijatan barber', 'seserius ini di Garut')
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

a, b = label(LINES[0], INK, GOLD, ROSE), label(LINES[1], ROSE, WHITE, GOLD)
im = Image.new('RGBA', (max(a.width, b.width) + 260 * S, a.height + b.height + 160 * S), (0, 0, 0, 0))
im.alpha_composite(a, (60 * S, 60 * S)); im.alpha_composite(b, (130 * S, 60 * S + a.height - 22 * S))
im = im.rotate(3, resample=Image.BICUBIC, expand=True); im = im.crop(im.getbbox())
pad = Image.new('RGBA', (im.width + 40 * S, im.height + 40 * S), (0, 0, 0, 0)); pad.alpha_composite(im, (20 * S, 20 * S))
im = pad.resize((pad.width // S, pad.height // S), Image.LANCZOS); im.save(out); print(out, im.size, im.getpixel((2, 2)))
