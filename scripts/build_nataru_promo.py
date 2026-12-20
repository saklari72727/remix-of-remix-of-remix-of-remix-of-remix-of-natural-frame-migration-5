"""GGS Beauty x GGS Barber Nataru (Natal & Tahun Baru) promo poster, 2160x2880: 30% off selected treatments,
14-31 Desember 2026, reservation with full payment only (no walk-ins). Full-bleed photo of a woman and a man in Santa
hats under the lifted collab header and two-brand footer (build_contact_center_collab.py above its "# --- content" marker).
Run with COLLAB_DIR holding collab.png, fonts/ (plus montserrat.ttf) and foto.png (the generated Santa-hat photo)."""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_contact_center_collab.py')).read().split('# --- content')[0])
DATES = 'NATAL & TAHUN BARU  ·  14 – 31 DES 2026'   # the NATARU lettering itself is AI-drawn in foto.png
PCT, WHAT, TERMS = '30%', 'Treatment tertentu', ('Wajib reservasi + full payment', 'Tidak bisa dadakan')
RED, RED_D = (206, 32, 48), (120, 14, 34)
from pertajam_foto import tajam
PHOTO_DY, PHOTO_SCALE = 225, .9                  # art placed so its lettering clears the header and the window clears the plaque
def M(s, w):
    f = ImageFont.truetype(FONTS + 'montserrat.ttf', s); f.set_variation_by_axes([w]); return f

# --- background: the AI artwork (decorated NATARU lettering above the couple leaning out of a window), scaled to
# fit between header and plaque, over a blurred, stretched copy of itself so the sides stay soft bokeh
ph = Image.open(DIR + 'foto.png').convert('RGB')
bg = ph.resize((W, round(ph.height * W / ph.width)), Image.LANCZOS).crop((0, 0, W, H)).resize((W, H)).filter(ImageFilter.GaussianBlur(40))
pw_ = round(W * PHOTO_SCALE); art = tajam(ph.resize((pw_, round(ph.height * pw_ / ph.width)), Image.LANCZOS))   # enlarged slightly, so sharpened to stay crisp in the download
fm = Image.new('L', art.size, 0); ImageDraw.Draw(fm).rectangle((60, 60, art.width - 60, art.height - 60), fill=255)
scene = bg.copy(); scene.paste(art, ((W - pw_) // 2, PHOTO_DY), fm.filter(ImageFilter.GaussianBlur(40)))
mix = np.clip((np.arange(H, dtype=np.float32) - 430) / 150, 0, 1)[:, None, None]      # header rows melt into the art
img = Image.fromarray((np.asarray(base, np.float32) * (1 - mix) + np.asarray(scene, np.float32) * mix).astype(np.uint8))
shadow(img, both, (0, -10), 30, .4); shadow(img, med, (0, 12), 22, .45)
img.paste(base, (0, 0), Image.fromarray(np.maximum(np.asarray(both), np.asarray(med))))

# --- offer plaque across the bottom: the discount on the left, what and how on the right
px0, py0, px1, py1 = 110, 2160, 2050, 2456
pl = Image.new('L', (W, H), 0); ImageDraw.Draw(pl).rounded_rectangle((px0, py0, px1, py1), radius=80, fill=255)
shadow(img, pl, (0, 22), 38, .45)
ring = Image.new('L', (W, H), 0); ImageDraw.Draw(ring).rounded_rectangle((px0, py0, px1, py1), radius=80, outline=255, width=8)
d = ImageDraw.Draw(img); d.rounded_rectangle((px0, py0, px1, py1), radius=80, fill=CARD)
img.paste(hgrad([RED, GL], [0, 1], px0, px1), (0, 0), ring)
d = ImageDraw.Draw(img)
lx = 470; cy = (py0 + py1) // 2 + 30
d.text((lx, py0 + 98), 'D I S K O N', font=F('dmsans', 50, 700), fill=INK, anchor='mm')
pf = M(150, 900); pw = d.textlength(PCT, font=pf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((lx, py0 + 196), PCT, font=pf, fill=255, anchor='mm')
img.paste(hgrad([RED, RED_D], [0, 1], lx - pw / 2, lx + pw / 2), (0, 0), tl)
d = ImageDraw.Draw(img)
d.line((830, py0 + 70, 830, py1 - 50), fill=GL, width=5)
d.text((900, cy - 66), WHAT, font=F('playfair', 70, 700), fill=INK, anchor='lm')
d.text((900, cy + 12), TERMS[0], font=F('dmsans', 48, 600), fill=INK, anchor='lm')
d.text((900, cy + 76), TERMS[1], font=F('dmsans', 48, 700), fill=RED, anchor='lm')
df = M(50, 800); dw = d.textlength(DATES, font=df)
tg = Image.new('L', (W, H), 0); ImageDraw.Draw(tg).rounded_rectangle((CX - dw / 2 - 64, py0 - 52, CX + dw / 2 + 64, py0 + 44), radius=48, fill=255)
shadow(img, tg, (0, 10), 14, .35); d = ImageDraw.Draw(img)
d.rounded_rectangle((CX - dw / 2 - 64, py0 - 52, CX + dw / 2 + 64, py0 + 44), radius=48, fill=RED_D, outline=GL, width=4)
d.text((CX, py0 - 4), DATES, font=df, fill=(255, 255, 255), anchor='mm')
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'ggs-promo-nataru-diskon-30.png', optimize=True)
