"""GGS Beauty magazine-style documentation slides, 2160x2880, one PNG per page: the Beauty header and scalloped
footer are copied pixel for pixel from the existing Beauty poster; between them a numbered heading and real salon
photos laid edge to edge like a magazine spread. Same pages as the magazine video (build_video_dokumentasi_majalah.py).
Inputs live outside the repo: the owner's photos (PH, the output of beauty_light.py), the Beauty poster and Google Fonts TTFs."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
BASE, PH, FONTS = '/tmp/edit/src/ggs-beauty-libur-footer-polos.png', '/tmp/edit/bl/', '/tmp/edit/fonts/'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/edit/majalah/'
W, H, K = 2160, 2880, 2160 / 1050
WINE, ROSE, PAPER = (84, 16, 46), (194, 24, 91), (253, 240, 243)
FY0, FR = round(1253.5 * K) + 20, 54          # footer scallop line and radius, as in build_libur_beauty.py
PY0, PY1, G = 880, 2500, 20                   # photo block: under the heading rule, down to under the scallops
PH_H = PY1 - PY0
BIG_L, SM_R = (0, PY0, 1320, PH_H), [(1340, PY0, 820, 800), (1340, PY0 + 820, 820, 800)]
BIG_R, SM_L = (840, PY0, 1320, PH_H), [(0, PY0, 820, 800), (0, PY0 + 820, 820, 800)]
# page: number, title, slug, cells of (photo, box x,y,w,h, focus x 0..1, focus y 0..1, zoom, label or None)
PAGES = [
 ('01', 'Nail', 'nail', [('IMG_5084', BIG_L, .45, .75, 1.05, None), ('FSR1', SM_R[0], .5, .42, 1, None), ('IMG_5082', SM_R[1], .5, .5, 1, None)]),
 ('02', 'Hair', 'hair', [('IMG_5101', (0, PY0, 1100, PH_H), .35, .45, 1, 'Hair Styling'), ('IMG_5080', (1120, PY0, 1040, 800), .5, .62, 1, 'Hair Treatment'),
                         ('IMG_5081', (1120, PY0 + 820, 510, 800), .45, .6, 1, None), ('FSR2', (1650, PY0 + 820, 510, 800), .6, .5, 1, None)]),
 ('03', 'Pedicure & Massage', 'pedicure-massage', [('IMG_5089', (0, PY0, 1070, PH_H), .4, .6, 1, 'Pedicure'), ('IMG_5090', (1090, PY0, 1070, PH_H), .5, .4, 1, 'Massage')]),
 ('04', 'Suasana Salon', 'suasana-salon', [('IMG_5091', BIG_L, .6, .8, 1.05, 'Ruang Tunggu'), ('IMG_5079', (1340, PY0, 820, PH_H), .5, .5, 1, 'Nail')]),
]
def F(name, s, w):
    f = ImageFont.truetype(FONTS + name + '.ttf', s); f.set_variation_by_axes([w] if name.startswith('playfair') else [14, w]); return f
base = Image.open(BASE).convert('RGB'); ys = np.arange(H, dtype=np.float32)
# footer mask and its soft shadow, once
S = 2; pm = Image.new('L', (W * S, H * S), 0); pd = ImageDraw.Draw(pm); pd.rectangle((0, FY0 * S, W * S, H * S), fill=255)
for x in range(-FR, W + 2 * FR, 2 * FR): pd.ellipse(((x - FR) * S, (FY0 - FR) * S, (x + FR) * S, (FY0 + FR) * S), fill=255)
pm = pm.resize((W, H), Image.LANCZOS); sh = Image.new('L', (W, H), 0); sh.paste(pm, (0, -10)); sh = sh.filter(ImageFilter.GaussianBlur(30)).point(lambda v: v * .35)
mix = np.clip((ys - 460) / 40, 0, 1)[:, None, None]      # BASE header rows above, plain paper below
top = Image.fromarray((np.asarray(base, np.float32) * (1 - mix) + np.array(PAPER, np.float32) * mix).astype(np.uint8))
for num, title, slug, cells in PAGES:
    img = top.copy(); d = ImageDraw.Draw(img); d.rectangle((0, 520, W, H), fill=PAPER)
    for ph, (x, y, w, h), fx, fy, z, _ in cells:
        p = Image.open(PH + ph + '.png').convert('RGB'); k = max(w / p.width, h / p.height) * z
        p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
        ox, oy = round((p.width - w) * fx), round((p.height - h) * fy)
        p = p.crop((ox, oy, ox + w, oy + h)).filter(ImageFilter.UnsharpMask(2, 60, 2))
        img.paste(p, (x, y))
    img.paste(Image.new('RGB', (W, H), (90, 20, 50)), (0, 0), sh); img.paste(base, (0, 0), pm); d = ImageDraw.Draw(img)
    nf = F('playfair-italic', 192, 500); nw = d.textlength(num, font=nf); s = 148
    while d.textlength(title, font=F('playfair', s, 700)) > W - 96 - nw - 56 - 420: s -= 4
    d.text((96, 744), num, font=nf, fill=ROSE, anchor='lm'); d.text((96 + nw + 56, 744), title, font=F('playfair', s, 700), fill=WINE, anchor='lm')
    d.text((W - 96, 760), f'{num}  /  0{len(PAGES)}', font=F('dmsans', 52, 700), fill=ROSE, anchor='rm')
    d.rectangle((96, 848, W - 96, 852), fill=WINE)
    lf = F('dmsans', 44, 700)
    for _, (x, y, w, h), _, _, _, label in cells:
        if not label: continue
        t = ' '.join(label.upper()); tw = d.textlength(t, font=lf); cx = x + w / 2
        cy = min(y + h - 96, FY0 - FR - 100)
        d.rounded_rectangle((cx - tw / 2 - 44, cy - 48, cx + tw / 2 + 44, cy + 48), radius=48, fill=PAPER); d.text((cx, cy), t, font=lf, fill=ROSE, anchor='mm')
    img.save(f'{OUT}ggs-beauty-majalah-{num}-{slug}.png', optimize=True)
