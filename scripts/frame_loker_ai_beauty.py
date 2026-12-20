"""Place native AI recruitment artwork between exact original Beauty branding.
Usage: frame_loker_ai_beauty.py BASE AI OUTPUT
No text is repainted and the AI image is never enlarged.
"""
import sys
from PIL import Image, ImageDraw

def frame(base, artwork):
    img = base.copy().convert('RGB')
    # The original header and footer remain at their original coordinates.
    ImageDraw.Draw(img).rectangle((0, 500, 2159, 2550), fill=(253, 240, 243))
    # Remove the generated Beauty sign; preserve the employee and complete board.
    photo = artwork.crop((0, 255, artwork.width, artwork.height))
    img.paste(photo, ((2160 - photo.width) // 2, 620))
    fy, radius = round(1253.5 * 2160 / 1050) + 20, 54
    mask = Image.new('L', (2160 * 2, 2880 * 2), 0)
    d = ImageDraw.Draw(mask)
    d.rectangle((0, fy * 2, 4320, 5760), fill=255)
    for x in range(-radius, 2160 + 2 * radius, 2 * radius):
        d.ellipse(((x-radius)*2, (fy-radius)*2, (x+radius)*2, (fy+radius)*2), fill=255)
    img.paste(base, (0, 0), mask.resize(img.size, Image.Resampling.LANCZOS))
    return img

if __name__ == '__main__':
    base, artwork = (Image.open(p).convert('RGB') for p in sys.argv[1:3])
    result = frame(base, artwork)
    result.save(sys.argv[3], optimize=True)
    result.resize((750, 1000), Image.Resampling.LANCZOS).save('/tmp/loker-ai/frame-preview.png')