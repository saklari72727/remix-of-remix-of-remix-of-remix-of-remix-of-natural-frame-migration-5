"""GGS Beauty wall calendar, one sheet with twelve months, 31 x 47 cm at 300 dpi (3661x5551).
Usage: build_kalender_beauty.py BASE NAIL_SLIDE FONTS_DIR OUT [COLLAB [PHOTO]]
BASE is the finished Beauty poster (ribbon colours), NAIL_SLIDE a finished nail slide (HD logo disc).
With COLLAB (a finished Beauty x Barber poster) the sheet becomes the two-brand version: logos and wordmark lifted
from it onto clean paper (no shadows), months alternating Beauty rose and Barber black-gold, two-brand footer.
With PHOTO (the team picture, already at 19:15) the photo and one services
card per brand sit above the months, which then shrink to four per row.
Sundays and the national holidays in HOLIDAYS print in rose; holiday names are listed under the months.
"""
import calendar, datetime, sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

YEAR, W, H, S = 2027, 3661, 5551, 2
MONTHS = 'Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember'.split()
SHORT = 'Jan Feb Mar Apr Mei Jun Jul Agu Sep Okt Nov Des'.split()
DAYS = 'Min Sen Sel Rab Kam Jum Sab'.split()
# national holidays (SKB 3 Menteri, 15 September 2026): (month, days, weekday of the first day, name)
HOLIDAYS = ((1, (1,), 'Jum', 'Tahun Baru Masehi'), (1, (5,), 'Sel', 'Isra Mikraj 1448 H'), (2, (6,), 'Sab', 'Tahun Baru Imlek'),
            (3, (8,), 'Sen', 'Hari Suci Nyepi'), (3, (10, 11), 'Rab', 'Idulfitri 1448 H'), (3, (26,), 'Jum', 'Wafat Yesus Kristus'),
            (3, (28,), 'Min', 'Paskah'), (5, (1,), 'Sab', 'Hari Buruh'), (5, (6,), 'Kam', 'Kenaikan Yesus Kristus'),
            (5, (17,), 'Sen', 'Iduladha 1448 H'), (5, (20,), 'Kam', 'Hari Raya Waisak'), (6, (1,), 'Sel', 'Hari Lahir Pancasila'),
            (6, (6,), 'Min', 'Tahun Baru Islam 1449 H'), (8, (15,), 'Min', 'Maulid Nabi Muhammad'),
            (8, (17,), 'Sel', 'Hari Kemerdekaan RI'), (12, (25,), 'Sab', 'Hari Raya Natal'),
            (12, (26,), 'Min', 'Isra Mikraj 1449 H'))
CONTACT = ('@ggsbeauty.hair.co', 'Reservasi WA 0823-4277-7723')
INFO = 'Buka setiap hari 09.00 – 21.00   ·   Jl. Cimanuk, Nazumi (seberang Barber GGS)'
PAPER, CARD, ROSE, WINE, GOLD, BLUSH = (253, 240, 243), (255, 250, 251), (194, 24, 91), (84, 16, 46), (201, 160, 92), (250, 214, 226)
LOGO_C, LOGO_R, LOGO_D = (309.55, 297.81), 167.3, 620
STRIP, RAD = 300, 61
TAGLINE = 'Grooming is Better'
ADDRESS = 'Jalan Cimanuk – Garut'           # printed under each brand's contacts in the two-brand footer
# two-brand version (with COLLAB): everything is lifted from the collab poster without its shadows or background photo
INK, GL, GOLD_D, BLUSH_T, SAND = (22, 23, 22), (232, 176, 70), (160, 121, 40), (255, 214, 226), (240, 224, 190)
HDR_ROWS, HDR_SCALE, COLLAB_PAPER = (110, 500), 1.3, (250, 242, 238)
HDR_DISC = (311.5, 317.5, 148)            # Beauty logo disc on the collab poster: centre and radius
MED = (1080, 2676, 181, 212)               # Book Now! medallion on the collab poster: centre, radius; printed radius
FOOT = 470                                 # footer height: rose scallops left, gold ribbon right
# services per brand, shown under the photos
SERVICES = (('Layanan Beauty', 'Nail Art · Haircut & Styling · Colouring · Creambath · Hair Treatment · Keratin · Massage · Totok Wajah · MeniPedi · Waxing · Bekam · Lulur & Masker · Treatment Anak'),
            ('Layanan Barber', 'Hair Cut · Keramas · Potong Kumis & Jenggot · Pijat Kepala · Facial · Creambath · Perming · Keratin Smoothing · Colouring · Highlight'))
PHOTO_Y, PHOTO_W, PHOTO_H = 930, 1900, 1500
# brand, Instagram, WhatsApp, pill colour, pill text colour
BRANDS = (('Beauty', '@ggsbeauty.hair.co', 'WA  0823-4277-7723', WINE, BLUSH_T),
          ('Barber', '@hairstudio.ggs.grt', 'WA  0813-3335-9200', INK, GL))

def braid(img, cx, y0, y1, hair, dark, light, bow, bow_dark):
    """A cute plait down one side: overlapping strands from y0 to y1, a bow on top and a tied tuft at the end."""
    w, h = 150 * S, (y1 - y0 + 260) * S
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    lw, lh = 84 * S, 126 * S                                 # one strand lobe, drawn upright then tilted
    lobe = Image.new('RGBA', (lw, lh), (0, 0, 0, 0)); ld = ImageDraw.Draw(lobe)
    ld.ellipse((0, 0, lw - 1, lh - 1), fill=dark); ld.ellipse((5 * S, 5 * S, lw - 5 * S, lh - 5 * S), fill=hair)
    ld.arc((18 * S, 18 * S, lw - 18 * S, lh - 18 * S), 35, 120, fill=light, width=5 * S)   # shine on the part that stays visible
    step, n = 62 * S, (y1 - y0 - 150) // 62
    top = 110 * S
    # tuft under the last strand, then the strands bottom-up so each one overlaps the one below
    ty = top + n * step + 30 * S
    d.polygon(((w / 2 - 30 * S, ty), (w / 2 + 30 * S, ty), (w / 2 + 46 * S, ty + 120 * S), (w / 2 + 14 * S, ty + 150 * S), (w / 2 - 12 * S, ty + 128 * S), (w / 2 - 44 * S, ty + 142 * S)), fill=hair, outline=dark, width=5 * S)
    for k in (-1, 1): d.line((w / 2 + k * 10 * S, ty + 26 * S, w / 2 + k * 18 * S, ty + 118 * S), fill=dark, width=3 * S)
    for i in range(n - 1, -1, -1):
        r = lobe.rotate(34 if i % 2 else -34, resample=Image.BICUBIC, expand=True)
        lay.alpha_composite(r, (round(w / 2 + (14 * S if i % 2 else -14 * S) - r.width / 2), round(top + i * step - 10 * S)))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((w / 2 - 36 * S, ty - 8 * S, w / 2 + 36 * S, ty + 22 * S), radius=15 * S, fill=bow, outline=bow_dark, width=4 * S)   # hair tie
    # bow on top: two loops, two tails, a knot
    by = 78 * S
    B = 1.3 * S
    for k in (-1, 1):
        d.polygon(((w / 2, by + 18 * B), (w / 2 + k * 30 * B, by + 92 * B), (w / 2 + k * 6 * B, by + 80 * B)), fill=bow, outline=bow_dark, width=4 * S)
        d.polygon(((w / 2, by), (w / 2 + k * 54 * B, by - 40 * B), (w / 2 + k * 56 * B, by + 38 * B)), fill=bow, outline=bow_dark, width=4 * S)
        d.line((w / 2 + k * 14 * B, by - 2 * B, w / 2 + k * 42 * B, by - 12 * B), fill=bow_dark, width=3 * S)
    d.ellipse((w / 2 - 20 * B, by - 20 * B, w / 2 + 20 * B, by + 20 * B), fill=bow, outline=bow_dark, width=4 * S)
    lay = lay.resize((w // S, h // S), Image.LANCZOS)
    img.paste(lay, (cx - w // S // 2, y0 - 110), lay)


def main():
    base_path, nail_path, fonts_dir, out = sys.argv[1:5]
    collab = sys.argv[5] if len(sys.argv) > 5 else None
    photo = sys.argv[6] if len(sys.argv) > 6 else None
    paper = COLLAB_PAPER if collab else PAPER
    base, nail = Image.open(base_path).convert('RGB'), Image.open(nail_path).convert('RGB')
    for m, ds, wd, _ in HOLIDAYS:   # the weekday in the decree must match the calendar
        assert DAYS[(datetime.date(YEAR, m, ds[0]).weekday() + 1) % 7] == wd, (m, ds)

    def font(size, weight=500, serif=False, italic=False):
        f = ImageFont.truetype(str(Path(fonts_dir) / ('playfair-italic.ttf' if italic else 'playfair.ttf' if serif else 'dmsans.ttf')), size)
        f.set_variation_by_axes([weight] if serif or italic else [14, weight])
        return f

    def logo_disc(size):   # the HD Beauty logo, cut round from the nail slide, no glow or shadow
        r = int(LOGO_R) + 2; cx, cy = round(LOGO_C[0]), round(LOGO_C[1])
        disc = nail.crop((cx - r, cy - r, cx + r, cy + r)).resize((size, size), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2))
        dm = Image.new('L', (size * S, size * S), 0)
        k = size * S * (LOGO_R - 1.5) / (2 * r); c = size * S / 2
        ImageDraw.Draw(dm).ellipse((c - k, c - k, c + k, c + k), fill=255)
        return disc, dm.resize((size, size), Image.LANCZOS)

    img = Image.new('RGB', (W, H), paper)
    src = Image.open(collab).convert('RGB') if collab else None
    fy = H - (FOOT if collab else STRIP)
    sm = Image.new('L', (W * S, H * S), 0); sd = ImageDraw.Draw(sm)
    if collab:
        # footer: rose scallops for Beauty on the left, gold ribbon for Barber on the right, flat colours without shadows
        half = W // 2
        n = round(half / (2 * RAD)); step = half / n
        sd.rectangle((0, fy * S, half * S, H * S), fill=255)
        for i in range(n + 1):
            x = i * step
            sd.ellipse(((x - step / 2) * S, (fy - step / 2) * S, (x + step / 2) * S, (fy + step / 2) * S), fill=255)
        sd.rectangle((half * S, 0, W * S, H * S), fill=0)
        rose = src.crop((0, 2879, 900, 2880)).resize((half, H), Image.BILINEAR)
        img.paste(rose, (0, 0), sm.resize((W, H), Image.LANCZOS).crop((0, 0, half, H)))
        gm = Image.new('L', (W, H + 600), 0)   # ribbon with a rounded shoulder: blur the polygon, then threshold it
        ImageDraw.Draw(gm).polygon([(half - 600, fy), (W - 330, fy), (W - 40, H + 600), (half - 600, H + 600)], fill=255)
        gm = gm.filter(ImageFilter.GaussianBlur(55)).point(lambda v: 255 if v > 127 else 0).filter(ImageFilter.GaussianBlur(1.5)).crop((half, 0, W, H))
        gold = src.crop((1270, 2845, 1880, 2846)).resize((W - half, H), Image.BILINEAR)
        img.paste(gold, (half, 0), gm)
    else:
        # footer strip in the poster's ribbon colours, scalloped like the feed footer
        grad = base.crop((0, 2879, 2160, 2880)).resize((W, H), Image.BILINEAR)
        sd.rectangle((0, fy * S, W * S, H * S), fill=255)
        n = round(W / (2 * RAD)); step = W / n
        for i in range(n + 1):
            x = i * step
            sd.ellipse(((x - step / 2) * S, (fy - step / 2) * S, (x + step / 2) * S, (fy + step / 2) * S), fill=255)
        img.paste(grad, (0, 0), sm.resize((W, H), Image.LANCZOS))
    d = ImageDraw.Draw(img)

    if collab:
        # header: wordmark and Barber logo keyed off the collab poster (colour or darkness), so its background photo
        # and drop shadows stay behind; the Beauty disc comes from the nail slide
        hdr = src.crop((0, HDR_ROWS[0], src.width, HDR_ROWS[1]))
        a = np.asarray(hdr, np.float32)
        chroma, lum = a.max(2) - a.min(2), a.mean(2)
        alpha = np.maximum(np.clip((chroma - 45) / 50, 0, 1), np.clip((150 - lum) / 70, 0, 1))
        yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
        dcx, dcy, dr = HDR_DISC[0], HDR_DISC[1] - HDR_ROWS[0], HDR_DISC[2]
        alpha[(xx - dcx) ** 2 + (yy - dcy) ** 2 < (dr + 60) ** 2] = 0
        size = (round(hdr.width * HDR_SCALE), round(hdr.height * HDR_SCALE))
        hm = Image.fromarray((alpha * 255).astype(np.uint8)).resize(size, Image.LANCZOS)
        hdr = hdr.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
        hx, hy = (W - size[0]) // 2, 60
        img.paste(hdr, (hx, hy), hm)
        ds = round(2 * dr * HDR_SCALE) + 8
        disc, dm = logo_disc(ds)
        img.paste(disc, (round(hx + dcx * HDR_SCALE - ds / 2), round(hy + dcy * HDR_SCALE - ds / 2)), dm)
        # title: KALENDER and the year in a rose-to-gold blend, tagline under it
        kf, yf, ty = font(84, 700), font(220, 700, True), 672
        kw, yw = d.textlength('K A L E N D E R', font=kf), d.textlength(str(YEAR), font=yf)
        x = (W - kw - 70 - yw) / 2
        d.text((x, ty), 'K A L E N D E R', font=kf, fill=INK, anchor='lm')
        tm = Image.new('L', (W, H), 0); ImageDraw.Draw(tm).text((x + kw + 70, ty - 14), str(YEAR), font=yf, fill=255, anchor='lm')
        t = np.clip((np.arange(W, dtype=np.float32) - (x + kw + 70)) / yw, 0, 1)[None, :, None]
        blend = (np.array(ROSE, np.float32) * (1 - t) + np.array(GOLD_D, np.float32) * t).astype(np.uint8)
        img.paste(Image.fromarray(np.repeat(blend, H, 0)), (0, 0), tm)
        d.line((180, ty, x - 90, ty), fill=ROSE, width=5); d.line((x + kw + 70 + yw + 90, ty, W - 180, ty), fill=GOLD_D, width=5)
        d.text((W / 2, 836), TAGLINE, font=font(80, 500, italic=True), fill=INK, anchor='mm')
    else:
        # header: logo disc, title and year
        disc, dm = logo_disc(LOGO_D)
        img.paste(disc, (230, 190), dm)
        d.line((960, 230, 960, 770), fill=GOLD, width=6)
        d.text((1080, 215), 'K A L E N D E R', font=font(104, 700), fill=WINE)
        d.text((1068, 800), str(YEAR), font=font(560, 700, True), fill=ROSE, anchor='ls')
        d.text((W - 230, 470), 'Beauty', font=font(330, 600, italic=True), fill=ROSE, anchor='rs')
        d.text((W - 236, 600), 'S A L O N   &   S P A', font=font(72, 600), fill=WINE, anchor='rs')
        d.text((W - 236, 760), TAGLINE, font=font(92, 500, italic=True), fill=WINE, anchor='rs')

    # twelve months, three per row; in the two-brand version the cards alternate Beauty rose and Barber black-gold
    red = {(m, x) for m, ds, _, _ in HOLIDAYS for x in ds}
    mx = 180
    if photo:
        # team photo on the left (cover-cropped, rounded, no shadow), the services of both brands on the right
        pg = 50
        ph = Image.open(photo).convert('RGB'); sc = max(PHOTO_W / ph.width, PHOTO_H / ph.height)
        ph = ph.resize((round(ph.width * sc) + 1, round(ph.height * sc) + 1), Image.LANCZOS)
        ox, oy = (ph.width - PHOTO_W) // 2, (ph.height - PHOTO_H) // 2
        pm = Image.new('L', (PHOTO_W * S, PHOTO_H * S), 0); ImageDraw.Draw(pm).rounded_rectangle((0, 0, PHOTO_W * S - 1, PHOTO_H * S - 1), radius=56 * S, fill=255)
        img.paste(ph.crop((ox, oy, ox + PHOTO_W, oy + PHOTO_H)), (mx, PHOTO_Y), pm.resize((PHOTO_W, PHOTO_H), Image.LANCZOS))
        # one column per brand beside the photo: a title pill, then every service in its own pill, stacked downwards
        sx, cg = mx + PHOTO_W + pg, 44; sw = (W - mx - sx - cg) // 2; sf, hh = font(44, 700), 136
        for i, ((name, text), (_, _, _, fill, ink2)) in enumerate(zip(SERVICES, BRANDS)):
            x0 = sx + i * (sw + cg); items = text.split(' · ')
            d.rounded_rectangle((x0, PHOTO_Y, x0 + sw, PHOTO_Y + hh), radius=hh // 2, fill=fill)
            d.text((x0 + sw / 2, PHOTO_Y + hh / 2 - 6), name, font=font(66, 700, True), fill=ink2, anchor='mm')
            pitch = (PHOTO_H - hh) / len(items); pill = pitch - 20
            for n, item in enumerate(items):
                y1 = PHOTO_Y + PHOTO_H - (len(items) - 1 - n) * pitch; y0 = y1 - pill
                assert d.textlength(item, font=sf) <= sw - 60, item
                d.rounded_rectangle((x0, y0, x0 + sw, y1), radius=pill / 2, fill=SAND if i else BLUSH_T, outline=GOLD_D if i else ROSE, width=4)
                d.text((x0 + sw / 2, (y0 + y1) / 2), item, font=sf, fill=INK if i else WINE, anchor='mm')
    cols, k = (4, .75) if photo else (3, 1)
    gap, mh = round(96 * k), round(860 * k); rg = round(70 * k)
    top = PHOTO_Y + PHOTO_H + 70 if photo else 920 if collab else 960
    mw = (W - 2 * mx - (cols - 1) * gap) // cols; cw = (mw - 80 * k) / 7
    Z = lambda v: round(v * k)
    cal = calendar.Calendar(firstweekday=6)
    for i in range(12):
        barber = bool(collab) and (i // cols + i % cols) % 2 == 1
        bar, title, edge, rule, num = (INK, GL, SAND, GOLD_D, INK) if barber else (ROSE, CARD, BLUSH, GOLD, WINE)
        x0, y0 = mx + (i % cols) * (mw + gap), top + (i // cols) * (mh + rg)
        d.rounded_rectangle((x0, y0, x0 + mw, y0 + mh), radius=Z(56), fill=CARD, outline=edge, width=5)
        d.rounded_rectangle((x0, y0, x0 + mw, y0 + Z(150)), radius=Z(56), fill=bar)
        d.rectangle((x0, y0 + Z(90), x0 + mw, y0 + Z(150)), fill=bar)
        d.text((x0 + mw / 2, y0 + Z(72)), MONTHS[i], font=font(Z(92), 700, True), fill=title, anchor='mm')
        for j, name in enumerate(DAYS):
            d.text((x0 + 40 * k + (j + .5) * cw, y0 + Z(212)), name, font=font(Z(46), 700), fill=ROSE if j == 0 else num, anchor='mm')
        d.line((x0 + Z(44), y0 + Z(256), x0 + mw - Z(44), y0 + Z(256)), fill=rule, width=4)
        for wk, week in enumerate(cal.monthdayscalendar(YEAR, i + 1)):
            for j, day in enumerate(week):
                if not day: continue
                px, py = x0 + 40 * k + (j + .5) * cw, y0 + Z(318) + wk * Z(92)
                hol = (i + 1, day) in red
                if hol: d.ellipse((px - Z(46), py - Z(44), px + Z(46), py + Z(48)), fill=BLUSH)
                d.text((px, py), str(day), font=font(Z(60), 800 if hol else 600), fill=ROSE if hol or j == 0 else num, anchor='mm')

    # holiday names, four columns
    ink = INK if collab else WINE
    ly = top + (12 // cols) * (mh + rg) + 10
    d.text((W / 2, ly), 'H A R I   L I B U R   N A S I O N A L', font=font(58, 700), fill=ink, anchor='mm')
    d.line((mx, ly, W / 2 - 640, ly), fill=ROSE if collab else GOLD, width=4); d.line((W / 2 + 640, ly, W - mx, ly), fill=GOLD_D if collab else GOLD, width=4)
    rows = -(-len(HOLIDAYS) // 4); colw = (W - 2 * mx) / 4
    for i, (m, ds, _, name) in enumerate(HOLIDAYS):
        x, y = mx + (i // rows) * colw, ly + (92 if collab else 100) + (i % rows) * (62 if collab else 82)
        date = ('–'.join(map(str, ds)) if len(ds) > 1 else str(ds[0])) + ' ' + SHORT[m - 1]
        d.text((x, y), date, font=font(50, 800), fill=ROSE, anchor='lm')
        d.text((x + 250, y), name, font=font(48, 500), fill=ink, anchor='lm')

    if collab:
        # footer content: Book Now! medallion lifted from the collab poster, one contact block per brand
        mcx, mcy, mr, pr = MED
        med = src.crop((mcx - mr, mcy - mr, mcx + mr, mcy + mr)).resize((2 * pr, 2 * pr), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
        mm = Image.new('L', (2 * pr * S, 2 * pr * S), 0); ImageDraw.Draw(mm).ellipse((3, 3, 2 * pr * S - 3, 2 * pr * S - 3), fill=255)
        cy = fy + FOOT // 2
        img.paste(med, (W // 2 - pr, cy - pr), mm.resize((2 * pr, 2 * pr), Image.LANCZOS))
        pf, wf, af = font(76, 700), font(76, 800), font(58, 600)
        for (name, ig, wa, fill, ink2), cx in zip(BRANDS, ((W // 2 - pr) / 2 + 20, W // 2 + pr + (W - 240 - W // 2 - pr) / 2)):
            w = d.textlength(ig, font=pf) + 150
            d.rounded_rectangle((cx - w / 2, fy + 84, cx + w / 2, fy + 218), radius=67, fill=fill)
            d.text((cx, fy + 148), ig, font=pf, fill=ink2, anchor='mm')
            d.text((cx, fy + 296), wa, font=wf, fill=fill, anchor='mm')
            d.text((cx, fy + 390), ADDRESS, font=af, fill=fill, anchor='mm')
    else:
        # contact pills and info line on the strip
        pf = font(74, 700); py = fy + 85
        ws = [d.textlength(t, font=pf) + 150 for t in CONTACT]; x = (W - sum(ws) - 110) / 2
        for t, w in zip(CONTACT, ws):
            d.rounded_rectangle((x, py - 68, x + w, py + 68), radius=68, fill=WINE)
            d.text((x + w / 2, py - 2), t, font=pf, fill=CARD, anchor='mm'); x += w + 110
        d.text((W / 2, py + 148), INFO, font=font(58, 600), fill=WINE, anchor='mm')
    if collab:
        # hair frame: a brown plait with a rose bow on the Beauty side, a black one with a gold bow on the Barber side
        braid(img, 90, 960, fy - 130, (140, 84, 52), (84, 44, 26), (196, 136, 92), (236, 96, 150), ROSE)
        braid(img, W - 90, 960, fy - 130, (58, 52, 50), INK, (120, 110, 104), GL, GOLD_D)
    img.save(out, dpi=(300, 300), optimize=True); print(out, img.size)

if __name__ == '__main__':
    main()
