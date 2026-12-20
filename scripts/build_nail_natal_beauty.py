"""GGS Beauty Christmas "We are open" nail slide, 2160x2880: the full-frame nail identity
(logo, keylined Beauty wordmark, scalloped footer) from build_nail_beauty.py above its
`# --- pages` marker, over the owner's hands-on-tray photo whose nails were repainted by AI image editing to the owner's
reference Christmas design (French red tips, reindeer, tree, candy cane), enlarged by perbesar_foto.py
(vertical centering .3), with a Christmas garland along the top edge and a few drawn snowflakes by the hours.
Environment: as build_nail_beauty.py (BEAUTY_BASE, NAIL_LOGO_FROM, NAIL_FONTS), plus NATAL_PHOTO
(the enlarged 3:4 photo) and NATAL_GARLAND (the committed transparent garland cutout, top-left at 0,0).
Output directory is argv[1] and must end with a slash."""
import os, math
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_nail_beauty.py')).read()
exec(src.split('# --- pages')[0])

LINES = ('We are open', '09.00\u201321.00')
HOURS_AT = (400, 880)                       # empty marble left of the hand
FLAKES = [(120, 700, 46), (690, 720, 34), (95, 1120, 30), (700, 1125, 40), (400, 640, 26)]  # x, y, radius
PHOTO = os.environ.get('NATAL_PHOTO', '/tmp/natal/photo-x3.png')
GARLAND = os.environ.get('NATAL_GARLAND', 'src/assets/ggs-beauty-natal-rangkaian-cemara.png')

def snowflake(d, cx, cy, r):
    for k in range(6):
        a = math.radians(60 * k)
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line((cx, cy, ex, ey), fill=(255, 255, 255, 235), width=max(3, r // 9))
        for t in (.55, .8):
            px, py = cx + r * t * math.cos(a), cy + r * t * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.radians(55)
                d.line((px, py, px + r * .28 * math.cos(b), py + r * .28 * math.sin(b)), fill=(255, 255, 255, 235), width=max(3, r // 11))

img = ImageOps.fit(Image.open(PHOTO).convert('RGB'), (W, H), Image.LANCZOS, centering=(.5, .5))
y, cb, cr = img.convert('YCbCr').split()
img = Image.merge('YCbCr', (y.filter(ImageFilter.UnsharpMask(radius=.9, percent=100, threshold=2)), cb, cr)).convert('RGB')
garland = Image.open(GARLAND).convert('RGBA')
img.paste(garland, (0, 0), garland)
flakes = Image.new('RGBA', (W, H), (0, 0, 0, 0))
fd = ImageDraw.Draw(flakes)
for fx, fy, fr in FLAKES: snowflake(fd, fx, fy, fr)
glow = Image.new('RGBA', (W, H), INK + (255,))
glow.putalpha(flakes.getchannel('A').filter(ImageFilter.GaussianBlur(5)).point(lambda v: v * .55))
img.paste(glow, (0, 0), glow); img.paste(flakes, (0, 0), flakes)
img.paste(logo, LOGO_BOX, logo)
img.paste(word_keyline, WORD_POS, word_keyline)
img.paste(word_big, WORD_POS, word_big)
hl = hours_layer(LINES)
img.paste(hl, (0, 0), hl)
img.paste(base, (0, 0), pm)
out = f'{OUT}ggs-beauty-nail-art-natal-we-are-open.png'
img.save(out, optimize=True)
print(out, img.size)
