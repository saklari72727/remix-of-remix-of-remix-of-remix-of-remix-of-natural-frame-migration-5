"""GGS Beauty hair feed slide with two photos in one design, 2160x2880: Beauty logo and wordmark on
plain paper, "We are open" with the opening hours, two rounded photo cards side by side and the
scalloped contact footer. Photos are 3:4 PNGs already passed through scripts/beauty_light.py and
scripts/perbesar_foto.py. Environment as build_nail_beauty.py (BEAUTY_BASE, NAIL_LOGO_FROM, NAIL_FONTS).
Usage: build_hair_duo_beauty.py OUT.png LEFT.png RIGHT.png"""
import os, sys
OUTPUT, SHOTS = sys.argv[1], sys.argv[2:4]
sys.argv = [sys.argv[0], os.path.dirname(OUTPUT) + '/nail-frame/']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_nail_beauty.py')).read().split('# --- pages')[0])
from pertajam_foto import tajam

TITLE, HOURS_TEXT = 'We are open', 'Setiap hari  09.00 \u2013 21.00'
GOLD = (177, 137, 91)
CARD_Y, CARD_W, CARD_H, GAP, RADIUS = 900, 950, 1600, 60, 80
CENTER_X = (.56, .58)      # horizontal centre of the hair in each photo

img = Image.new('RGB', (W, H), PAPER)
img.paste(logo, LOGO_BOX, logo)
img.paste(word_big, WORD_POS, word_big)
d = ImageDraw.Draw(img)
f1 = ImageFont.truetype(FONTS + 'PlayfairDisplay-Italic.ttf', 200); f1.set_variation_by_axes([700])
f2 = ImageFont.truetype(FONTS + 'Nunito.ttf', 72); f2.set_variation_by_axes([800])
d.text((W // 2, 615), TITLE, font=f1, fill=INK, anchor='mm')
hw = d.textlength(HOURS_TEXT, font=f2)
d.rounded_rectangle((W / 2 - hw / 2 - 70, 730, W / 2 + hw / 2 + 70, 846), radius=58, fill=INK)
d.text((W // 2, 788), HOURS_TEXT, font=f2, fill='white', anchor='mm')
S = 2
cm = Image.new('L', (CARD_W * S, CARD_H * S), 0)
ImageDraw.Draw(cm).rounded_rectangle((0, 0, CARD_W * S - 1, CARD_H * S - 1), radius=RADIUS * S, fill=255)
cm = cm.resize((CARD_W, CARD_H), Image.LANCZOS)
x = (W - 2 * CARD_W - GAP) // 2
for shot, cx in zip(SHOTS, CENTER_X):
    photo = ImageOps.fit(Image.open(shot).convert('RGB'), (CARD_W, CARD_H), method=Image.Resampling.LANCZOS, centering=(cx, .5))
    img.paste(tajam(photo, 1.2, 50, 2), (x, CARD_Y), cm)
    ImageDraw.Draw(img).rounded_rectangle((x - 4, CARD_Y - 4, x + CARD_W + 3, CARD_Y + CARD_H + 3), radius=RADIUS + 4, outline=GOLD, width=6)
    x += CARD_W + GAP
img.paste(base, (0, 0), pm)
img.save(OUTPUT, optimize=True)
