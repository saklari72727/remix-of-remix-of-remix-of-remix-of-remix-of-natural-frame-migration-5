"""GGS Beauty "Hari Ini Libur" poster, 2160x2880, with the GGS Beauty identity frame:
round logo top-left, "Beauty / Salon & Spa" wordmark top-right, rose footer ribbon with IG / Book Now / WA.
Same geometry as the GGS Cowok frame (scripts/build_libur_cowok.py) so both brands read as one family."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, glob, os, sys

# Logo and "Book Now!" lettering are lifted from the previous build of this poster (same geometry);
# fetch it from the old asset URL when rebuilding on a fresh machine.
BASE = '/tmp/cur/ggs-beauty-libur-kepang-bawah.png'
PHOTO = '/tmp/ggsrepo/scripts/ggs-feed/libur81-inputs/pinterest-ai.png'
FONTS, G = '/tmp/ggsrepo/public/fonts/', '/tmp/gen/'
W, H, CX = 2160, 2880, 1080
K = W / 1050
WINE, ROSE, SOFT, PAPER, BLUSH = (84, 16, 46), (194, 24, 91), (154, 90, 115), (253, 240, 243), (255, 214, 226)

def F(pat, s):
    fs = sorted(glob.glob(FONTS + pat + '*.woff2'), key=os.path.getsize)
    return ImageFont.truetype(fs[-1], s)

def crisp(mask, size):
    m = mask.resize((size[0] * 2, size[1] * 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.6))
    a = np.asarray(m, dtype=np.float32) / 255
    a = 1 / (1 + np.exp(-(a - .5) * 14))
    return Image.fromarray((a * 255).astype(np.uint8)).resize(size, Image.LANCZOS)

def shadow(img, mask, pos, blur, strength, color=(90, 20, 50)):
    sh = Image.new('L', img.size, 0); sh.paste(mask, pos)
    sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * strength)
    img.paste(Image.new('RGB', img.size, color), (0, 0), sh)

# --- background: photo under a blush veil ---------------------------------------
ph = Image.open(PHOTO).convert('RGB')
top = round(.10 * W); k = max(W / ph.width, (H - top) / ph.height)
ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
ox = (ph.width - W) // 2; ph = ph.crop((ox, 0, ox + W, H - top))
ys = np.arange(H, dtype=np.float32)
fade = np.clip((ys - top) / (.04 * W), 0, 1)
veil = np.interp(ys / H, [0, .29, .39, .47, 1], [.92, .92, .5, 0, 0])
alpha = fade * (1 - veil)
pa = np.zeros((H, W, 3), np.float32); pa[top:] = np.asarray(ph, np.float32)
img = Image.fromarray((np.array(PAPER, np.float32) * (1 - alpha)[:, None, None] + pa * alpha[:, None, None]).astype(np.uint8))

# --- rose footer ribbon (same shape as GGS Cowok) --------------------------------
t = np.abs(np.arange(W, dtype=np.float32) - CX) / CX
stops = np.array([(255, 232, 239), (247, 170, 198), (214, 72, 128)], np.float32)
row = np.stack([np.interp(t, [0, .55, 1], stops[:, c]) for c in range(3)], 1)
grad = Image.fromarray(np.repeat(row[None], H, 0).astype(np.uint8))
# Beauty's own footer shape: a plain scalloped hem (Cowok keeps the trapezoid)
S = 2; Y0, R = round(1253.5 * K) + 20, 54
pm = Image.new('L', (W * S, H * S), 0); pd = ImageDraw.Draw(pm)
pd.rectangle((0, Y0 * S, W * S, H * S), fill=255)
for x in range(-R, W + 2 * R, 2 * R):
    pd.ellipse(((x - R) * S, (Y0 - R) * S, (x + R) * S, (Y0 + R) * S), fill=255)
pm = pm.resize((W, H), Image.LANCZOS)
shadow(img, pm, (0, -10), 30, .35)
img.paste(grad, (0, 0), pm)


d = ImageDraw.Draw(img)
rf = lambda s: ImageFont.truetype(G + 'righteous.ttf', s)
def pill(x0, x1, text, tw):
    y0, y1 = round(1296 * K), round(1357 * K)
    d.rounded_rectangle((round(x0 * K), y0, round(x1 * K), y1), radius=(y1 - y0) // 2, fill=WINE)
    s = 40
    while d.textlength(text, font=rf(s + 1)) <= tw * K: s += 1
    d.text(((x0 + x1) / 2 * K, (y0 + y1) / 2), text, font=rf(s), fill=BLUSH, anchor='mm')
pill(150, 430, '@ggsbeauty.hair.co', 222)
pill(651, 911, '0823-4277-7723', 207)

base = Image.open(BASE).convert('RGB')
for box in ((975, 2633, 1243, 2823), (100, 100, 560, 570)):   # Book Now lettering, round logo with its shadow
    img.paste(base.crop(box), box[:2])

# --- header: round logo left (above), wordmark right -----------------------------
d = ImageDraw.Draw(img)
wcx = round((826 + 974) / 2 * K)
bs = 60
while d.textlength('Beauty', font=F('yellowtail-400-normal', bs + 2)) <= (974 - 826) * K: bs += 2
BF = F('yellowtail-400-normal', bs)   # same width as the GGS Cowok wordmark
wl = Image.new('L', (W, H), 0); wd = ImageDraw.Draw(wl)
wd.text((wcx, 292), 'Beauty', font=BF, fill=255, anchor='mm')
shadow(img, wl, (5, 9), 12, .25)
img.paste(Image.new('RGB', (W, H), ROSE), (0, 0), wl)
d = ImageDraw.Draw(img)
d.text((wcx, 378), 'S A L O N   &   S P A', font=F('dm-sans-700-normal', 22), fill=WINE, anchor='mm')

# --- content ---------------------------------------------------------------------
kf = F('dm-sans-700-normal', 46); kt = 'P E N G U M U M A N'; kw = d.textlength(kt, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 598, CX + kw / 2 + 62, 694), radius=48, fill=WINE)
d.text((CX, 646), kt, font=kf, fill=BLUSH, anchor='mm')
d.text((CX, 836), 'Hari Ini', font=F('playfair-display-500-italic', 170), fill=WINE, anchor='mm')
d.text((CX, 1075), 'Libur', font=F('playfair-display-700-normal', 340), fill=ROSE, anchor='mm')

px0, py0, px1, py1 = 330, 2130, 1830, 2460
pl = Image.new('L', (W, H), 0); ImageDraw.Draw(pl).rounded_rectangle((px0, py0, px1, py1), radius=70, fill=255)
shadow(img, pl, (0, 22), 38, .4)
d = ImageDraw.Draw(img)
d.rounded_rectangle((px0, py0, px1, py1), radius=70, fill=(255, 246, 249), outline=(243, 166, 196), width=6)
d.text((CX, py0 + 100), 'B E S O K   B U K A   K E M B A L I', font=F('dm-sans-700-normal', 46), fill=ROSE, anchor='mm')
d.text((CX, py0 + 212), 'Sabtu, 12 Desember 2026', font=F('playfair-display-600-normal', 104), fill=WINE, anchor='mm')

out = sys.argv[1] if len(sys.argv) > 1 else G + 'beauty81.png'
img.save(out, optimize=True); img.resize((900, 1200), Image.LANCZOS).save(G + 'beauty81p.png')
img.crop((0, 0, W, 620)).resize((1080, 310), Image.LANCZOS).save(G + 'bz1.png')
