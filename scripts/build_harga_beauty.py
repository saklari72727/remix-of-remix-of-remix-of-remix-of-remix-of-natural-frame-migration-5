"""GGS Beauty and GGS Cowok promo price slides, 2160x2880, one per category tab: normal price struck through, promo price beside it.
Data and the discount rule live in harga_promo.py. The slides are posted together with GGS Cowok, so they wear the shared
collab frame from build_libur_collab.py (same header and footer as the promo cover), with the photos veiled to a faint texture.
When the frame inputs are gone, set HARGA_BASE to a folder of finished slides (1.png .. 7.png, cowok1.png ..) and HARGA_FONTS to the
Google Fonts variable TTFs: each slide is then lifted from its finished PNG and only the price card is repainted (same card size required)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from harga_promo import SLIDES, SLIDES_COWOK, promo_baris, DISKON, DISKON_COWOK, DISKON_BEAUTY, DISKON_NATARU_BEAUTY, DISKON_NATARU_COWOK

VEIL = [0, 1, 1.1, 1.2, 2]                           # keep the whole page under the paper veil: prices need a calm background
BASE, FONTS2 = os.environ.get('HARGA_BASE'), os.environ.get('HARGA_FONTS', '')
if BASE:
    from PIL import Image, ImageDraw, ImageFont
    W, H, CX, G = 2160, 2880, 1080, '/tmp/'
    WINE, ROSE, BLUSH, INK, GL = (84, 16, 46), (194, 24, 91), (255, 214, 226), (22, 23, 22), (232, 176, 70)
    def F(pat, s):                                   # same names as the woff2 files, served from the variable TTFs
        fam, wt, style = pat.rsplit('-', 2)
        f = ImageFont.truetype(FONTS2 + ('dmsans' if fam == 'dm-sans' else 'playfair-italic' if style == 'italic' else 'playfair') + '.ttf', s)
        f.set_variation_by_axes([14, int(wt)] if fam == 'dm-sans' else [int(wt)]); return f
    def shadow(*a): pass                             # the finished slide already carries the card shadow
else:
    exec(open(os.path.join(HERE, 'build_libur_collab.py')).read().split('# --- content')[0])
    FRAME = img
# one look per brand on the shared frame: Beauty in rose, Cowok in ink and gold
BEAUTY_T = dict(title='Harga Promo Beauty', acc=ROSE, text=WINE, soft=(150, 112, 122), badge=BLUSH, line=(246, 196, 214), row=(250, 226, 234),
                strike=(214, 72, 128), card=(255, 252, 253), tab=(255, 250, 252), tab_line=(240, 178, 202), on=ROSE, on_text=(255, 255, 255))
COWOK_T = dict(title='Harga Promo Barber', acc=(150, 106, 24), text=INK, soft=(128, 116, 100), badge=GL, line=(226, 198, 140), row=(240, 228, 204),
               strike=(176, 130, 44), card=(255, 253, 248), tab=(255, 252, 244), tab_line=(222, 196, 140), on=INK, on_text=GL)
DESC = 1.62                                          # a row with a second line is this many rows tall

def slide(slides, T, i, disc):                       # disc: section title -> discount, for sections that differ from DISKON
    img = Image.open(f'{BASE}{PRE}{i + 1}.png').convert('RGB') if BASE else FRAME.copy(); d = ImageDraw.Draw(img)
    tabs = [t for t, _ in slides]; tab, sections = slides[i]
    if not BASE:
        d.text((CX, 560), T['title'], font=F('playfair-display-500-italic', 108), fill=T['text'], anchor='mm')
        bt = ('HAIR CUT & PAKET DISKON 20%   ·   LAINNYA 50%' if T is COWOK_T else 'ALL TREATMENT DISKON 50%') + '   ·   SABTU & MINGGU, 12 – 13 DES 2026'
        bf = F('dm-sans-700-normal', 40)
        while d.textlength(bt, font=bf) > 1740: bf = F('dm-sans-700-normal', bf.size - 1)
        bw = d.textlength(bt, font=bf)
        d.rounded_rectangle((CX - bw / 2 - 56, 640, CX + bw / 2 + 56, 724), radius=42, fill=INK)
        d.text((CX, 682), bt, font=bf, fill=T['badge'], anchor='mm')
        # tabs
        tf = F('dm-sans-700-normal', 46); pad, gap = 36, 16
        ws = [d.textlength(t, font=tf) + 2 * pad for t in tabs]
        x = CX - (sum(ws) + gap * (len(ws) - 1)) / 2; ty0, ty1 = 770, 862
        for j, (t, w) in enumerate(zip(tabs, ws)):
            on = j == i
            d.rounded_rectangle((x, ty0, x + w, ty1), radius=46, fill=T['on'] if on else T['tab'], outline=T['on'] if on else T['tab_line'], width=4)
            d.text((x + w / 2, (ty0 + ty1) / 2), t, font=tf, fill=T['on_text'] if on else T['soft'], anchor='mm')
            if on: d.polygon([(x + w / 2 - 22, ty1 - 1), (x + w / 2 + 22, ty1 - 1), (x + w / 2, ty1 + 24)], fill=T['on'])
            x += w + gap
    # price card
    wt = lambda r: DESC if len(r) > 2 else 1
    nrows = sum(wt(r) for _, rows in sections for r in rows); nsec = len(sections)
    cx0, cx1, cy0, avail = 110, 2050, 920, 1520
    HH, PADV = 104, 36
    rh = min(112, (avail - 2 * PADV - nsec * HH) / nrows)
    ch = round(2 * PADV + nsec * HH + nrows * rh)
    cy0 += (avail - ch) // 2 if ch < avail - 200 else 0          # short lists sit centred in the free area
    cy0 = min(cy0, 1010)
    if BASE: assert img.getpixel((cx0 + 1, cy0 + ch // 2)) == T['line'] and img.getpixel((CX, cy0 + ch - 2)) == T['line'], 'card size changed'
    cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).rounded_rectangle((cx0, cy0, cx1, cy0 + ch), radius=64, fill=255)
    shadow(img, cm, (0, 18), 34, .22)
    d = ImageDraw.Draw(img); d.rounded_rectangle((cx0, cy0, cx1, cy0 + ch), radius=64, fill=T['card'], outline=T['line'], width=4)
    xl, xn, xp = cx0 + 76, 1520, cx1 - 76
    ns = round(min(56, rh * .62)); nf = F('dm-sans-600-normal', ns)
    of_ = F('dm-sans-500-normal', round(ns * .78)); pf = F('dm-sans-700-normal', round(ns * 1.04))
    y = cy0 + PADV
    for title, rows in sections:
        dk = disc.get(title, DISKON_NATARU_BEAUTY if T is BEAUTY_T else DISKON_NATARU_COWOK)
        d.text((xl, y + HH * .56), title, font=F('playfair-display-700-normal', 58), fill=T['text'], anchor='lm')
        if dk:
            d.text((xn, y + HH * .6), 'NORMAL', font=F('dm-sans-700-normal', 30), fill=T['soft'], anchor='rm')
            d.text((xp, y + HH * .6), f'PROMO {round(dk * 100)}%', font=F('dm-sans-700-normal', 30), fill=T['acc'], anchor='rm')
        else: d.text((xp, y + HH * .6), 'HARGA NORMAL  ·  TIDAK TERMASUK PROMO', font=F('dm-sans-700-normal', 30), fill=T['soft'], anchor='rm')
        y += HH
        d.line((xl, y - 10, xp, y - 10), fill=T['line'], width=4)
        for k, r in enumerate(rows):
            name, normal = r[0], r[1]; h = rh * wt(r)
            my = y + h / 2
            if k: d.line((xl, y, xp, y), fill=T['row'], width=3)
            promo = promo_baris(name, normal, dk)
            ow, pw = (d.textlength(normal, font=of_), d.textlength(promo, font=pf)) if promo else (d.textlength('TIDAK DISKON', font=F('dm-sans-700-normal', 30)) if dk else 0, d.textlength(normal, font=pf))
            xo = min(xn, xp - pw - 60)                             # wide price ranges push the normal price left
            main, _, sub = name.partition(' · ')
            f2 = nf; room = xo - ow - 50 - xl
            while d.textlength(name.replace(' · ', '   '), font=f2) > room: f2 = F('dm-sans-600-normal', f2.size - 2)
            ny = my - ns * .5 if len(r) > 2 else my
            d.text((xl, ny), main, font=f2, fill=T['text'], anchor='lm')
            if sub: d.text((xl + d.textlength(main + '  ', font=f2), ny + 2), sub, font=F('dm-sans-500-normal', round(f2.size * .78)), fill=T['soft'], anchor='lm')
            if len(r) > 2:
                f3 = F('dm-sans-500-normal', round(ns * .7))
                while d.textlength(r[2], font=f3) > room: f3 = F('dm-sans-500-normal', f3.size - 2)
                d.text((xl, my + ns * .56), r[2], font=f3, fill=T['soft'], anchor='lm')
            if promo:
                d.text((xo, my), normal, font=of_, fill=T['soft'], anchor='rm')
                d.line((xo - ow - 8, my + 2, xo + 8, my + 2), fill=T['strike'], width=max(3, ns // 14))
                d.text((xp, my), promo, font=pf, fill=T['acc'], anchor='rm')
            else:                                                  # sold at the normal price: no strike, no promo price
                if dk: d.text((xo, my), 'TIDAK DISKON', font=F('dm-sans-700-normal', 30), fill=T['soft'], anchor='rm')
                d.text((xp, my), normal, font=pf, fill=T['text'], anchor='rm')
            y += h
    # closing line under the card
    if 2480 - (cy0 + ch) > 150:
        d.text((CX, (cy0 + ch + 2490) / 2), 'Booking sebelum penuh', font=F('playfair-display-500-italic', 64), fill=T['text'], anchor='mm')
    return img

out = sys.argv[1] if len(sys.argv) > 1 else G + 'harga/'
os.makedirs(out, exist_ok=True)
for PRE, slides, T, disc in (('', SLIDES, BEAUTY_T, DISKON_BEAUTY), ('cowok', SLIDES_COWOK, COWOK_T, DISKON_COWOK)):
    pre = PRE
    for i in range(len(slides)):
        if BASE and not os.path.exists(f'{BASE}{PRE}{i + 1}.png'): continue
        im = slide(slides, T, i, disc); im.save(f'{out}{pre}{i + 1}.png', optimize=True)
        im.resize((900, 1200), Image.LANCZOS).save(f'{out}p{pre}{i + 1}.jpg', quality=85)
