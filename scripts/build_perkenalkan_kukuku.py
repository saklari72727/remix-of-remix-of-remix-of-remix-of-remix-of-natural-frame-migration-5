"""GGS Beauty feed slide introducing the Ku Kuku nail logo, 2160x2880: Beauty logo and wordmark on
plain paper, TITLE, the Ku Kuku logo (white-background PNG, multiplied onto the paper so no white
box shows), a pill with SUBLINE and the scalloped contact footer. Environment as
build_nail_beauty.py (BEAUTY_BASE, NAIL_LOGO_FROM, NAIL_FONTS).
Usage: build_perkenalkan_kukuku.py OUT.png KUKUKU_LOGO.png"""
import os, sys
OUTPUT, MARK = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], os.path.dirname(OUTPUT) + '/nail-frame/']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_nail_beauty.py')).read().split('# --- pages')[0])
from PIL import ImageChops

TITLE, SUBLINE = 'Perkenalkan', 'Nail Art by GGS Beauty'
TITLE_Y, MARK_Y, MARK_H, PILL_Y = 670, 820, 1440, 2395

img = Image.new('RGB', (W, H), PAPER)
img.paste(logo, LOGO_BOX, logo)
img.paste(word_big, WORD_POS, word_big)
d = ImageDraw.Draw(img)
f1 = ImageFont.truetype(FONTS + 'PlayfairDisplay-Italic.ttf', 210); f1.set_variation_by_axes([700])
f2 = ImageFont.truetype(FONTS + 'Nunito.ttf', 72); f2.set_variation_by_axes([800])
d.text((W // 2, TITLE_Y), TITLE, font=f1, fill=INK, anchor='mm')

mark = Image.open(MARK).convert('RGB')
box = ImageChops.difference(mark, Image.new('RGB', mark.size, 'white')).convert('L').point(lambda v: 255 if v > 12 else 0).getbbox()
mark = mark.crop(box)
mark = mark.point(lambda v: min(255, round(v * 255 / 250)))   # the logo's paper is 253-254, not 255: lift it so no box shows
mark = mark.resize((round(mark.width * MARK_H / mark.height), MARK_H), Image.LANCZOS)
x = (W - mark.width) // 2
area = (x, MARK_Y, x + mark.width, MARK_Y + MARK_H)
img.paste(ImageChops.multiply(img.crop(area), mark), area)

sw = d.textlength(SUBLINE, font=f2)
d.rounded_rectangle((W / 2 - sw / 2 - 70, PILL_Y - 58, W / 2 + sw / 2 + 70, PILL_Y + 58), radius=58, fill=INK)
d.text((W // 2, PILL_Y), SUBLINE, font=f2, fill='white', anchor='mm')
img.paste(base, (0, 0), pm)
img.save(OUTPUT, optimize=True)
