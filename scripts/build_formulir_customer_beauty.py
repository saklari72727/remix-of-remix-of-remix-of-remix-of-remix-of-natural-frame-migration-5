"""Customer form for the GGS Beauty admin desk: one A4 landscape sheet at 300 dpi (3508x2480) holding many customers, one per table row.
Usage: build_formulir_customer_beauty.py NAIL_SLIDE FONTS_DIR OUTDIR
NAIL_SLIDE is a finished nail slide; its HD logo disc is lifted for the header.
Every row is one customer, written by hand (name, phone, treatment, handled by, price, discount percent, total); only the payment method is a set of tick boxes.
No treatment list and no prices are printed. Wording, columns and row count are the constants below.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, M = 3508, 2480, 90
PAPER, ROSE, WINE, GOLD, INK, CARD, SOFT, GRID = (255, 252, 250), (194, 24, 91), (84, 16, 46), (176, 132, 56), (40, 30, 34), (255, 255, 255), (250, 236, 240), (190, 160, 172)
LOGO_C, LOGO_R, LOGO_D = (309.55, 297.81), 167.3, 200   # HD logo circle on the nail slide, printed size
FIELDS = ('Hari / Tanggal', 'Admin', 'Lembar ke')
BAYAR = ('Tunai', 'QRIS', 'Transfer', 'Debit')          # payment methods accepted at the cashier, ticked per customer (two per line) and totalled in one box each under the table
# table columns: heading, width (sum = sheet width minus margins); the discount column prints a % sign, the last one the payment tick boxes
KOLOM = (('NO', 110), ('NAMA CUSTOMER', 560), ('NOMOR HP', 400), ('LAYANAN', 760), ('DITANGANI', 330), ('HARGA (Rp)', 300), ('DISKON', 190), ('TOTAL (Rp)', 320), ('CARA BAYAR', 358))
K_DISKON, K_BAYAR = 6, 8
BARIS, HEAD_H = 14, 84                                  # customers per sheet, heading height
TOTAL = 'TOTAL HARI INI'
FOOT = 'GGS BEAUTY SALON & SPA  ·  FORMULIR CUSTOMER'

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

    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    # header
    im.paste(disc, (M, 60), dm)
    d.text((M + LOGO_D + 40, 140), 'GGS Beauty', font=font(96, 700, True), fill=ROSE, anchor='lm')
    d.text((M + LOGO_D + 44, 222), 'S A L O N   &   S P A', font=font(30, 700), fill=WINE, anchor='lm')
    d.rounded_rectangle((W - M - 620, 104, W - M, 216), radius=56, fill=WINE)
    d.text((W - M - 310, 160), 'FORMULIR CUSTOMER', font=font(48, 800), fill=CARD, anchor='mm')
    d.line((M, 290, W - M, 290), fill=GOLD, width=5)
    # sheet details
    y, gap = 320, 70
    cw = (W - 2 * M - gap * (len(FIELDS) - 1)) // len(FIELDS)
    for i, label in enumerate(FIELDS):
        x = M + i * (cw + gap)
        d.text((x, y + 48), label, font=font(38, 700), fill=WINE, anchor='ls')
        d.line((x + d.textlength(label, font=font(38, 700)) + 20, y + 54, x + cw, y + 54), fill=INK, width=3)
    # table: one blank row per customer
    top = y + 110
    bottom = H - 58 - 30 - 110 - 30
    row_h = (bottom - top - HEAD_H) // BARIS
    assert row_h >= 110, f'table rows too low to write in: {row_h}'
    xs = [M]
    for _, w in KOLOM: xs.append(xs[-1] + w)
    assert xs[-1] == W - M, f'table columns do not fill the sheet: {xs[-1]}'
    end = top + HEAD_H + BARIS * row_h
    d.rectangle((M, top, W - M, top + HEAD_H), fill=WINE)
    for i, (t, _) in enumerate(KOLOM):
        d.text(((xs[i] + xs[i + 1]) // 2, top + HEAD_H // 2), t, font=font(32, 800), fill=CARD, anchor='mm')
    bf, box = font(27, 600), 34
    half = (xs[K_BAYAR + 1] - xs[K_BAYAR]) // 2
    assert max(d.textlength(t, font=bf) for t in BAYAR) + box + 30 <= half, 'payment labels do not fit their column'
    for n in range(BARIS):
        yy = top + HEAD_H + n * row_h
        if n % 2: d.rectangle((M, yy, W - M, yy + row_h), fill=SOFT)
        d.text(((xs[0] + xs[1]) // 2, yy + row_h // 2), str(n + 1), font=font(38, 600), fill=WINE, anchor='mm')
        d.text((xs[K_DISKON + 1] - 26, yy + row_h // 2), '%', font=font(36, 600), fill=WINE, anchor='rm')
        lines = (len(BAYAR) + 1) // 2
        for j, t in enumerate(BAYAR):
            bx = xs[K_BAYAR] + 16 + (j % 2) * half
            by = yy + row_h // 2 + round((j // 2 - (lines - 1) / 2) * (box + 12))   # lines kept close so each customer's boxes read as one group
            d.rounded_rectangle((bx, by - box // 2, bx + box, by + box // 2), radius=6, outline=ROSE, width=3, fill=CARD)
            d.text((bx + box + 10, by), t, font=bf, fill=INK, anchor='lm')
        d.line((M, yy + row_h, W - M, yy + row_h), fill=GRID, width=2)
    for x in xs[1:-1]: d.line((x, top + HEAD_H, x, end), fill=GRID, width=2)
    d.rectangle((M, top, W - M, end), outline=WINE, width=4)
    # day total
    y = end + 30
    assert y + 110 <= H - 58 - 20, f'day total runs into the footer: {y}'
    # one box per payment method, then the day total
    g, tw = 30, 808
    bw = (W - 2 * M - tw - g * len(BAYAR)) // len(BAYAR)
    for j, t in enumerate(BAYAR):
        x = M + j * (bw + g)
        d.rounded_rectangle((x, y, x + bw, y + 110), radius=30, outline=WINE, width=4, fill=CARD)
        d.text((x + 30, y + 55), t, font=font(40, 800), fill=WINE, anchor='lm')
        d.text((x + 30 + d.textlength(t, font=font(40, 800)) + 20, y + 55), 'Rp', font=font(40, 700), fill=INK, anchor='lm')
    tx = W - M - tw
    d.rounded_rectangle((tx, y, W - M, y + 110), radius=30, outline=ROSE, width=6, fill=CARD)
    d.text((tx + 34, y + 55), TOTAL, font=font(44, 800), fill=ROSE, anchor='lm')
    d.text((tx + 34 + d.textlength(TOTAL, font=font(44, 800)) + 20, y + 55), 'Rp', font=font(44, 800), fill=INK, anchor='lm')
    d.rectangle((0, H - 58, W, H), fill=ROSE)
    d.text((W // 2, H - 29), FOOT, font=font(26, 700), fill=CARD, anchor='mm')

    out = Path(outdir) / 'ggs-beauty-formulir-customer-a4.png'
    im.save(out, dpi=(300, 300), optimize=True); print(out, im.size, 'row', row_h, 'table ends at', end)
    im.save(Path(outdir) / 'ggs-beauty-formulir-customer-a4.pdf', resolution=300)

if __name__ == '__main__':
    main()
