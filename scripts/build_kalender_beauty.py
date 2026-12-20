"""GGS Beauty wall calendar, one sheet with twelve months, 31 x 47 cm at 300 dpi (3661x5551).
Usage: build_kalender_beauty.py BASE NAIL_SLIDE FONTS_DIR OUT [COLLAB]
BASE is the finished Beauty poster (ribbon colours), NAIL_SLIDE a finished nail slide (HD logo disc).
With COLLAB (a finished Beauty x Barber poster) the header is the two-brand letterhead lifted from it.
Sundays and the national holidays in HOLIDAYS print in rose; holiday names are listed under the months.
"""
import calendar, datetime, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

YEAR, W, H, S = 2027, 3661, 5551, 2
MONTHS = 'Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember'.split()
SHORT = 'Jan Feb Mar Apr Mei Jun Jul Agu Sep Okt Nov Des'.split()
DAYS = 'Min Sen Sel Rab Kam Jum Sab'.split()
# national holidays (SKB 3 Menteri, 15 September 2026): (month, days, weekday of the first day, name)
HOLIDAYS = ((1, (1,), 'Jum', 'Tahun Baru Masehi'), (1, (5,), 'Sel', 'Isra Mikraj'), (2, (6,), 'Sab', 'Tahun Baru Imlek'),
            (3, (8,), 'Sen', 'Hari Suci Nyepi'), (3, (10, 11), 'Rab', 'Idulfitri 1448 H'), (3, (26,), 'Jum', 'Wafat Yesus Kristus'),
            (3, (28,), 'Min', 'Paskah'), (5, (1,), 'Sab', 'Hari Buruh'), (5, (6,), 'Kam', 'Kenaikan Yesus Kristus'),
            (5, (17,), 'Sen', 'Iduladha 1448 H'), (5, (20,), 'Kam', 'Hari Raya Waisak'), (6, (1,), 'Sel', 'Hari Lahir Pancasila'),
            (6, (6,), 'Min', 'Tahun Baru Islam 1449 H'), (8, (15,), 'Min', 'Maulid Nabi Muhammad'),
            (8, (17,), 'Sel', 'Hari Kemerdekaan RI'), (12, (25,), 'Sab', 'Hari Raya Natal'))
CONTACT = ('@ggsbeauty.hair.co', 'Reservasi WA 0823-4277-7723')
INFO = 'Buka setiap hari 09.00 – 21.00   ·   Jl. Cimanuk, Nazumi (seberang Barber GGS)'
PAPER, CARD, ROSE, WINE, GOLD, BLUSH = (253, 240, 243), (255, 250, 251), (194, 24, 91), (84, 16, 46), (201, 160, 92), (250, 214, 226)
LOGO_C, LOGO_R, LOGO_D = (309.55, 297.81), 167.3, 620
STRIP, RAD = 300, 61
HDR_ROWS, HDR_SCALE, COLLAB_PAPER = (110, 500), 1.45, (250, 242, 238)   # two-brand header rows on the collab poster

def main():
    base_path, nail_path, fonts_dir, out = sys.argv[1:5]
    collab = sys.argv[5] if len(sys.argv) > 5 else None
    paper = COLLAB_PAPER if collab else PAPER
    base, nail = Image.open(base_path).convert('RGB'), Image.open(nail_path).convert('RGB')
    for m, ds, wd, _ in HOLIDAYS:   # the weekday in the decree must match the calendar
        assert DAYS[(datetime.date(YEAR, m, ds[0]).weekday() + 1) % 7] == wd, (m, ds)

    def font(size, weight=500, serif=False, italic=False):
        f = ImageFont.truetype(str(Path(fonts_dir) / ('playfair-italic.ttf' if italic else 'playfair.ttf' if serif else 'dmsans.ttf')), size)
        f.set_variation_by_axes([weight] if serif or italic else [14, weight])
        return f

    img = Image.new('RGB', (W, H), paper)
    # footer strip in the poster's ribbon colours, scalloped like the feed footer
    grad = base.crop((0, 2879, 2160, 2880)).resize((W, H), Image.BILINEAR)
    fy = H - STRIP
    sm = Image.new('L', (W * S, H * S), 0); sd = ImageDraw.Draw(sm)
    sd.rectangle((0, fy * S, W * S, H * S), fill=255)
    n = round(W / (2 * RAD)); step = W / n
    for i in range(n + 1):
        x = i * step
        sd.ellipse(((x - step / 2) * S, (fy - step / 2) * S, (x + step / 2) * S, (fy + step / 2) * S), fill=255)
    img.paste(grad, (0, 0), sm.resize((W, H), Image.LANCZOS))
    d = ImageDraw.Draw(img)

    if collab:
        # header: both brands, lifted from the collab poster and faded into the sheet at both ends
        src = Image.open(collab).convert('RGB')
        hdr = src.crop((0, HDR_ROWS[0], src.width, HDR_ROWS[1]))
        hdr = hdr.resize((round(hdr.width * HDR_SCALE), round(hdr.height * HDR_SCALE)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
        hm = Image.new('L', hdr.size, 255); hd = ImageDraw.Draw(hm)
        for x in range(90):
            hd.line((x, 0, x, hdr.height), fill=round(255 * x / 90)); hd.line((hdr.width - 1 - x, 0, hdr.width - 1 - x, hdr.height), fill=round(255 * x / 90))
        img.paste(hdr, ((W - hdr.width) // 2, 70), hm)
        kf, yf, ty = font(84, 700), font(270, 700, True), 795
        kw, yw = d.textlength('K A L E N D E R', font=kf), d.textlength(str(YEAR), font=yf)
        x = (W - kw - 70 - yw) / 2
        d.text((x, ty), 'K A L E N D E R', font=kf, fill=WINE, anchor='lm')
        d.text((x + kw + 70, ty - 14), str(YEAR), font=yf, fill=ROSE, anchor='lm')
        d.line((180, ty, x - 90, ty), fill=GOLD, width=5); d.line((x + kw + 70 + yw + 90, ty, W - 180, ty), fill=GOLD, width=5)
    else:
        # header: logo disc, title and year
        r = int(LOGO_R) + 2; cx, cy = round(LOGO_C[0]), round(LOGO_C[1])
        disc = nail.crop((cx - r, cy - r, cx + r, cy + r)).resize((LOGO_D, LOGO_D), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2))
        dm = Image.new('L', (LOGO_D * S, LOGO_D * S), 0)
        k = LOGO_D * S * (LOGO_R - 1.5) / (2 * r); c = LOGO_D * S / 2
        ImageDraw.Draw(dm).ellipse((c - k, c - k, c + k, c + k), fill=255)
        img.paste(disc, (230, 190), dm.resize((LOGO_D, LOGO_D), Image.LANCZOS))
        d.line((960, 230, 960, 770), fill=GOLD, width=6)
        d.text((1080, 215), 'K A L E N D E R', font=font(104, 700), fill=WINE)
        d.text((1068, 800), str(YEAR), font=font(560, 700, True), fill=ROSE, anchor='ls')
        d.text((W - 230, 470), 'Beauty', font=font(330, 600, italic=True), fill=ROSE, anchor='rs')
        d.text((W - 236, 600), 'S A L O N   &   S P A', font=font(72, 600), fill=WINE, anchor='rs')
        d.text((W - 236, 760), 'Grooming is Better', font=font(92, 500, italic=True), fill=WINE, anchor='rs')

    # twelve months, three per row
    red = {(m, x) for m, ds, _, _ in HOLIDAYS for x in ds}
    mx, gap, top, mh = 180, 96, 960, 860
    mw = (W - 2 * mx - 2 * gap) // 3; cw = (mw - 80) / 7
    cal = calendar.Calendar(firstweekday=6)
    for i in range(12):
        x0, y0 = mx + (i % 3) * (mw + gap), top + (i // 3) * (mh + 70)
        d.rounded_rectangle((x0, y0, x0 + mw, y0 + mh), radius=56, fill=CARD, outline=BLUSH, width=5)
        d.rounded_rectangle((x0, y0, x0 + mw, y0 + 150), radius=56, fill=ROSE)
        d.rectangle((x0, y0 + 90, x0 + mw, y0 + 150), fill=ROSE)
        d.text((x0 + mw / 2, y0 + 72), MONTHS[i], font=font(92, 700, True), fill=CARD, anchor='mm')
        for j, name in enumerate(DAYS):
            d.text((x0 + 40 + (j + .5) * cw, y0 + 212), name, font=font(46, 700), fill=ROSE if j == 0 else WINE, anchor='mm')
        d.line((x0 + 44, y0 + 256, x0 + mw - 44, y0 + 256), fill=GOLD, width=4)
        for wk, week in enumerate(cal.monthdayscalendar(YEAR, i + 1)):
            for j, day in enumerate(week):
                if not day: continue
                px, py = x0 + 40 + (j + .5) * cw, y0 + 318 + wk * 92
                hol = (i + 1, day) in red
                if hol: d.ellipse((px - 46, py - 44, px + 46, py + 48), fill=BLUSH)
                d.text((px, py), str(day), font=font(60, 800 if hol else 600), fill=ROSE if hol or j == 0 else WINE, anchor='mm')

    # holiday names, four columns
    ly = top + 4 * (mh + 70) + 10
    d.text((W / 2, ly), 'H A R I   L I B U R   N A S I O N A L', font=font(58, 700), fill=WINE, anchor='mm')
    d.line((mx, ly, W / 2 - 640, ly), fill=GOLD, width=4); d.line((W / 2 + 640, ly, W - mx, ly), fill=GOLD, width=4)
    rows = -(-len(HOLIDAYS) // 4); colw = (W - 2 * mx) / 4
    for i, (m, ds, _, name) in enumerate(HOLIDAYS):
        x, y = mx + (i // rows) * colw, ly + 100 + (i % rows) * 82
        date = ('–'.join(map(str, ds)) if len(ds) > 1 else str(ds[0])) + ' ' + SHORT[m - 1]
        d.text((x, y), date, font=font(50, 800), fill=ROSE, anchor='lm')
        d.text((x + 250, y), name, font=font(48, 500), fill=WINE, anchor='lm')

    # contact pills and info line on the strip
    pf = font(74, 700); py = fy + 85
    ws = [d.textlength(t, font=pf) + 150 for t in CONTACT]; x = (W - sum(ws) - 110) / 2
    for t, w in zip(CONTACT, ws):
        d.rounded_rectangle((x, py - 68, x + w, py + 68), radius=68, fill=WINE)
        d.text((x + w / 2, py - 2), t, font=pf, fill=CARD, anchor='mm'); x += w + 110
    d.text((W / 2, py + 148), INFO, font=font(58, 600), fill=WINE, anchor='mm')
    img.save(out, dpi=(300, 300), optimize=True); print(out, img.size)

if __name__ == '__main__':
    main()
