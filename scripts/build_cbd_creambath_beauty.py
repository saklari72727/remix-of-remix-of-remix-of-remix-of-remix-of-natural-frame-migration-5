"""GGS Beauty "CBD Hair Mask & Creambath" promo slide, 2160x2880: the full-frame Beauty identity
(logo, keylined wordmark, scalloped footer, no braid) from build_nail_beauty.py above its
`# --- pages` marker, over the owner's design photo with its baked-in text removed, and every
text, pill, checklist and the price plaque (no quote and no spark lines: the owner found them crowded) redrawn here at full size, laid out above the footer.
Environment: as build_nail_beauty.py, plus CBD_PHOTO (clean photo, enlarged by perbesar_foto.py)
and CBD_FONTS (Montserrat.ttf, Montserrat-Italic.ttf, Nunito.ttf variable fonts). Output directory is argv[1]."""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_nail_beauty.py')).read()
exec(src.split('# --- pages')[0])

TITLE = 'CBD'
PILL = 'Hair Mask & Creambath'
TAGLINE = 'Rambut Sehat, Lembut & Berkilau'
BENEFITS = ('Manfaat:', ['Menutrisi rambut', 'Melembutkan rambut', 'Melindungi rambut', 'Mengurangi rambut rusak'])
PRICE = ('Creambath', 'Start', '80.000')
TEAL, TEAL_DEEP, CREAM, WHITE, DARK = (20, 150, 138), (8, 122, 112), (253, 245, 228), (255, 255, 255), (52, 44, 40)
TF = os.environ.get('CBD_FONTS', '/tmp/cbd/fonts/')
PHOTO = os.environ.get('CBD_PHOTO', '/tmp/cbd/photo-x3.png')
Q = 2  # everything is drawn at twice the size and reduced once
CX = W // 2
DY = 170  # price plaque offset: open space between the blocks, no quote, no spark lines

def font(name, size, weight):
    f = ImageFont.truetype(TF + name, size * Q); f.set_variation_by_axes([weight]); return f

def q(*v):
    return tuple(x * Q for x in v)

def stamp(img, layer, angle=0, strength=.26):
    """Reduce a 2x layer once and set it on the photo with one soft, warm shadow."""
    if angle: layer = layer.rotate(angle, Image.BICUBIC, center=(CX * Q, (2180 + DY) * Q))
    layer = layer.resize((W, H), Image.LANCZOS)
    sh = Image.new('RGBA', layer.size, (60, 28, 12, 255))
    sh.putalpha(layer.getchannel('A').filter(ImageFilter.GaussianBlur(12)).point(lambda v: v * strength))
    img.paste(sh, (0, 8), sh)
    img.paste(layer, (0, 0), layer)

def swoosh(d, x0, x1, y, rise, thick, fill):
    """A tapered hand-drawn underline."""
    n = 60
    top, bot = [], []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        yy = y - rise * 4 * t * (1 - t) - rise * .5 * t
        w = thick * (.25 + .75 * (4 * t * (1 - t)) ** .6) / 2
        top.append((x * Q, (yy - w) * Q)); bot.append((x * Q, (yy + w) * Q))
    d.polygon(top + bot[::-1], fill=fill)

img = ImageOps.fit(Image.open(PHOTO).convert('RGB'), (W, H), Image.LANCZOS, centering=(.5, .5))
y_, cb, cr = img.convert('YCbCr').split()
img = Image.merge('YCbCr', (y_.filter(ImageFilter.UnsharpMask(radius=.9, percent=70, threshold=2)), cb, cr)).convert('RGB')

# --- title, pill, tagline, benefits, quote
L = Image.new('RGBA', (W * Q, H * Q), (0, 0, 0, 0))
d = ImageDraw.Draw(L)
d.text(q(CX, 1250), TITLE, font=font('Montserrat.ttf', 285, 800), fill=WHITE, anchor='ms')
pf = font('Montserrat.ttf', 94, 700)
pw = d.textlength(PILL, font=pf) / Q + 150
d.rounded_rectangle(q(CX - pw / 2, 1286, CX + pw / 2, 1412), radius=63 * Q, fill=TEAL + (255,), outline=WHITE + (255,), width=4 * Q)
d.text(q(CX, 1348), PILL, font=pf, fill=WHITE, anchor='mm')
tf = font('Montserrat-Italic.ttf', 76, 600)
d.text(q(CX, 1472), TAGLINE, font=tf, fill=WHITE, anchor='mm')
swoosh(d, 860, 1420, 1538, 9, 9, WHITE + (255,))

BX0, BX1, BY0, BY1 = 540, 1620, 1690, 2100
d.rounded_rectangle(q(BX0, BY0, BX1, BY1), radius=64 * Q, fill=CREAM + (255,))
mf = font('Montserrat-Italic.ttf', 72, 700)
mw = d.textlength(BENEFITS[0], font=mf) / Q + 110
d.rounded_rectangle(q(CX - mw / 2, BY0 - 56, CX + mw / 2, BY0 + 50), radius=53 * Q, fill=TEAL + (255,))
d.text(q(CX, BY0 - 4), BENEFITS[0], font=mf, fill=WHITE, anchor='mm')
bf = font('Nunito.ttf', 62, 600)
for i, t in enumerate(BENEFITS[1]):
    y = BY0 + 118 + i * 84
    d.ellipse(q(662 - 27, y - 27, 662 + 27, y + 27), fill=TEAL + (255,))
    d.line([q(662 - 13, y + 1), q(662 - 4, y + 11), q(662 + 14, y - 10)], fill=WHITE, width=7 * Q, joint='curve')
    d.text(q(726, y - 2), t, font=bf, fill=DARK, anchor='lm')

stamp(img, L)

# --- price plaque, tilted a touch like a sticker
P = Image.new('RGBA', (W * Q, H * Q), (0, 0, 0, 0))
d = ImageDraw.Draw(P)
d.rounded_rectangle(q(610, 2004 + DY, 1550, 2160 + DY), radius=76 * Q, fill=CREAM + (255,))
d.rounded_rectangle(q(350, 2100 + DY, 1810, 2326 + DY), radius=100 * Q, fill=CREAM + (255,))
d.text(q(CX, 2062 + DY), PRICE[0], font=font('Montserrat-Italic.ttf', 112, 800), fill=TEAL_DEEP, anchor='mm')
sf, nf = font('Montserrat-Italic.ttf', 96, 800), font('Montserrat-Italic.ttf', 176, 900)
sw, nw = d.textlength(PRICE[1], font=sf) / Q, d.textlength(PRICE[2], font=nf) / Q
x0 = CX - (sw + 50 + nw) / 2
d.text(q(x0, 2272 + DY), PRICE[1], font=sf, fill=TEAL_DEEP, anchor='ls')
d.text(q(x0 + sw + 50, 2272 + DY), PRICE[2], font=nf, fill=TEAL_DEEP, anchor='ls')
swoosh(d, x0 + sw + 150, x0 + sw + 50 + nw - 60, 2300 + DY, 5, 8, TEAL_DEEP + (255,))
stamp(img, P, angle=1.5)

img.paste(logo, LOGO_BOX, logo)
img.paste(word_keyline, WORD_POS, word_keyline)
img.paste(word_big, WORD_POS, word_big)
img.paste(base, (0, 0), pm)
out = f'{OUT}ggs-beauty-cbd-hair-mask-creambath.png'
img.save(out, optimize=True)
img.resize((900, 1200), Image.LANCZOS).save(f'{OUT}preview-cbd-creambath.png')
print(out, img.size)
