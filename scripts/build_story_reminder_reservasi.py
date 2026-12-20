"""Build a 2160x3840 photo-led reservation story, lifting the shared brand identity unchanged.
COLLAB_DIR supplies collab.png and fonts; NAIL_PHOTO supplies the nail session image."""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_contact_center_collab.py')).read().split('# --- content')[0])
from PIL import ImageOps
frame, H0, H = img, H, 3840
# Smoothstep ramps: every colour change eases in instead of ending in a visible line.
def ramp(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)
photo = Image.open(os.environ['NAIL_PHOTO']).convert('RGB')
img = ImageOps.fit(photo, (W, H), method=Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(65))
# Full-width session dissolves into the background instead of sitting in a framed card.
main = ImageOps.fit(photo, (W, 1600), method=Image.Resampling.LANCZOS, centering=(.5, .5))
rows = np.arange(1600)
alpha = np.minimum(ramp(rows / 300), ramp((1600 - rows) / 430))
mask = Image.fromarray(np.broadcast_to((alpha * 255).astype('uint8')[:, None], (1600, W)).copy())
img.paste(main, (0, 1060), mask)
ys = np.arange(H, dtype=np.float32)
a = ramp((1560 - ys) / 560)
img.paste(Image.new('RGB', (W, H), PAPER), (0, 0), Image.fromarray(np.broadcast_to((a * 255).astype('uint8')[:, None], (H, W)).copy()))
# Wine tint eases in over a long ramp and stops just short of opaque, so it reads as a tint, not a block.
a = 0.94 * ramp((ys - 1900) / 620)
img.paste(Image.new('RGB', (W, H), WINE), (0, 0), Image.fromarray(np.broadcast_to((a * 255).astype('uint8')[:, None], (H, W)).copy()))
# Header lifted at the top; footer moved closer to the message. No redrawing of logos or ribbons.
img.paste(frame.crop((0, 0, W, 540)), (0, 0))
DY = 760
footer = frame.crop((0, 2380, W, H0))
# Paste the footer shapes only: the cream band above the scallop, and the shadow baked under it, stay behind.
shape = Image.fromarray(np.maximum(np.asarray(both), np.asarray(med))[2380:H0])
img.paste(footer, (0, 2380 + DY), shape)
# Continue the ribbon to the bottom edge along its own slant; beyond the edge the wine background stays.
last = np.asarray(frame.convert('RGB'))[H0 - 1]
ge = int(np.where(np.asarray(both)[H0 - 1] > 127)[0].max()) + 1     # where the ribbon's bottom row ends
n = H - H0 - DY
ext = np.empty((n, W, 3), np.uint8)
em = np.zeros((n, W), np.uint8)
for k in range(n):
    e = min(int(1950 + 200 * (350 + k) / 750), W)                   # the ribbon's own slant, continued
    ext[k, :ge] = last[:ge]
    if e > ge:
        xs = np.arange(ge, e)
        ext[k, xs] = last[2 * ge - 2 - xs]                          # mirror the ribbon's texture across its edge
    em[k, :e] = 255
img.paste(Image.fromarray(ext), (0, H0 + DY), Image.fromarray(em))
d = ImageDraw.Draw(img)
d.text((CX, 650), 'REMINDER PROMO WEEKEND', font=F('dmsans', 48, 700), fill=ROSE, anchor='mm')
d.text((CX, 805), 'Jangan Lupa', font=F('playfair-italic', 130, 500), fill=WINE, anchor='mm')
d.text((CX, 1000), 'Reservasi', font=F('playfair', 250, 700), fill=WINE, anchor='mm')
d.text((CX, 1180), 'buat besok ya!', font=F('playfair-italic', 104, 500), fill=WINE, anchor='mm')
d.text((CX, 1280), 'MINGGU, 13 DESEMBER 2026', font=F('dmsans', 54, 700), fill=WINE, anchor='mm')
d.text((CX, 2470), 'Untuk dapatkan promo', font=F('dmsans', 60, 500), fill=BLUSH, anchor='mm')
d.text((CX, 2610), 'Harus Reservasi', font=F('playfair', 145, 700), fill=CARD, anchor='mm')
d.line((180, 2730, 1980, 2730), fill=GL, width=4)
d.text((CX, 2820), 'Sudah reservasi: promo berlaku', font=F('dmsans', 64, 700), fill=CARD, anchor='mm')
# Keep the walk-in condition readable above the lifted ribbon.
d.text((CX, 2910), 'Tanpa reservasi hanya diskon 15%', font=F('dmsans', 66, 700), fill=GL, anchor='mm')
d.text((CX, 2990), 'dengan ketentuan dari admin', font=F('dmsans', 44, 500), fill=CARD, anchor='mm')
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'story.png', optimize=True)
