"""GGS Beauty x GGS Barber "We Are Open" poster, 2160x2880: one card per brand with a photo of its room, the day and
the opening hours, under the lifted header and two-brand footer (build_contact_center_collab.py above its
"# --- content" marker). Run with COLLAB_DIR holding collab.png, fonts/ and the two room photos named in BRANDS."""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_contact_center_collab.py')).read().split('# --- content')[0])
KICKER, TITLE, SUB = 'J A M   B U K A', 'We Are Open', 'Kami tunggu kedatangan Anda'
# brand, tagline, day, hours, photo file, photo vertical centering (0 top, 1 bottom), main colour, accent, text on main colour
BRANDS = [('GGS Beauty', 'S A L O N   &   S P A', 'SETIAP HARI', '09.00 – 21.00', 'beauty.jpg', .43, WINE, ROSE, BLUSH),
          ('GGS Barber', 'B A R B E R   H A I R S T U D I O', 'MINGGU', '08.00 – 22.00', 'barber.jpg', .84, INK, GOLD, GL)]
d = ImageDraw.Draw(img)
kf = F('dmsans', 46, 700); kw = d.textlength(KICKER, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 598, CX + kw / 2 + 62, 694), radius=48, fill=INK); d.text((CX, 646), KICKER, font=kf, fill=BLUSH, anchor='mm')
tf = F('playfair', 230, 700); tw = d.textlength(TITLE, font=tf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((CX, 870), TITLE, font=tf, fill=255, anchor='mm')
img.paste(hgrad([ROSE, (190, 70, 70), GOLD], [0, .5, 1], CX - tw / 2, CX + tw / 2), (0, 0), tl)
d = ImageDraw.Draw(img)
d.line((CX - 420, 1036, CX - 60, 1036), fill=ROSE, width=6); d.line((CX + 60, 1036, CX + 420, 1036), fill=GOLD, width=6)
d.regular_polygon((CX, 1036, 22), 4, rotation=45, fill=INK)
d.text((CX, 1120), SUB, font=F('dmsans', 60, 600), fill=INK, anchor='mm')
CY0, CY1, PH = 1220, 2420, 700
for i, (brand, tag, day, hours, photo, cen, main, acc, on) in enumerate(BRANDS):
    x0, x1 = (110, 1050) if i == 0 else (1110, 2050); cx = (x0 + x1) // 2; w = x1 - x0
    cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).rounded_rectangle((x0, CY0, x1, CY1), radius=70, fill=255)
    shadow(img, cm, (0, 22), 38, .35)
    card = Image.new('RGB', (W, H), CARD)
    p = Image.open(DIR + photo).convert('RGB'); ph = round(p.width * PH / w); top = round((p.height - ph) * cen)
    card.paste(p.crop((0, top, p.width, top + ph)).resize((w, PH), Image.LANCZOS), (x0, CY0))        # one resize, full photo width
    img.paste(card, (0, 0), cm); d = ImageDraw.Draw(img)
    d.rectangle((x0, CY0 + PH, x1, CY0 + PH + 10), fill=acc)
    d.rounded_rectangle((x0, CY0, x1, CY1), radius=70, outline=acc, width=7)
    d.text((cx, CY0 + 808), brand, font=F('playfair', 112, 700), fill=main, anchor='mm')
    d.text((cx, CY0 + 900), tag, font=F('dmsans', 32, 700), fill=acc, anchor='mm')
    df = F('dmsans', 50, 700); dt = ' '.join(day.replace(' ', '  ')); dw = d.textlength(dt, font=df)
    d.rounded_rectangle((cx - dw / 2 - 60, CY0 + 950, cx + dw / 2 + 60, CY0 + 1046), radius=48, fill=main)
    d.text((cx, CY0 + 998), dt, font=df, fill=on, anchor='mm')
    d.text((cx, CY0 + 1122), hours, font=F('righteous', 104), fill=main, anchor='mm')
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'buka.png', optimize=True)
