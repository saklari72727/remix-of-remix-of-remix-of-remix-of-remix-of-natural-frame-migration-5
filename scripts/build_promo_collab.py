"""GGS Beauty x GGS Cowok weekend promo poster, 2160x2880: Beauty all treatment 50% off, Barber haircuts 20% and the rest 50%, 12-13 Desember 2026.
Uses the shared collab frame from build_libur_collab.py (everything above its "# --- content" marker)."""
import os, sys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps
PHOTO_TOP, VEIL, VEIL_A = 0, [0, .55, .59, .625, 1], [.86, .86, .55, 0, 0]   # full-bleed background, faded behind the offer text
SRC = '/tmp/ggsrepo/src/assets/'
W, H = 2160, 2880

def model(name, k, cx, top, flip=False, tint=None):
    """One hair model as a full-height layer: the sharp photo scaled by k with its top edge at `top` and centre at cx,
    feathered into a heavy blur of itself so its studio backdrop carries on to every edge of the poster."""
    ph = Image.open(os.path.join(SRC, name)).convert('RGB')
    if flip: ph = ImageOps.mirror(ph)
    if tint: ph = ImageChops.multiply(ph, Image.new('RGB', ph.size, tint))
    ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
    x0 = cx - ph.width // 2
    cv = ph.crop((0, 0, ph.width, 40)).resize((W, H)).filter(ImageFilter.GaussianBlur(60))   # backdrop colour from the photo's top strip
    m = Image.new('L', ph.size, 0); f = 150
    ImageDraw.Draw(m).rectangle((f, f, ph.width - f, ph.height), fill=255)
    cv.paste(ph, (x0, top), m.filter(ImageFilter.GaussianBlur(f / 2)))
    return cv
# slides that reuse this background may bring their own pair of photos (LEFT, RIGHT: arguments for model())
woman = model(**globals().get('LEFT', dict(name='ggs-hair-card-wolfcut.jpg', k=1.3, cx=520, top=1470)))
man = model(**globals().get('RIGHT', dict(name='ggs-men-pompadour.jpg', k=1.16, cx=1670, top=1440, flip=True, tint=(255, 240, 232))))     # warmed so the grey backdrop sits with the pink
xs = np.clip((np.arange(W, dtype=np.float32) - 930) / 380, 0, 1); xs = xs * xs * (3 - 2 * xs)   # wide soft blend, no seam
mix = Image.fromarray(np.repeat((xs * 255).astype(np.uint8)[None], H, 0))
BG = '/tmp/gen/promo_bg.png'; Image.composite(man, woman, mix).save(BG)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_libur_collab.py')).read().split('# --- content')[0])

# --- offer (build_syarat_promo.py reuses everything above: same background and frame)
def tracked(t): return ' '.join(t.replace(' ', '  '))
kf = F('dm-sans-700-normal', 46); kt = tracked('SPESIAL WEEKEND'); kw = d.textlength(kt, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 598, CX + kw / 2 + 62, 694), radius=48, fill=INK)
d.text((CX, 646), kt, font=kf, fill=BLUSH, anchor='mm')
d.text((CX, 826), 'Sabtu & Minggu', font=F('playfair-display-500-italic', 160), fill=WINE, anchor='mm')
df = F('dm-sans-700-normal', 78); dt = tracked('DISKON'); dw = d.textlength(dt, font=df)
d.text((CX, 992), dt, font=df, fill=INK, anchor='mm')
d.line((CX - dw / 2 - 330, 992, CX - dw / 2 - 50, 992), fill=ROSE, width=6); d.line((CX + dw / 2 + 50, 992, CX + dw / 2 + 330, 992), fill=GOLD, width=6)
lf = F('playfair-display-700-normal', 450); lw = d.textlength('50%', font=lf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((CX, 1236), '50%', font=lf, fill=255, anchor='mm')
shadow(img, tl, (8, 12), 10, .18)
img.paste(hgrad([ROSE, (190, 70, 70), GOLD], [0, .5, 1], CX - lw / 2, CX + lw / 2), (0, 0), tl)
d = ImageDraw.Draw(img)
# who gets what: Beauty 50% on everything, Barber 20% on haircuts and 50% on the rest
pf = F('dm-sans-700-normal', 52)
for y0, t, bg, fg in ((1492, 'BEAUTY   ·   ALL TREATMENT 50%', ROSE, (255, 255, 255)),
                      (1610, 'BARBER   ·   POTONG RAMBUT 20%   ·   LAINNYA 50%', INK, GL)):
    w = d.textlength(t, font=pf)
    pm_ = Image.new('L', (W, H), 0); ImageDraw.Draw(pm_).rounded_rectangle((CX - w / 2 - 64, y0, CX + w / 2 + 64, y0 + 100), radius=50, fill=255)
    shadow(img, pm_, (0, 8), 12, .25)
    img.paste(Image.new('RGB', (W, H), bg), (0, 0), pm_)
    d = ImageDraw.Draw(img); d.text((CX, y0 + 50), t, font=pf, fill=fg, anchor='mm')
d.text((CX, 1784), 'dari harga normal', font=F('playfair-display-500-italic', 76), fill=WINE, anchor='mm')

# date plaque with the "book before it's full" tag riding its top edge
px0, py0, px1, py1 = 380, 2236, 1780, 2452
pl = Image.new('L', (W, H), 0); ImageDraw.Draw(pl).rounded_rectangle((px0, py0, px1, py1), radius=70, fill=255)
shadow(img, pl, (0, 22), 38, .45)
ring = Image.new('L', (W, H), 0); ImageDraw.Draw(ring).rounded_rectangle((px0, py0, px1, py1), radius=70, outline=255, width=7)
d = ImageDraw.Draw(img); d.rounded_rectangle((px0, py0, px1, py1), radius=70, fill=(255, 250, 246))
img.paste(hgrad([(226, 110, 160), (214, 168, 74)], [0, 1], px0, px1), (0, 0), ring)
d = ImageDraw.Draw(img)
d.text((CX, py0 + 128), '12 – 13 Desember 2026', font=F('playfair-display-600-normal', 104), fill=INK, anchor='mm')
tf = F('dm-sans-700-normal', 44); tt = tracked('BOOKING SEBELUM PENUH'); tw = d.textlength(tt, font=tf)
tm = Image.new('L', (W, H), 0); ImageDraw.Draw(tm).rounded_rectangle((CX - tw / 2 - 60, py0 - 52, CX + tw / 2 + 60, py0 + 44), radius=48, fill=255)
shadow(img, tm, (0, 8), 12, .3)
img.paste(Image.new('RGB', (W, H), ROSE), (0, 0), tm)
d = ImageDraw.Draw(img); d.text((CX, py0 - 4), tt, font=tf, fill=(255, 255, 255), anchor='mm')

out = sys.argv[1] if len(sys.argv) > 1 else G + 'promo.png'
img.save(out, optimize=True); img.resize((900, 1200), Image.LANCZOS).save(G + 'promop.png')
