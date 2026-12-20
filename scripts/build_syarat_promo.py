"""GGS Beauty x GGS Cowok weekend promo terms slide, 2160x2880: the promo only counts when booked H-1 (the day before the treatment);
walk-ins without a reservation get 15% off, on terms the admin explains.
When the photo inputs are gone, set SYARAT_BASE to the finished slide PNG and SYARAT_FONTS to the Google Fonts variable TTFs:
the slide is lifted as is and only the right-hand case card is repainted. Wears the promo cover's background and frame (build_promo_collab.py above its "# --- offer" marker)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
# its own pair of photos so the carousel does not repeat the cover: nail art for Beauty, a men's massage for Barber
LEFT = dict(name='ggs-nail-card-floral.jpg', k=1.3, cx=520, top=1290)
RIGHT = dict(name='/tmp/gen/pijat-pria.png', k=.9, cx=1670, top=1240, tint=(255, 244, 238))   # generated photo, kept as asset ggs-foto-pijat-pria.png
BASE = os.environ.get('SYARAT_BASE')
if BASE:
    from PIL import Image, ImageDraw, ImageFont
    W, H, CX, G = 2160, 2880, 1080, '/tmp/'
    INK, GL, GOLD = (22, 23, 22), (232, 176, 70), (160, 121, 40)
    def F(pat, s):
        fam, wt, style = pat.rsplit('-', 2)
        f = ImageFont.truetype(os.environ['SYARAT_FONTS'] + ('dmsans' if fam == 'dm-sans' else 'playfair-italic' if style == 'italic' else 'playfair') + '.ttf', s)
        f.set_variation_by_axes([14, int(wt)] if fam == 'dm-sans' else [int(wt)]); return f
    img = Image.open(BASE).convert('RGB'); d = ImageDraw.Draw(img)
    x0, x1, y0, y1 = 1104, 2040, 1410, 1736; cx = (x0 + x1) // 2
    assert img.getpixel((x0 + 6, 1600)) == INK, 'case card moved'
    d.rounded_rectangle((x0, y0, x1, y1), radius=56, fill=INK, outline=GL, width=6)
    r = 58; d.ellipse((cx - r, y0 - r + 6, cx + r, y0 + r + 6), fill=GOLD, outline=(255, 250, 246), width=8)
    d.text((cx, y0 + 6), '15%', font=F('dm-sans-700-normal', 44), fill=(255, 255, 255), anchor='mm')
    d.text((cx, y0 + 116), 'Datang tanpa reservasi', font=F('dm-sans-600-normal', 50), fill=(236, 226, 220), anchor='mm')
    d.text((cx, y0 + 204), 'Hanya diskon 15%', font=F('playfair-display-700-normal', 76), fill=GL, anchor='mm')
    d.text((cx, y0 + 280), 'dengan ketentuan dari admin', font=F('dm-sans-500-normal', 38), fill=(236, 226, 220), anchor='mm')
    img.save(sys.argv[1], optimize=True); sys.exit()
exec(open(os.path.join(HERE, 'build_promo_collab.py')).read().split('# --- offer')[0])

def tracked(t): return ' '.join(t.replace(' ', '  '))
kf = F('dm-sans-700-normal', 46); kt = tracked('SYARAT PROMO'); kw = d.textlength(kt, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 598, CX + kw / 2 + 62, 694), radius=48, fill=INK)
d.text((CX, 646), kt, font=kf, fill=BLUSH, anchor='mm')
d.text((CX, 812), 'Wajib booking', font=F('playfair-display-500-italic', 150), fill=WINE, anchor='mm')
lf = F('playfair-display-700-normal', 400); lw = d.textlength('H-1', font=lf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((CX, 1074), 'H-1', font=lf, fill=255, anchor='mm')
shadow(img, tl, (8, 12), 10, .18)
img.paste(hgrad([ROSE, (190, 70, 70), GOLD], [0, .5, 1], CX - lw / 2, CX + lw / 2), (0, 0), tl)
d = ImageDraw.Draw(img)
sf = F('dm-sans-700-normal', 54); st = tracked('SEHARI SEBELUM TREATMENT'); sw = d.textlength(st, font=sf)
d.text((CX, 1318), st, font=sf, fill=INK, anchor='mm')
d.line((CX - sw / 2 - 190, 1318, CX - sw / 2 - 40, 1318), fill=ROSE, width=6); d.line((CX + sw / 2 + 40, 1318, CX + sw / 2 + 190, 1318), fill=GOLD, width=6)

# the two cases side by side: booked the day before (promo counts) vs. walking in (it does not)
def case(x0, x1, ok, top, bottom, acc, fill, fg, note=None):
    y0, y1 = 1410, 1736; cx = (x0 + x1) // 2
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((x0, y0, x1, y1), radius=56, fill=255)
    shadow(img, m, (0, 14), 24, .3)
    d = ImageDraw.Draw(img); d.rounded_rectangle((x0, y0, x1, y1), radius=56, fill=fill, outline=acc, width=6)
    r = 58; d.ellipse((cx - r, y0 - r + 6, cx + r, y0 + r + 6), fill=acc, outline=(255, 250, 246), width=8)
    yc = y0 + 6
    if ok: d.line([(cx - 26, yc + 2), (cx - 8, yc + 22), (cx + 28, yc - 20)], fill=(255, 255, 255), width=13, joint='curve')
    elif ok is False:
        d.line((cx - 22, yc - 22, cx + 22, yc + 22), fill=(255, 255, 255), width=13); d.line((cx - 22, yc + 22, cx + 22, yc - 22), fill=(255, 255, 255), width=13)
    if ok is None: d.text((cx, yc), '15%', font=F('dm-sans-700-normal', 44), fill=(255, 255, 255), anchor='mm')
    d.text((cx, y0 + (116 if note else 130)), top, font=F('dm-sans-600-normal', 50), fill=fg, anchor='mm')
    bf = F('playfair-display-700-normal', 76)
    while d.textlength(bottom, font=bf) > x1 - x0 - 90: bf = F('playfair-display-700-normal', bf.size - 2)
    d.text((cx, y0 + (204 if note else 230)), bottom, font=bf, fill=acc if fill != INK else GL, anchor='mm')
    if note: d.text((cx, y0 + 280), note, font=F('dm-sans-500-normal', 38), fill=fg, anchor='mm')
case(120, 1056, True, 'Sudah booking H-1', 'Promo berlaku', ROSE, (255, 250, 246), INK)
case(1104, 2040, None, 'Datang tanpa reservasi', 'Hanya diskon 15%', GL, INK, (236, 226, 220), 'dengan ketentuan dari admin')
d = ImageDraw.Draw(img)

# date plaque, same as the cover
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

out = sys.argv[1] if len(sys.argv) > 1 else G + 'syarat.png'
img.save(out, optimize=True); img.resize((900, 1200), Image.LANCZOS).save(G + 'syaratp.png')
