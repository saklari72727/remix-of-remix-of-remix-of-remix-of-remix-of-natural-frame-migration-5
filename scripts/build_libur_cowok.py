"""GGS Cowok "Hari Ini Libur" poster, 2160x2880, in the real GGS Cowok frame:
logo top-left, "Barber Shop" wordmark top-right, gold footer ribbon with IG / Book Now / WA.
Frame geometry is measured from an Instagram screenshot of a finished GGS Cowok post (ref),
the logo is the owner's own logo file."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, glob, os, sys

UP = '/mnt/user-uploads/projects/39302b1a-c16c-4bde-ade7-3fe8615226fc/'
REF, LOGO = UP + 'IMG_6053.png', UP + '743B49BD-A609-415A-AF2E-C0CCC8CBB0CA.png'
FONTS, G = '/tmp/ggsrepo/public/fonts/', '/tmp/gen/'
W, H, CX = 2160, 2880, 1080
K = W / 1050                                   # ref poster is 1050x1400 inside the screenshot
INK, GOLD, PAPER, GREY = (22, 23, 22), (160, 121, 40), (240, 240, 236), (98, 100, 96)

def F(pat, s):
    fs = sorted(glob.glob(FONTS + pat + '*.woff2'), key=os.path.getsize)
    return ImageFont.truetype(fs[-1], s)

def crisp(mask, size):
    """Upscale a soft alpha mask and re-sharpen its edge so lettering stays clean."""
    m = mask.resize((size[0] * 2, size[1] * 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.6))
    a = np.asarray(m, dtype=np.float32) / 255
    a = 1 / (1 + np.exp(-(a - .5) * 14))
    return Image.fromarray((a * 255).astype(np.uint8)).resize(size, Image.LANCZOS)

ref = Image.open(REF).convert('RGB').crop((295, 281, 1345, 1681))
ra = np.asarray(ref, dtype=np.float32)
img = Image.new('RGB', (W, H), PAPER)

# --- background: barbershop photo under a paper veil (same recipe as the GGS Cowok contact slide) ---
ph = Image.open(G + 'ggs-men-contact-barber.jpg').convert('RGB')
top = round(.10 * W); k = max(W / ph.width, (H - top) / ph.height)
ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
ox = (ph.width - W) // 2; ph = ph.crop((ox, 0, ox + W, H - top))
ys = np.arange(H, dtype=np.float32)
fade = np.clip((ys - top) / (.04 * W), 0, 1)                                   # photo fades in below the header
veil = np.interp(ys / H, [0, .34, .48, .62, 1], [.94, .94, .62, 0, 0])         # paper veil keeps the title readable
alpha = fade * (1 - veil)
pa = np.zeros((H, W, 3), np.float32); pa[top:] = np.asarray(ph, np.float32)
out_bg = np.array(PAPER, np.float32) * (1 - alpha)[:, None, None] + pa * alpha[:, None, None]
dark = np.interp(ys / H, [0, .66, .86, 1], [0, 0, .5, .62])[:, None, None]     # deepen the bottom for the date plaque
img = Image.fromarray((out_bg * (1 - dark) + np.array(INK, np.float32) * dark).astype(np.uint8))

# --- gold footer ribbon -------------------------------------------------------
row = ra[1393].copy()                          # clean row under the pills
row[978:] = row[978]                         # past the ribbon edge the row is paper: hold the gold
row[:525] = row[525:1050][::-1]                # left side is hidden by Instagram UI: mirror the right
strip = Image.fromarray(row[None].astype(np.uint8)).resize((W, 1), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
grad = strip.resize((W, H), Image.BILINEAR)
S = 2
pm = Image.new('L', (W * S, (H + 400) * S), 0)
tr, br = (947.5 * K, 1253.5 * K), (990 * K + 400 * .29, H + 400)
pts = [(W - tr[0], tr[1]), tr, br, (W - br[0], br[1])]
ImageDraw.Draw(pm).polygon([(x * S, y * S) for x, y in pts], fill=255)
pm = pm.filter(ImageFilter.GaussianBlur(34 * S)).point(lambda v: 255 if v > 127 else 0)  # rounds the top corners
pm = pm.resize((W, H + 400), Image.LANCZOS).crop((0, 0, W, H))
img.paste(grad, (0, 0), pm)

d = ImageDraw.Draw(img)
rf = lambda s: ImageFont.truetype(G + 'righteous.ttf', s)
def pill(x0, x1, text, tw):
    y0, y1 = round(1296 * K), round(1357 * K)
    d.rounded_rectangle((round(x0 * K), y0, round(x1 * K), y1), radius=(y1 - y0) // 2, fill=(10, 10, 10))
    s = 40
    while d.textlength(text, font=rf(s + 1)) <= tw * K: s += 1
    d.text(((x0 + x1) / 2 * K, (y0 + y1) / 2), text, font=rf(s), fill=(232, 176, 70), anchor='mm')
pill(150, 430, '@hairstudio.ggs.grt', 229)
pill(651, 911, '0813-3335-9200', 207)

# "Book Now!" lettering, lifted from the ref
bx = (474, 1280, 604, 1372)
c = ra[bx[1]:bx[3], bx[0]:bx[2]].mean(2)
bg = np.percentile(c, 97)
bm = Image.fromarray((np.clip((bg - c) / (bg - 25), 0, 1) * 255).astype(np.uint8))
size = (round((bx[2] - bx[0]) * K), round((bx[3] - bx[1]) * K))
img.paste(Image.new('RGB', size, (14, 14, 14)), (round(bx[0] * K), round(bx[1] * K)), crisp(bm, size))

# --- header: logo left, "Barber Shop" wordmark right ---------------------------
lg = Image.open(LOGO).convert('L').point(lambda v: max(0, min(255, round((215 - v) * 255 / 175))))  # drop JPEG haze
lg = lg.crop(lg.point(lambda v: 255 if v > 60 else 0).getbbox())
lh = round((262 - 47 + 1) * K); lw = round(lg.width * lh / lg.height)
lcx = (74 + 228) / 2 * K
img.paste(Image.new('RGB', (lw, lh), (8, 8, 8)), (round(lcx - lw / 2), round(47 * K)), lg.resize((lw, lh), Image.LANCZOS))

wx = (826, 106, 974, 198)
c = ra[wx[1]:wx[3], wx[0]:wx[2]].mean(2)
wm = Image.fromarray((np.clip((236 - c) / 200, 0, 1) * 255).astype(np.uint8))
size = (round((wx[2] - wx[0]) * K), round((wx[3] - wx[1]) * K))
wmc = crisp(wm, size); pos = (round(wx[0] * K), round(wx[1] * K))
sh = Image.new('L', (W, H), 0); sh.paste(wmc, (pos[0] + 6, pos[1] + 10)); sh = sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * .28)
img.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), sh)
img.paste(Image.new('RGB', size, (8, 8, 8)), pos, wmc)

# --- content ------------------------------------------------------------------
GL = (228, 189, 97)
d = ImageDraw.Draw(img)
kf = F('dm-sans-700-normal', 46); kt = 'P E N G U M U M A N'; kw = d.textlength(kt, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 598, CX + kw / 2 + 62, 694), radius=48, fill=INK)
d.text((CX, 646), kt, font=kf, fill=GL, anchor='mm')
d.text((CX, 836), 'Hari Ini', font=F('poppins-700-normal', 170), fill=INK, anchor='mm')
lf = F('poppins-800-normal', 340)
d.text((CX + 7, 1097), 'LIBUR', font=lf, fill=(255, 255, 255), anchor='mm')    # soft paper lift behind the word
d.text((CX, 1090), 'LIBUR', font=lf, fill=GOLD, anchor='mm')
d.line((CX - 420, 1292, CX - 60, 1292), fill=GOLD, width=6); d.line((CX + 60, 1292, CX + 420, 1292), fill=GOLD, width=6)
d.regular_polygon((CX, 1292, 22), 4, rotation=45, fill=GOLD)
d.text((CX, 1372), 'Mohon maaf, hari ini kami tutup dulu', font=F('dm-sans-600-normal', 64), fill=INK, anchor='mm')

# date plaque over the photo
px0, py0, px1, py1 = 330, 2130, 1830, 2460
shd = Image.new('L', (W, H), 0)
ImageDraw.Draw(shd).rounded_rectangle((px0, py0 + 24, px1, py1 + 24), radius=70, fill=150)
img.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), shd.filter(ImageFilter.GaussianBlur(40)))
d = ImageDraw.Draw(img)
d.rounded_rectangle((px0, py0, px1, py1), radius=70, fill=INK, outline=GL, width=6)
d.text((CX, py0 + 100), 'B E S O K   B U K A   K E M B A L I', font=F('dm-sans-700-normal', 46), fill=GL, anchor='mm')
d.text((CX, py0 + 216), 'Sabtu, 12 Desember 2026', font=F('poppins-700-normal', 98), fill=(255, 255, 255), anchor='mm')

out = sys.argv[1] if len(sys.argv) > 1 else G + 'men81.png'
img.save(out, optimize=True); img.resize((900, 1200), Image.LANCZOS).save(G + 'men81p.png')
img.crop((0, 0, W, 620)).resize((1080, 310), Image.LANCZOS).save(G + 'z1.png')
img.crop((0, 2520, W, H)).resize((1080, 180), Image.LANCZOS).save(G + 'z2.png')
