"""Beauty recruitment feed PNG; reuse the original header and contact ribbon.
Usage: build_loker_beauty.py BASE PHOTO FONTS_DIR OUTPUT
PHOTO is the owner's salon photo, processed through beauty_light.py.
"""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

W, H = 2160, 2880
PAPER, ROSE, WINE, LIGHT = (253, 240, 243), (194, 24, 91), (84, 16, 46), (255, 255, 255)
REQUIREMENTS = (
    'Jujur, disiplin & bertanggung jawab',
    'Ramah & komunikatif dengan pelanggan',
    'Menjaga kebersihan diri & area kerja',
    'Mampu bekerja sama dalam tim',
)

def main():
    base_path, photo_path, fonts_dir, output = sys.argv[1:5]
    base = Image.open(base_path).convert('RGB')
    img = Image.new('RGB', (W, H), PAPER)
    img.paste(base.crop((0, 0, W, 500)), (0, 0))
    d = ImageDraw.Draw(img)

    def font(size, weight=500, serif=False):
        f = ImageFont.truetype(str(Path(fonts_dir) / ('playfair.ttf' if serif else 'dmsans.ttf')), size)
        f.set_variation_by_axes([weight] if serif else [14, weight])
        return f

    photo = ImageOps.fit(Image.open(photo_path).convert('RGB'), (960, 1070), Image.LANCZOS, centering=(.5, .33))
    y, cb, cr = photo.convert('YCbCr').split()
    photo = Image.merge('YCbCr', (y.filter(ImageFilter.UnsharpMask(.9, 90, 2)), cb, cr)).convert('RGB')
    img.paste(photo, (1080, 560))
    d.rectangle((1080, 1586, 2040, 1630), fill=ROSE)
    d.text((140, 590), 'LOWONGAN KERJA', font=font(62, 700), fill=WINE)
    d.text((130, 715), 'Terapis', font=font(174, 700, True), fill=ROSE)
    d.text((130, 935), 'Cewek', font=font(174, 700, True), fill=WINE)
    d.text((140, 1220), 'Berpengalaman', font=font(73, 700), fill=WINE)
    d.text((140, 1320), 'di bidang salon & spa', font=font(62), fill=WINE)
    d.text((140, 1490), 'GGS Beauty · Salon & Spa', font=font(49, 600), fill=ROSE)

    d.rectangle((0, 1720, W, 2310), fill=WINE)
    d.text((140, 1785), 'KUALIFIKASI LAINNYA', font=font(53, 700), fill=PAPER)
    for i, text in enumerate(REQUIREMENTS):
        cy = 1915 + i * 91
        d.line((145, cy + 31, 160, cy + 46, 190, cy + 14), fill=PAPER, width=7)
        d.text((235, cy), text, font=font(61, 500), fill=LIGHT)

    d.text((140, 2350), 'Kirim CV & pengalaman kerja via WhatsApp', font=font(62, 700), fill=WINE)
    d.text((140, 2450), '0823-4277-7723', font=font(87, 700), fill=ROSE)

    # Original scalloped ribbon, pixel-for-pixel, without a new shadow.
    fy, radius = round(1253.5 * W / 1050) + 20, 54
    mask = Image.new('L', (W * 2, H * 2), 0)
    md = ImageDraw.Draw(mask)
    md.rectangle((0, fy * 2, W * 2, H * 2), fill=255)
    for x in range(-radius, W + 2 * radius, 2 * radius):
        md.ellipse(((x - radius) * 2, (fy - radius) * 2, (x + radius) * 2, (fy + radius) * 2), fill=255)
    img.paste(base, (0, 0), mask.resize((W, H), Image.LANCZOS))
    img.save(output, optimize=True)
    img.resize((900, 1200), Image.LANCZOS).save(str(Path(output).with_name('preview.png')))
    print(output, img.size)

if __name__ == '__main__':
    main()