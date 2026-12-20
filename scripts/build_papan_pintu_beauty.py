"""Beauty door signs ("Ruang Terapis N", "Ruang Nail Art", "Ruang MeniPedi"), 30 x 12 cm at 300 dpi (3543x1417), one PNG per room plus a print PDF.
Usage: build_papan_pintu_beauty.py BASE NAIL_SLIDE FONTS_DIR OUTDIR ILLUSTRATION
BASE is the finished Beauty poster (paper and footer colours), NAIL_SLIDE a finished nail slide (HD logo disc),
ILLUSTRATION the AI nail-hand drawing on a plain pale background (asset ggs-beauty-ilustrasi-kuku.png).
"""
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageFilter

W, H, S = 3543, 1417, 2
# (big word, room number or None, file slug, big word size)
SIGNS = (('Terapis', 1, 'ruang-terapis-1', 400), ('Terapis', 2, 'ruang-terapis-2', 400), ('Terapis', 3, 'ruang-terapis-3', 400),
         ('Nail Art', None, 'ruang-nail-art', 420), ('MeniPedi', None, 'ruang-menipedi', 340))
NAME, BRAND = 'R U A N G', 'G G S   B E A U T Y   ·   S A L O N   &   S P A'
PAPER, ROSE, WINE, GOLD = (253, 240, 243), (194, 24, 91), (84, 16, 46), (201, 160, 92)
LOGO_C, LOGO_R, LOGO_D = (309.55, 297.81), 167.3, 600   # HD logo circle on the nail slide, printed size
STRIP, RAD = 175, 48                                      # scalloped footer strip

def main():
    base_path, nail_path, fonts_dir, outdir, illo_path = sys.argv[1:6]
    base, nail = Image.open(base_path).convert('RGB'), Image.open(nail_path).convert('RGB')

    def font(size, weight=500, serif=False):
        f = ImageFont.truetype(str(Path(fonts_dir) / ('playfair.ttf' if serif else 'dmsans.ttf')), size)
        f.set_variation_by_axes([weight] if serif else [14, weight])
        return f

    # logo disc, cut round and enlarged once
    r = int(LOGO_R) + 2; cx, cy = round(LOGO_C[0]), round(LOGO_C[1])
    disc = nail.crop((cx - r, cy - r, cx + r, cy + r)).resize((LOGO_D, LOGO_D), Image.LANCZOS)
    disc = disc.filter(ImageFilter.UnsharpMask(1.6, 70, 2))
    dm = Image.new('L', (LOGO_D * S, LOGO_D * S), 0)
    k = LOGO_D * S * (LOGO_R - 1.5) / (2 * r); c = LOGO_D * S / 2
    ImageDraw.Draw(dm).ellipse((c - k, c - k, c + k, c + k), fill=255)
    dm = dm.resize((LOGO_D, LOGO_D), Image.LANCZOS)

    # footer strip: the poster's ribbon colours, scalloped like the feed footer
    grad = base.crop((0, 2879, 2160, 2880)).resize((W, H), Image.BILINEAR)
    fy = H - STRIP
    sm = Image.new('L', (W * S, H * S), 0); sd = ImageDraw.Draw(sm)
    sd.rectangle((0, fy * S, W * S, H * S), fill=255)
    n = round(W / (2 * RAD)); step = W / n
    for i in range(n + 1):
        x = i * step
        sd.ellipse(((x - step / 2) * S, (fy - step / 2) * S, (x + step / 2) * S, (fy + step / 2) * S), fill=255)
    sm = sm.resize((W, H), Image.LANCZOS)

    # nail illustration (plain pale background keyed out), used on signs without a number
    il = Image.open(illo_path).convert('RGB').crop((300, 40, 740, 970))
    bg = il.getpixel((5, 5))
    dist = ImageChops.difference(il, Image.new('RGB', il.size, bg)).convert('L', matrix=(1, 1, 1, 0))
    hand = il.convert('RGBA'); hand.putalpha(dist.point(lambda v: max(0, min(255, (v - 14) * 9))).filter(ImageFilter.GaussianBlur(.7)))
    hand = hand.resize((round(il.width * 1040 / il.height), 1040), Image.LANCZOS)

    pages = []
    for kind, room, slug, size in SIGNS:
        img = Image.new('RGB', (W, H), PAPER)
        img.paste(grad, (0, 0), sm)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((55, 55, W - 55, fy - RAD - 50), radius=70, outline=GOLD, width=7)
        mid = (fy - RAD) // 2 + 5
        img.paste(disc, (250, mid - LOGO_D // 2), dm)
        d.line((1010, mid - 300, 1010, mid + 300), fill=GOLD, width=6)
        tx = 1140
        d.text((tx + 6, mid - 345), NAME, font=font(110, 700), fill=WINE)
        d.text((tx - 8, mid + 150), kind, font=font(size, 700, True), fill=ROSE, anchor='ls')
        d.text((tx + 6, mid + 290), BRAND, font=font(50, 600), fill=WINE)
        if room is not None:
            # room number in a wine disc with a gold ring
            nr, nx = 300, W - 520
            big = Image.new('L', (4 * nr * S // 2, 4 * nr * S // 2), 0)
            ImageDraw.Draw(big).ellipse((0, 0, big.width - 1, big.height - 1), fill=255)
            ring = big.resize((2 * nr + 44, 2 * nr + 44), Image.LANCZOS); core = big.resize((2 * nr, 2 * nr), Image.LANCZOS)
            img.paste(GOLD, (nx - nr - 22, mid - nr - 22), ring)
            img.paste(PAPER, (nx - nr - 12, mid - nr - 12), big.resize((2 * nr + 24, 2 * nr + 24), Image.LANCZOS))
            img.paste(WINE, (nx - nr, mid - nr), core)
            ImageDraw.Draw(img).text((nx, mid - 18), str(room), font=font(430, 700, True), fill=PAPER, anchor='mm')
        else:
            # no number: the nail illustration rises from the frame's bottom edge
            bottom = fy - RAD - 50
            img.paste(hand, (W - 560 - hand.width // 2, bottom - hand.height + 45), hand)
            d.rectangle((60, bottom - 3, W - 60, bottom + 60), fill=PAPER)
            img.paste(grad, (0, 0), sm)
            d.rounded_rectangle((55, 55, W - 55, bottom), radius=70, outline=GOLD, width=7)
        out = Path(outdir) / f'ggs-beauty-papan-{slug}.png'
        img.save(out, dpi=(300, 300), optimize=True); pages.append(img); print(out, img.size)
    pages[0].save(Path(outdir) / 'ggs-beauty-papan-ruangan.pdf', save_all=True, append_images=pages[1:], resolution=300)

if __name__ == '__main__':
    main()
