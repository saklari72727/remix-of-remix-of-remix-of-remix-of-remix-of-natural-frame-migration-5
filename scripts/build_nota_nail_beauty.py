"""Nail art order slip for the cashier: two identical A5 slips side by side on one A4 landscape sheet at 300 dpi (3508x2480), cut down the middle.
Usage: build_nota_nail_beauty.py NAIL_SLIDE FONTS_DIR OUTDIR
NAIL_SLIDE is a finished nail slide; its HD logo disc is lifted for the slip header.
Row names come from harga_promo.py (Nail tab plus the children's nail art row); no prices are printed, the price, discount percent, quantity and amount columns are blank lines filled in by hand. Slip wording is in the constants below.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
from harga_promo import SLIDES

W, H, NW, M = 3508, 2480, 1754, 90
PAPER, ROSE, WINE, GOLD, INK, CARD, SOFT = (255, 252, 250), (194, 24, 91), (84, 16, 46), (176, 132, 56), (40, 30, 34), (255, 255, 255), (250, 236, 240)
LOGO_C, LOGO_R, LOGO_D = (309.55, 297.81), 167.3, 200   # HD logo circle on the nail slide, printed size
FIELDS = (('No. Nota', 'Tanggal'), ('Pelanggan', 'Nail Artist'))
KOSONG = 2                                               # blank rows for anything not on the list
ANAK = 'Nail art anak'
ROW_H = 86
FOOT = 'GGS BEAUTY SALON & SPA  ·  NOTA NAIL ART  ·  SERAHKAN KE KASIR'

def baris():
    nail = dict(SLIDES)['Nail'][0][1]
    anak = [(ANAK, p) for n, p in dict(dict(SLIDES)['Paket & Anak'])['Khusus Treatment Anak'] if n == 'Nail art']
    return list(nail) + anak

def main():
    nail_path, fonts_dir, outdir = sys.argv[1:4]
    nail = Image.open(nail_path).convert('RGB')

    def font(size, weight=500, serif=False):
        f = ImageFont.truetype(str(Path(fonts_dir) / ('playfair.ttf' if serif else 'dmsans.ttf')), size)
        f.set_variation_by_axes([weight] if serif else [14, weight])
        return f

    r = int(LOGO_R) + 2; cx, cy = round(LOGO_C[0]), round(LOGO_C[1])
    disc = nail.crop((cx - r, cy - r, cx + r, cy + r)).resize((LOGO_D, LOGO_D), Image.LANCZOS)
    dm = Image.new('L', (LOGO_D * 2, LOGO_D * 2), 0)
    k = LOGO_D * 2 * (LOGO_R - 1.5) / (2 * r)
    ImageDraw.Draw(dm).ellipse((LOGO_D - k, LOGO_D - k, LOGO_D + k, LOGO_D + k), fill=255)
    dm = dm.resize((LOGO_D, LOGO_D), Image.LANCZOS)

    rows = baris()
    slip = Image.new('RGB', (NW, H), PAPER); d = ImageDraw.Draw(slip)
    # header
    slip.paste(disc, (M, 70), dm)
    d.text((M + LOGO_D + 40, 150), 'GGS Beauty', font=font(96, 700, True), fill=ROSE, anchor='lm')
    d.text((M + LOGO_D + 44, 232), 'S A L O N   &   S P A', font=font(30, 700), fill=WINE, anchor='lm')
    d.rounded_rectangle((NW - M - 430, 118, NW - M, 222), radius=52, fill=WINE)
    d.text((NW - M - 215, 170), 'NOTA NAIL ART', font=font(44, 800), fill=CARD, anchor='mm')
    d.line((M, 300, NW - M, 300), fill=GOLD, width=5)
    # fields
    y, half = 340, (NW - 2 * M - 60) // 2
    for pair in FIELDS:
        for i, label in enumerate(pair):
            x = M + i * (half + 60)
            d.text((x, y + 44), label, font=font(36, 700), fill=WINE, anchor='ls')
            lx = x + d.textlength(label, font=font(36, 700)) + 20
            d.line((lx, y + 50, x + half, y + 50), fill=INK, width=3)
        y += 96
    # table: tick box, treatment, then blank price, discount percent, quantity and amount lines
    c_box, c_name, c_price, c_disc, c_qty, c_sum = M + 20, M + 100, 810, 1060, 1235, 1360
    y += 20
    d.rounded_rectangle((M, y, NW - M, y + 76), radius=38, fill=WINE)
    for x, t, a in ((c_name, 'LAYANAN', 'lm'), (c_price + 110, 'HARGA', 'mm'), (c_disc + 70, 'DISKON', 'mm'), (c_qty + 45, 'JML', 'mm'), (NW - M - 30, 'JUMLAH (Rp)', 'rm')):
        d.text((x, y + 38), t, font=font(32, 800), fill=CARD, anchor=a)
    y += 76
    for i, (name, price) in enumerate(rows + [('', '')] * KOSONG):
        if i % 2: d.rectangle((M, y, NW - M, y + ROW_H), fill=SOFT)
        d.rounded_rectangle((c_box, y + 20, c_box + 46, y + 66), radius=8, outline=ROSE, width=4)
        if name:
            d.text((c_name, y + ROW_H // 2), name, font=font(38, 600), fill=INK, anchor='lm')
        else:
            d.line((c_name, y + 64, c_price - 40, y + 64), fill=INK, width=2)
        d.line((c_price, y + 64, c_price + 220, y + 64), fill=INK, width=2)
        d.line((c_disc, y + 64, c_disc + 95, y + 64), fill=INK, width=2)
        d.text((c_disc + 105, y + 66), '%', font=font(34, 600), fill=WINE, anchor='ls')
        d.line((c_qty, y + 64, c_qty + 90, y + 64), fill=INK, width=2)
        d.line((c_sum, y + 64, NW - M - 20, y + 64), fill=INK, width=2)
        y += ROW_H
    d.line((M, y, NW - M, y), fill=WINE, width=4)
    # promo and total
    y += 28
    d.text((M + 20, y + 30), 'Promo', font=font(38, 700), fill=WINE, anchor='lm')
    x = M + 190
    for t in ('Ya', 'Tidak'):
        d.rounded_rectangle((x, y + 7, x + 46, y + 53), radius=8, outline=ROSE, width=4)
        d.text((x + 62, y + 30), t, font=font(38, 600), fill=INK, anchor='lm'); x += 62 + d.textlength(t, font=font(38, 600)) + 50
    y += 84
    d.rounded_rectangle((M, y, NW - M, y + 120), radius=30, outline=ROSE, width=6, fill=CARD)
    d.text((M + 40, y + 60), 'TOTAL BAYAR', font=font(46, 800), fill=ROSE, anchor='lm')
    d.text((c_price - 120, y + 60), 'Rp', font=font(46, 800), fill=INK, anchor='lm')
    y += 120
    # signatures
    sy = H - 150
    for i, t in enumerate(('Nail Artist', 'Kasir')):
        x = M + 120 + i * (NW - 2 * M - 240 - 500)
        d.line((x, sy, x + 500, sy), fill=INK, width=3)
        d.text((x + 250, sy + 34), t, font=font(34, 700), fill=WINE, anchor='mm')
    assert y < sy - 110, f'slip content runs into the signatures: {y}'
    d.rectangle((0, H - 58, NW, H), fill=ROSE)
    d.text((NW // 2, H - 29), FOOT, font=font(26, 700), fill=CARD, anchor='mm')

    sheet = Image.new('RGB', (W, H), PAPER)
    sheet.paste(slip, (0, 0)); sheet.paste(slip, (NW, 0))
    sd = ImageDraw.Draw(sheet)
    for yy in range(0, H, 36): sd.line((NW, yy, NW, yy + 18), fill=(150, 150, 150), width=2)   # cut line
    out = Path(outdir) / 'ggs-beauty-nota-nail-art-a4.png'
    sheet.save(out, dpi=(300, 300), optimize=True); print(out, sheet.size, 'content ends at', y)
    sheet.save(Path(outdir) / 'ggs-beauty-nota-nail-art-a4.pdf', resolution=300)

if __name__ == '__main__':
    main()
