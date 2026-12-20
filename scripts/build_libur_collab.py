"""GGS Beauty x GGS Cowok shared "Hari Ini Libur" poster, 2160x2880, for Instagram collab posts.
Both identities side by side: Beauty logo + scalloped rose footer on the left, Cowok logo + gold ribbon on the right.
Logos and the "Book Now!" lettering are lifted from the two finished brand posters (BEAUTY, COWOK)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, glob, os, sys

BEAUTY, COWOK = '/tmp/cur/ggs-beauty-libur-kepang-bawah.png', '/tmp/cur/cowok.png'
REPO = '/tmp/ggsrepo/'
PH_B = globals().get('PH_B', REPO + 'scripts/ggs-feed/libur81-inputs/pinterest-ai.png')      # other collab posters may bring their own photos
PH_C = globals().get('PH_C', REPO + 'src/assets/ggs-men-contact-barber.jpg')
FONTS, G = REPO + 'public/fonts/', '/tmp/gen/'
W, H, CX = 2160, 2880, 1080
WINE, ROSE, BLUSH = (84, 16, 46), (194, 24, 91), (255, 214, 226)
INK, GOLD, GL, PAPER = (22, 23, 22), (160, 121, 40), (232, 176, 70), (250, 242, 238)

def F(pat, s):
    fs = sorted(glob.glob(FONTS + pat + '*.woff2'), key=os.path.getsize)
    return ImageFont.truetype(fs[-1], s)
rf = lambda s: ImageFont.truetype(G + 'righteous.ttf', s)

def shadow(img, mask, pos, blur, strength, color=(40, 15, 25)):
    sh = Image.new('L', img.size, 0); sh.paste(mask, pos)
    sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * strength)
    img.paste(Image.new('RGB', img.size, color), (0, 0), sh)

def hgrad(stops, xs, x0, x1):
    t = np.clip((np.arange(W, dtype=np.float32) - x0) / (x1 - x0), 0, 1)
    st = np.array(stops, np.float32)
    row = np.stack([np.interp(t, xs, st[:, c]) for c in range(3)], 1)
    return Image.fromarray(np.repeat(row[None], H, 0).astype(np.uint8))

bsrc, csrc = Image.open(BEAUTY).convert('RGB'), Image.open(COWOK).convert('RGB')

# --- background: Beauty photo left, barbershop right, diagonal seam -------------------
top = globals().get('PHOTO_TOP', round(.10 * W))      # other collab posters reuse this frame with their own photo start and veil
def half(path):
    ph = Image.open(path).convert('RGB'); hw, hh = W // 2 + 160, H - top
    k = max(hw / ph.width, hh / ph.height)
    ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
    ox = (ph.width - hw) // 2
    return ph.crop((ox, 0, ox + hw, hh))
if globals().get('BG'):                                  # a collab poster may bring one full-bleed background instead of the two halves
    photo = Image.open(BG).convert('RGB').resize((W, H), Image.LANCZOS)
else:
    photo = Image.new('RGB', (W, H), PAPER)
    photo.paste(half(PH_C), (W // 2 - 160, top))
    lm = Image.new('L', (W, H), 0)
    ImageDraw.Draw(lm).polygon([(0, 0), (CX + 130, 0), (CX - 130, H), (0, H)], fill=255)
    lp = Image.new('RGB', (W, H), PAPER); lp.paste(half(PH_B), (0, top))
    photo.paste(lp, (0, 0), lm.filter(ImageFilter.GaussianBlur(2)))
    ImageDraw.Draw(photo).line((CX + 130, 0, CX - 130, H), fill=PAPER, width=10)
ys = np.arange(H, dtype=np.float32)
fade = np.clip((ys - top) / (.04 * W), 0, 1)
veil = np.interp(ys / H, globals().get('VEIL', [0, .36, .49, .60, 1]), globals().get('VEIL_A', [.95, .95, .6, 0, 0]))
alpha = (fade * (1 - veil))[:, None, None]
img = Image.fromarray((np.array(PAPER, np.float32) * (1 - alpha) + np.asarray(photo, np.float32) * alpha).astype(np.uint8))

# --- footer: scalloped rose half (Beauty) + gold ribbon half (Cowok) ------------------
S = 2; Y0, R = 2560, 54
pm = Image.new('L', (W * S, H * S), 0); pd = ImageDraw.Draw(pm)
pd.rectangle((0, Y0 * S, CX * S, H * S), fill=255)
for x in range(-R, CX + R, 2 * R):
    pd.ellipse(((x - R) * S, (Y0 - R) * S, (x + R) * S, (Y0 + R) * S), fill=255)
pd.rectangle((CX * S, 0, W * S, H * S), fill=0)
pm = pm.resize((W, H), Image.LANCZOS)
gm = Image.new('L', (W, H + 400), 0)
ImageDraw.Draw(gm).polygon([(CX - 400, Y0 - 30), (1950, Y0 - 30), (2150, H + 400), (CX - 400, H + 400)], fill=255)
gm = gm.filter(ImageFilter.GaussianBlur(34)).point(lambda v: 255 if v > 127 else 0).filter(ImageFilter.GaussianBlur(1.2)).crop((0, 0, W, H))
ImageDraw.Draw(gm).rectangle((0, 0, CX - 1, H), fill=0)
both = Image.fromarray(np.maximum(np.asarray(pm), np.asarray(gm)))
shadow(img, both, (0, -10), 30, .4)
img.paste(hgrad([(214, 72, 128), (247, 170, 198), (255, 232, 239)], [0, .45, 1], 0, CX), (0, 0), pm)
img.paste(hgrad([(250, 228, 170), (226, 180, 88), (168, 126, 44)], [0, .5, 1], CX, W), (0, 0), gm)

d = ImageDraw.Draw(img)
def contact(cx, ig, wa, fill, text):
    d.rounded_rectangle((cx - 330, 2622, cx + 330, 2738), radius=58, fill=fill)
    d.text((cx, 2680), ig, font=rf(58), fill=text, anchor='mm')
    d.text((cx, 2806), 'WA  ' + wa, font=rf(50), fill=fill, anchor='mm')
contact(450, '@ggsbeauty.hair.co', '0823-4277-7723', WINE, BLUSH)
contact(1640, '@hairstudio.ggs.grt', '0813-3335-9200', (10, 10, 10), GL)

# centre medallion with the shared "Book Now!" lettering, sitting on the seam
MC, MR = (CX, 2676), 180
mm = Image.new('L', (W, H), 0); ImageDraw.Draw(mm).ellipse((MC[0] - MR, MC[1] - MR, MC[0] + MR, MC[1] + MR), fill=255)
shadow(img, mm, (0, 12), 22, .45)
d = ImageDraw.Draw(img)
d.ellipse((MC[0] - MR, MC[1] - MR, MC[0] + MR, MC[1] + MR), fill=INK, outline=(255, 244, 236), width=9)
bx = (975, 2633, 1243, 2823)
c = np.asarray(bsrc.crop(bx), np.float32).mean(2); bg = c.max(0)[None]      # per column: the ribbon gradient runs sideways
bm = Image.fromarray((np.clip((bg - c - 10) / (bg - c.min() - 30), 0, 1) * 255).astype(np.uint8))
bw, bh = bx[2] - bx[0], bx[3] - bx[1]
img.paste(hgrad([(255, 196, 216), GL], [0, 1], CX - bw // 2, CX + bw // 2).crop((CX - bw // 2, 0, CX - bw // 2 + bw, bh)),
          (CX - bw // 2, MC[1] - bh // 2), bm)

# --- header: Beauty logo left, Cowok logo right, joint wordmark between ---------------
lc, lr = (311, 318), 150
lmk = Image.new('L', (W * 2, H * 2), 0)
ImageDraw.Draw(lmk).ellipse(((lc[0] - lr) * 2, (lc[1] - lr) * 2, (lc[0] + lr) * 2, (lc[1] + lr) * 2), fill=255)
lmk = lmk.resize((W, H), Image.LANCZOS)
shadow(img, lmk, (0, 14), 22, .3)
img.paste(bsrc, (0, 0), lmk)
cl = csrc.crop((40, 80, 600, 560)).convert('L').point(lambda v: max(0, min(255, round((215 - v) * 255 / 175))))
cl = cl.crop(cl.point(lambda v: 255 if v > 60 else 0).getbbox())
ch = 330; cw = round(cl.width * ch / cl.height); cl = cl.resize((cw, ch), Image.LANCZOS)
img.paste(Image.new('RGB', (cw, ch), (8, 8, 8)), (W - 311 - cw // 2, 318 - ch // 2), cl)

d = ImageDraw.Draw(img)
yf = F('yellowtail-400-normal', 150); xf = F('dm-sans-700-normal', 96)
wb, wx, wc = d.textlength('Beauty', font=yf), d.textlength('×', font=xf), d.textlength('Barber', font=yf)
gap = 44; x = CX - (wb + wx + wc + 2 * gap) / 2
wl = Image.new('L', (W, H), 0); wd = ImageDraw.Draw(wl)
wd.text((x, 292), 'Beauty', font=yf, fill=255, anchor='lm'); wd.text((x + wb + wx + 2 * gap, 292), 'Barber', font=yf, fill=255, anchor='lm')
shadow(img, wl, (5, 9), 12, .22)
half_l = Image.new('L', (W, H), 0); ImageDraw.Draw(half_l).rectangle((0, 0, x + wb + gap, H), fill=255)
img.paste(Image.new('RGB', (W, H), ROSE), (0, 0), Image.fromarray(np.minimum(np.asarray(wl), np.asarray(half_l))))
img.paste(Image.new('RGB', (W, H), INK), (0, 0), Image.fromarray(np.minimum(np.asarray(wl), 255 - np.asarray(half_l))))
d = ImageDraw.Draw(img)
d.text((x + wb + gap + wx / 2, 300), '×', font=xf, fill=GOLD, anchor='mm')
d.text((CX, 402), 'S A L O N   &   S P A      ·      B A R B E R   S H O P', font=F('dm-sans-700-normal', 26), fill=WINE, anchor='mm')

# --- content --------------------------------------------------------------------------
kf = F('dm-sans-700-normal', 46); kt = 'P E N G U M U M A N'; kw = d.textlength(kt, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 598, CX + kw / 2 + 62, 694), radius=48, fill=INK)
d.text((CX, 646), kt, font=kf, fill=BLUSH, anchor='mm')
d.text((CX, 836), 'Hari Ini', font=F('playfair-display-500-italic', 170), fill=WINE, anchor='mm')
lf = F('playfair-display-700-normal', 340); lw = d.textlength('Libur', font=lf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((CX, 1075), 'Libur', font=lf, fill=255, anchor='mm')
img.paste(hgrad([ROSE, (190, 70, 70), GOLD], [0, .5, 1], CX - lw / 2, CX + lw / 2), (0, 0), tl)   # rose to gold: both brands in one word
d = ImageDraw.Draw(img)
d.line((CX - 420, 1300, CX - 60, 1300), fill=ROSE, width=6); d.line((CX + 60, 1300, CX + 420, 1300), fill=GOLD, width=6)
d.regular_polygon((CX, 1300, 22), 4, rotation=45, fill=INK)
d.text((CX, 1384), 'GGS Beauty & GGS Barber tutup dulu hari ini', font=F('dm-sans-600-normal', 60), fill=INK, anchor='mm')

px0, py0, px1, py1 = 330, 2090, 1830, 2420
pl = Image.new('L', (W, H), 0); ImageDraw.Draw(pl).rounded_rectangle((px0, py0, px1, py1), radius=70, fill=255)
shadow(img, pl, (0, 22), 38, .45)
ring = Image.new('L', (W, H), 0); ImageDraw.Draw(ring).rounded_rectangle((px0, py0, px1, py1), radius=70, outline=255, width=7)
d = ImageDraw.Draw(img); d.rounded_rectangle((px0, py0, px1, py1), radius=70, fill=(255, 250, 246))
img.paste(hgrad([(226, 110, 160), (214, 168, 74)], [0, 1], px0, px1), (0, 0), ring)
d = ImageDraw.Draw(img)
d.text((CX, py0 + 100), 'B E S O K   B U K A   K E M B A L I', font=F('dm-sans-700-normal', 46), fill=ROSE, anchor='mm')
d.text((CX, py0 + 212), 'Sabtu, 12 Desember 2026', font=F('playfair-display-600-normal', 104), fill=INK, anchor='mm')

out = sys.argv[1] if len(sys.argv) > 1 else G + 'collab.png'
img.save(out, optimize=True); img.resize((900, 1200), Image.LANCZOS).save(G + 'collabp.png')
