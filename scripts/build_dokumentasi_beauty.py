"""GGS Beauty "Hari Ini di GGS Beauty" poster, 2160x2880: the established Beauty header (round logo, wordmark)
and scalloped rose footer are copied pixel for pixel from the existing Beauty poster; between them six real
documentation photos sit edge to edge (3 x 2), no decorative frame.
Inputs live outside the repo: the owner's uploads, the existing Beauty poster and Google Fonts TTFs."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys

UP = '/tmp/edit/bl/'                        # photos after scripts/beauty_light.py
BASE = '/tmp/edit/src/ggs-beauty-libur-footer-polos.png'   # header and footer are lifted from here, unchanged
FONTS, G = '/tmp/edit/fonts/', '/tmp/edit/'
W, H, CX = 2160, 2880, 1080
K = W / 1050
WINE, ROSE, PAPER, BLUSH = (84, 16, 46), (194, 24, 91), (253, 240, 243), (255, 214, 226)
TITLE = ('Hari Ini di', 'GGS Beauty')
DATE = 'S A B T U ,   1 2   D E S E M B E R   2 0 2 6'
HEAD = 500                                   # header rows taken from BASE
FY0, FR = round(1253.5 * K) + 20, 54         # footer scallop line and radius, as in build_libur_beauty.py
# (file, label, horizontal focus 0..1, vertical focus 0..1), top row then bottom row
PHOTOS = [
    ('IMG_5084.png', 'Nail', .45, .55), ('IMG_5080.png', 'Hair Treatment', .62, .5), ('IMG_5081.png', 'Hair Styling', .5, .5),
    ('IMG_5089.png', 'Pedicure', .38, .35), ('IMG_5090.png', 'Massage', .58, .1), ('IMG_5091.png', 'Ruang Tunggu', .62, .8),
]
GAP = 8
PT, PB = 430, FY0 + 30                       # photo area: starts under the header fade, ends under the scallops

def F(name, s, wght=None):
    f = ImageFont.truetype(FONTS + name + '.ttf', s)
    if wght:
        try: f.set_variation_by_axes([wght] if name.startswith('playfair') else [14, wght])
        except Exception: pass
    return f

def content(im):
    """Drop the black bars a phone screenshot of a video leaves above and below."""
    a = np.asarray(im.convert('L'), np.float32).mean(1)
    rows = np.where(a > 12)[0]
    return im.crop((0, int(rows[0]) + 2, im.width, int(rows[-1]) - 1))

base = Image.open(BASE).convert('RGB')
img = Image.new('RGB', (W, H), PAPER)
cw, ch = (W - 2 * GAP) / 3, (PB - PT - GAP) / 2
cells = []
for i, (f, label, fx, fy) in enumerate(PHOTOS):
    c, r = i % 3, i // 3
    x0, y0 = round(c * (cw + GAP)), round(PT + r * (ch + GAP))
    x1, y1 = (W if c == 2 else round(c * (cw + GAP) + cw)), (PB if r == 1 else round(PT + ch))
    w, h = x1 - x0, y1 - y0
    ph = content(Image.open(UP + f).convert('RGB'))
    k = max(w / ph.width, h / ph.height)
    ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
    ox = round((ph.width - w) * fx); oy = round((ph.height - h) * fy)
    ph = ph.crop((ox, oy, ox + w, oy + h)).filter(ImageFilter.UnsharpMask(2, 60, 2))
    img.paste(ph, (x0, y0)); cells.append((x0, y0, x1, y1, label))

# --- header from BASE, melting into the photos through a blush veil (as on the existing poster) ---
ys = np.arange(H, dtype=np.float32)
veil = np.interp(ys, [0, HEAD, 800, 960], [1, 1, .9, 0])[:, None, None]
mix = np.clip((ys - (HEAD - 40)) / 40, 0, 1)[:, None, None]          # BASE rows above, plain paper below
top = np.asarray(base, np.float32) * (1 - mix) + np.array(PAPER, np.float32) * mix
img = Image.fromarray((np.asarray(img, np.float32) * (1 - veil) + top * veil).astype(np.uint8))

# --- footer from BASE: same scalloped rose ribbon, pills and Book Now lettering ---
S = 2
pm = Image.new('L', (W * S, H * S), 0); pd = ImageDraw.Draw(pm)
pd.rectangle((0, FY0 * S, W * S, H * S), fill=255)
for x in range(-FR, W + 2 * FR, 2 * FR):
    pd.ellipse(((x - FR) * S, (FY0 - FR) * S, (x + FR) * S, (FY0 + FR) * S), fill=255)
pm = pm.resize((W, H), Image.LANCZOS)
sh = Image.new('L', (W, H), 0); sh.paste(pm, (0, -10))
img.paste(Image.new('RGB', (W, H), (90, 20, 50)), (0, 0), sh.filter(ImageFilter.GaussianBlur(30)).point(lambda v: v * .35))
img.paste(base, (0, 0), pm)
d = ImageDraw.Draw(img)

# --- title on the veil ---
d.text((CX, 585), TITLE[0], font=F('playfair-italic', 108, 500), fill=WINE, anchor='mm')
d.text((CX, 735), TITLE[1], font=F('playfair', 190, 700), fill=ROSE, anchor='mm')

# --- date pill on the seam ---
df = F('dmsans', 44, 700); dw = d.textlength(DATE, font=df); py = round(PT + ch) + GAP // 2
d.rounded_rectangle((CX - dw / 2 - 70, py - 58, CX + dw / 2 + 70, py + 58), radius=58, fill=WINE, outline=(243, 166, 196), width=4)
d.text((CX, py), DATE, font=df, fill=BLUSH, anchor='mm')

# --- one small label per photo ---
lf = F('dmsans', 40, 700)
for x0, y0, x1, y1, label in cells:
    t = '  '.join(label.upper()); tw = d.textlength(t, font=lf)
    cy = y1 - 150 if y0 == PT else FY0 - FR - 100
    bx = (x0 + x1) / 2
    d.rounded_rectangle((bx - tw / 2 - 36, cy - 42, bx + tw / 2 + 36, cy + 42), radius=42, fill=PAPER)
    d.text((bx, cy), t, font=lf, fill=ROSE, anchor='mm')

out = sys.argv[1] if len(sys.argv) > 1 else G + 'ggs-beauty-dokumentasi-header-footer.png'
img.save(out, optimize=True); img.resize((900, 1200), Image.LANCZOS).save(G + 'dok-preview.png')
