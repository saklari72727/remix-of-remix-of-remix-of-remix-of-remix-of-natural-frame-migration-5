"""Reels cover, 2160x3840: one full photo under the two-brand identity, with everything that matters inside the
centred 3:4 feed crop (rows 480-3360), like the Beauty photo Story. Header (both logos and the Beauty x Barber
wordmark) is keyed off the collab poster and given a white keyline so it reads on any photo; the footer is lifted
from the same poster and continued to the bottom edge; the slanted text ribbons come from build_overlay_teks.py.
Run with COLLAB_DIR holding collab.png and fonts/ (dmsans.ttf), PHOTO the picture; argv[1] is the output."""
import os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'build_contact_center_collab.py')).read().split('# --- content')[0])
from PIL import ImageOps
from pertajam_foto import tajam
OUT = sys.argv[1] if len(sys.argv) > 1 else DIR + 'reels.png'
TOP, SH, HEADER_DROP = 480, 3840, int(os.environ.get('HEADER_DROP', 0))   # 0 = the feed's exact header inset inside the centred 3:4 crop, like Story Nataru
HDR_ROWS, DISC = (110, 500), (311.5, 317.5, 152)                           # header rows and Beauty logo disc on the poster
TEXT_W, TEXT_CY = int(os.environ.get('TEXT_W', 1780)), int(os.environ.get('TEXT_CY', SH // 2))             # ribbons: width on the cover, centre row

img = tajam(ImageOps.fit(ImageOps.exif_transpose(Image.open(os.environ['PHOTO'])).convert('RGB'), (W, SH), method=Image.LANCZOS), 1.2, 50, 2)

# header: coloured or dark pixels of the poster's header rows, plus the round Beauty logo; white keyline behind
hdr = base.crop((0, HDR_ROWS[0], W, HDR_ROWS[1])); a = np.asarray(hdr, np.float32)
alpha = np.maximum(np.clip((a.max(2) - a.min(2) - 45) / 50, 0, 1), np.clip((150 - a.mean(2)) / 70, 0, 1))
yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; r2 = (xx - DISC[0]) ** 2 + (yy - (DISC[1] - HDR_ROWS[0])) ** 2
alpha[r2 < (DISC[2] + 60) ** 2] = 0; alpha[r2 < DISC[2] ** 2] = 1
hm = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))
key = hm.point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1.5))
hy = TOP + HEADER_DROP + HDR_ROWS[0]
img.paste(Image.new('RGB', hdr.size, (255, 255, 255)), (0, hy), key); img.paste(hdr, (0, hy), hm)

# footer: the poster's own shapes inside the feed crop, last row continued through the lower Story margin
fm = np.maximum(np.asarray(both), np.asarray(med)); Y = 2380
img.paste(base.crop((0, Y, W, H)), (0, Y + TOP), Image.fromarray(fm[Y:]))
last = np.asarray(base)[H - 1]; ge = int(np.where(np.asarray(both)[H - 1] > 127)[0].max()) + 1; n = SH - TOP - H
ext, em = np.empty((n, W, 3), np.uint8), np.zeros((n, W), np.uint8)
for k in range(n):                                                  # the gold ribbon keeps its own slant below the poster
    e = min(int(1950 + 200 * (350 + k) / 750), W); ext[k, :ge] = last[:ge]; em[k, :e] = 255
    if e > ge: xs = np.arange(ge, e); ext[k, xs] = last[2 * ge - 2 - xs]
img.paste(Image.fromarray(ext), (0, TOP + H), Image.fromarray(em))

# text ribbons, same drawing as the video overlay
tmp = OUT + '.teks.png'; subprocess.run([sys.executable, os.path.join(HERE, 'build_overlay_teks.py'), FONTS.rstrip('/'), tmp], check=True, stdout=subprocess.DEVNULL)
t = Image.open(tmp); os.remove(tmp); t = t.resize((TEXT_W, round(t.height * TEXT_W / t.width)), Image.LANCZOS)
assert TOP < TEXT_CY - t.height // 2 and TEXT_CY + t.height // 2 < Y + TOP, 'text must sit inside the feed crop, clear of the footer'
img.paste(t, ((W - TEXT_W) // 2, TEXT_CY - t.height // 2), t)
img.save(OUT, optimize=True); print(OUT, img.size)
