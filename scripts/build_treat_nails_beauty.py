"""GGS Beauty "Treat Your Nails" promo slide, 2160x2880: the full-frame nail identity
(logo, keylined Beauty wordmark, scalloped footer, no braid) from build_nail_beauty.py above its
`# --- pages` marker, over the owner's design photo with its baked-in text removed, and every
text, paper label and the price plaque redrawn here at full size so nothing breaks up in the download.
Environment: as build_nail_beauty.py, plus TREAT_PHOTO (clean photo, enlarged by perbesar_foto.py)
and TREAT_FONTS (Cormorant.ttf, Nunito.ttf, Montserrat.ttf variable fonts). Output directory is argv[1]."""
import os, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_nail_beauty.py')).read()
exec(src.split('# --- pages')[0])

TITLE = ('Treat', 'Your Nails')
SUB = ('Cari nail art yang pas untuk kamu?', 'Percayakan pada ahlinya!')
LABELS = [  # lines, centre, width, height, angle
    (('Hasil Tahan', 'Lama'), (250, 1800), 640, 210, 3),
    (('Trendy Design',), (1800, 1700), 570, 150, -9),
    (('Suasana', 'Relaks'), (1935, 2010), 520, 210, 6),
]
PRICE = ('Promo Mulai', '35.000')
PRICE_AT = (1730, 2305)
BROWN, CREAM, PAPER_TAG = (120, 60, 22), (253, 246, 232), (248, 240, 222)
TF = os.environ.get('TREAT_FONTS', '/tmp/treat/fonts/')
PHOTO = os.environ.get('TREAT_PHOTO', '/tmp/treat/photo-x3.png')
Q = 2  # shapes are drawn at twice the size and reduced once

def font(name, size, weight):
    f = ImageFont.truetype(TF + name, size); f.set_variation_by_axes([weight]); return f

def place(img, layer, centre, angle=0):
    if angle: layer = layer.rotate(angle, Image.BICUBIC, expand=True)
    layer = layer.resize((layer.width // Q, layer.height // Q), Image.LANCZOS)
    pos = (round(centre[0] - layer.width / 2), round(centre[1] - layer.height / 2))
    sh = Image.new('RGBA', layer.size, (70, 35, 15, 255))
    sh.putalpha(layer.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * .22))
    img.paste(sh, (pos[0] + 4, pos[1] + 8), sh)
    img.paste(layer, pos, layer)

def label(lines, w, h):
    rnd = random.Random(sum(map(ord, lines[0])))
    W2, H2 = w * Q, h * Q
    def edge(x, sign):
        return [(x + sign * rnd.randint(0, 26), y) for y in range(0, H2 + 1, 28)]
    pts = edge(30, 1) + edge(W2 - 30, -1)[::-1]
    layer = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.polygon(pts, fill=PAPER_TAG + (255,))
    f = font('Nunito.ttf', 62 * Q, 600)
    step = 72 * Q
    y = H2 / 2 - step * (len(lines) - 1) / 2
    for i, t in enumerate(lines):
        d.text((W2 / 2, y + i * step), t, font=f, fill=BROWN, anchor='mm')
    return layer

def plaque(w=800, h=300, pill_h=92):
    W2, H2, P = w * Q, (h + pill_h // 2) * Q, pill_h * Q
    layer = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    top, r = P // 2, 44 * Q
    def body(inset, **kw):
        a, b, c, e = inset, top + inset, W2 - inset, H2 - inset
        d.rounded_rectangle((a, b, c, e), radius=20 * Q, **kw)
    body(0, fill=CREAM + (255,))
    for cx, cy in ((0, top), (W2, top), (0, H2), (W2, H2)):   # scooped corners
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(0, 0, 0, 0))
    ring = Image.new('RGBA', (W2, H2), (0, 0, 0, 0)); rd = ImageDraw.Draw(ring)
    rd.rounded_rectangle((14 * Q, top + 14 * Q, W2 - 14 * Q, H2 - 14 * Q), radius=14 * Q, outline=BROWN + (255,), width=4 * Q)
    for cx, cy in ((0, top), (W2, top), (0, H2), (W2, H2)):
        rr = r + 14 * Q
        rd.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(0, 0, 0, 0), outline=BROWN + (255,), width=4 * Q)
    ring.putalpha(Image.composite(ring.getchannel('A'), Image.new('L', ring.size, 0), layer.getchannel('A').filter(ImageFilter.MinFilter(2 * (12 * Q) + 1))))
    layer.alpha_composite(ring)
    d = ImageDraw.Draw(layer)
    pf = font('Nunito.ttf', 62 * Q, 600)
    pw = d.textlength(PRICE[0], font=pf) + 120 * Q
    d.rounded_rectangle((W2 / 2 - pw / 2, 0, W2 / 2 + pw / 2, P), radius=P // 2, fill=BROWN + (255,))
    d.text((W2 / 2, P / 2 - 2 * Q), PRICE[0], font=pf, fill=CREAM, anchor='mm')
    d.text((W2 / 2, top + (H2 - top) / 2 + 22 * Q), PRICE[1], font=font('Montserrat.ttf', 176 * Q, 800), fill=BROWN, anchor='mm')
    return layer

img = ImageOps.fit(Image.open(PHOTO).convert('RGB'), (W, H), Image.LANCZOS, centering=(.5, .5))
y_, cb, cr = img.convert('YCbCr').split()
img = Image.merge('YCbCr', (y_.filter(ImageFilter.UnsharpMask(radius=.9, percent=70, threshold=2)), cb, cr)).convert('RGB')

d = ImageDraw.Draw(img)
tf = font('Cormorant.ttf', 400, 500)
d.text((W / 2, 610), TITLE[0], font=tf, fill=BROWN, anchor='ms')
d.text((W / 2, 925), TITLE[1], font=tf, fill=BROWN, anchor='ms')
sf = font('Nunito.ttf', 76, 500)
for i, t in enumerate(SUB):
    d.text((W / 2, 1045 + i * 96), t, font=sf, fill=BROWN, anchor='mm')
for lines, centre, w, h, angle in LABELS:
    place(img, label(lines, w, h), centre, angle)
place(img, plaque(), PRICE_AT)

img.paste(logo, LOGO_BOX, logo)
img.paste(word_keyline, WORD_POS, word_keyline)
img.paste(word_big, WORD_POS, word_big)
img.paste(base, (0, 0), pm)
out = f'{OUT}ggs-beauty-treat-your-nails.png'
img.save(out, optimize=True)
img.resize((900, 1200), Image.LANCZOS).save(f'{OUT}preview-treat-your-nails.png')
print(out, img.size)
