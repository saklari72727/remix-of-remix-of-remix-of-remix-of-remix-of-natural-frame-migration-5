"""GGS Beauty x GGS Barber weekend promo reminder, 2160x2880: tomorrow (Sunday) is the promo day, reservation required,
walk-ins only get 15% off. Deliberately a different look from the promo cover (dark card, gold type, no photos) under
the same lifted header and two-brand footer: build_contact_center_collab.py above its "# --- content" marker.
Run with COLLAB_DIR pointing at a folder holding collab.png and fonts/."""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_contact_center_collab.py')).read().split('# --- content')[0])
HARI, TGL, BULAN = 'Besok Minggu', '13', 'D E S E M B E R   2 0 2 6'
X0, Y0C, X1, Y1C = 90, 580, 2070, 2450
cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).rounded_rectangle((X0, Y0C, X1, Y1C), radius=90, fill=255)
shadow(img, cm, (0, 26), 44, .5)
t = np.clip((np.arange(H, dtype=np.float32) - Y0C) / (Y1C - Y0C), 0, 1)[:, None, None]
dark = Image.fromarray(np.broadcast_to(np.array(WINE, np.float32) * (1 - t) + np.array(INK, np.float32) * t, (H, W, 3)).astype(np.uint8))
img.paste(dark, (0, 0), cm)
ring = Image.new('L', (W, H), 0); ImageDraw.Draw(ring).rounded_rectangle((X0 + 26, Y0C + 26, X1 - 26, Y1C - 26), radius=68, outline=255, width=5)
img.paste(hgrad([(226, 110, 160), GL], [0, 1], X0, X1), (0, 0), ring)
d = ImageDraw.Draw(img)
kf = F('dmsans', 46, 700); kt = 'R E M I N D E R   P R O M O   W E E K E N D'; kw = d.textlength(kt, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 672, CX + kw / 2 + 62, 768), radius=48, fill=GL); d.text((CX, 720), kt, font=kf, fill=INK, anchor='mm')
d.text((CX, 890), HARI, font=F('playfair-italic', 150, 500), fill=BLUSH, anchor='mm')
lf = F('playfair', 480, 700); lw = d.textlength(TGL, font=lf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((CX, 1120), TGL, font=lf, fill=255, anchor='mm')
img.paste(hgrad([(255, 224, 150), GL, GOLD], [0, .5, 1], CX - lw / 2, CX + lw / 2), (0, 0), tl); d = ImageDraw.Draw(img)
bf = F('dmsans', 64, 700); bw = d.textlength(BULAN, font=bf); d.text((CX, 1500), BULAN, font=bf, fill=(255, 255, 255), anchor='mm')
d.line((CX - bw / 2 - 260, 1500, CX - bw / 2 - 50, 1500), fill=(226, 110, 160), width=6); d.line((CX + bw / 2 + 50, 1500, CX + bw / 2 + 260, 1500), fill=GL, width=6)
d.text((CX, 1668), 'Wajib Reservasi', font=F('playfair', 176, 700), fill=(255, 255, 255), anchor='mm')
d.text((CX, 1806), 'Reservasi hari ini untuk treatment besok', font=F('dmsans', 56, 500), fill=BLUSH, anchor='mm')
# the two cases: reserved (promo counts) vs. walk-in (15% only)
for x0, x1, badge, top, bottom, note, fill, acc, fg, big in (
        (200, 1050, None, 'Sudah reservasi', 'Promo berlaku', None, CARD, ROSE, INK, ROSE),
        (1110, 1960, '15%', 'Tanpa reservasi', 'Hanya diskon 15%', 'dengan ketentuan dari admin', INK, GL, (236, 226, 220), GL)):
    y0, y1 = 1930, 2300; cx = (x0 + x1) // 2
    d.rounded_rectangle((x0, y0, x1, y1), radius=56, fill=fill, outline=acc, width=6)
    r = 58; d.ellipse((cx - r, y0 - r + 6, cx + r, y0 + r + 6), fill=acc if badge is None else GOLD, outline=CARD, width=8); yc = y0 + 6
    if badge: d.text((cx, yc), badge, font=F('dmsans', 44, 700), fill=(255, 255, 255), anchor='mm')
    else: d.line([(cx - 26, yc + 2), (cx - 8, yc + 22), (cx + 28, yc - 20)], fill=(255, 255, 255), width=13, joint='curve')
    d.text((cx, y0 + (128 if note else 148)), top, font=F('dmsans', 52, 600), fill=fg, anchor='mm')
    d.text((cx, y0 + (220 if note else 250)), bottom, font=F('playfair', 80, 700), fill=big, anchor='mm')
    if note: d.text((cx, y0 + 302), note, font=F('dmsans', 40, 500), fill=fg, anchor='mm')
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'reminder.png', optimize=True)
