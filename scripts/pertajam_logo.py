"""Last step for a finished 2160x2880 slide with the Beauty x Barber header: makes both header logos crisp for the download.
The Beauty logo disc is replaced by the HD logo lifted from a finished nail slide (same artwork, scaled down, so truly
sharper); the Barber logo and the wordmark get luminance-only sharpening. Nothing else on the slide changes.
Usage: pertajam_logo.py <in.png> <out.png> <finished nail slide with the HD logo.png>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from pertajam_foto import tajam
HD = (309.55, 297.81, 167.29)          # HD logo disc in the nail slide: centre x, y and outer radius of the gold ring
LOGO = (311.04, 317.58, 148.24)        # the same disc in the collab header
BOX, ORG = 320, (151, 158)             # square the disc is drawn into, and its top-left corner on the slide
SOFT = ((1690, 130, 2000, 500), (540, 170, 1570, 440))   # Barber logo and wordmark: sharpened where they stand
src, out, hd = sys.argv[1:4]
im = Image.open(src).convert('RGB'); s = LOGO[2] / HD[2]; cx, cy = LOGO[0] - ORG[0], LOGO[1] - ORG[1]
for b in SOFT:
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rectangle(b, fill=255)
    im.paste(tajam(im, 1.2, 110, 3), (0, 0), m.filter(ImageFilter.GaussianBlur(8)))
# the old disc's soft rim and glow just outside the ring: refilled from the background a little further out
a = np.asarray(im).copy(); yy, xx = np.mgrid[ORG[1] - 20:ORG[1] + BOX + 20, ORG[0] - 20:ORG[0] + BOX + 20]
dx, dy = xx - LOGO[0], yy - LOGO[1]; r = np.hypot(dx, dy); rim = (r > LOGO[2] - 3) & (r < LOGO[2] + 12)
k = (LOGO[2] + 16) / r[rim]; a[yy[rim], xx[rim]] = a[np.rint(LOGO[1] + dy[rim] * k).astype(int), np.rint(LOGO[0] + dx[rim] * k).astype(int)]
im = Image.fromarray(a)
disc = Image.open(hd).convert('RGB').resize((BOX, BOX), Image.LANCZOS, box=(HD[0] - cx / s, HD[1] - cy / s, HD[0] + (BOX - cx) / s, HD[1] + (BOX - cy) / s))
m = Image.new('L', (BOX * 4, BOX * 4), 0); R = LOGO[2] + .5
ImageDraw.Draw(m).ellipse(((cx - R) * 4, (cy - R) * 4, (cx + R) * 4, (cy + R) * 4), fill=255)
im.paste(disc, ORG, m.resize((BOX, BOX), Image.LANCZOS)); im.save(out, optimize=True)
