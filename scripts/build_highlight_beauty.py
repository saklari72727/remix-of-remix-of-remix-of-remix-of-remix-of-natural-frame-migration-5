"""Build a 2160x2160 (1:1) Instagram highlight cover with a pop-out look: a 3D symbol (transparent
AI cutout, ICON) stands in a pale round window torn through a sheet in the Beauty footer pink (scalloped, with a lifted paper edge), its top
drawn over the rim and its base clipped by it, with a cast shadow, so it seems to come out of the
circle. Instagram shows a circle cut from the square, so the window nearly fills the inscribed circle and the
deep pink continues to the edges. Usage: build_highlight_beauty.py <icon.png> <out.png>"""
import math, os, sys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

ICON, OUTPUT = sys.argv[1:3]
W = 2160
RIM, PALE, EDGE = (216, 80, 133), (250, 214, 226), (255, 240, 245)   # footer pink, window pink, torn paper edge
CY, DISC_R, BUMPS = 1080, 935, 24             # window centre row, radius, scallop count
# Symbol height and top row; a wide symbol passes smaller values (hair dryer: 1500, 220; MeniPedi basin: 1650, 160; salon house: 1500, 170; massage: 1500, 170; make up: 1540, 150; grand opening: 1560, 150; profile logo, fully inside the window: 1550, 305).
ICON_H, ICON_TOP = int(os.environ.get('ICON_H', 1700)), int(os.environ.get('ICON_TOP', 125))
THICK = 26                                    # width of the torn paper edge
SAFE_R = 1060                                 # just inside the inscribed circle


def window(shrink):
    """Scalloped window mask (disc minus one round bump per scallop), drawn at 2x for smooth edges."""
    S = 2
    m = Image.new('L', (W * S, W * S), 0)
    d = ImageDraw.Draw(m)
    cx, cy, R = W * S / 2, CY * S, (DISC_R - shrink) * S
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=255)
    r = (math.pi * DISC_R / BUMPS + shrink) * S
    for i in range(BUMPS):
        a = 2 * math.pi * i / BUMPS
        x, y = cx + DISC_R * S * math.sin(a), cy - DISC_R * S * math.cos(a)
        d.ellipse((x - r, y - r, x + r, y + r), fill=0)
    return m.resize((W, W), Image.Resampling.LANCZOS)


def tint(img, colour, mask, strength):
    img.paste(Image.new('RGB', (W, W), colour), (0, 0), mask.point(lambda v: v * strength))


# The rim is a sheet torn open: deep pink face, a pale lifted paper edge, then the window behind it.
hole, deep = window(0), window(THICK)
canvas = Image.new('RGB', (W, W), RIM)
# Soft light on the sheet next to the tear, so the edge looks curled up toward the viewer.
tint(canvas, (240, 130, 170), ImageChops.multiply(hole.filter(ImageFilter.GaussianBlur(40)), ImageChops.invert(hole)), 0.9)
canvas.paste(Image.new('RGB', (W, W), EDGE), (0, 0), hole)
# The paper edge is lit from the top left and shaded at the bottom right.
band = ImageChops.subtract(hole, deep)
tint(canvas, (236, 170, 195), ImageChops.multiply(ImageChops.offset(deep, -14, -18).filter(ImageFilter.GaussianBlur(8)), band), 0.9)
canvas.paste(Image.new('RGB', (W, W), PALE), (0, 0), deep)
# The torn sheet's shadow falls into the window, so the window reads as far behind it.
inner = ImageChops.multiply(ImageChops.offset(ImageChops.invert(deep), 30, 40).filter(ImageFilter.GaussianBlur(34)), deep)
tint(canvas, (150, 40, 90), inner, 0.55)

icon = Image.open(ICON).convert('RGBA')
iw = round(icon.width * ICON_H / icon.height)
icon = icon.resize((iw, ICON_H), Image.Resampling.LANCZOS)
layer = Image.new('RGBA', (W, W), (0, 0, 0, 0))
layer.paste(icon, ((W - iw) // 2, ICON_TOP))
# Above the window's centre row the symbol covers the rim; below it only the window shows it.
clip = hole.copy()
ImageDraw.Draw(clip).rectangle((0, 0, W, CY), fill=255)
alpha = ImageChops.multiply(layer.getchannel('A'), clip)
shadow = ImageChops.multiply(ImageChops.offset(alpha, 30, 44).filter(ImageFilter.GaussianBlur(32)), clip)
tint(canvas, (120, 25, 70), shadow, 0.5)
canvas.paste(layer.convert('RGB'), (0, 0), alpha)

a = np.asarray(alpha) > 8
ys, xs = np.where(a)
print('symbol reach', round(float(np.hypot(xs - W / 2, ys - W / 2).max())), 'safe', SAFE_R)
canvas.save(OUTPUT, optimize=True)
print(OUTPUT, canvas.size)
