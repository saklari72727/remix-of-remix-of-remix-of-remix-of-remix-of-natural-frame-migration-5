"""Restrained luminance-only sharpening of the photo area of a finished poster (colours untouched, drawn text left alone).
Usage: pertajam_foto.py <in.png> <out.png> x0 y0 x1 y1  — the box is the photo area; its edge is feathered into the rest."""
import sys
from PIL import Image, ImageDraw, ImageFilter

def tajam(im, radius=1.6, percent=70, threshold=2):
    y, cb, cr = im.convert('YCbCr').split()
    return Image.merge('YCbCr', (y.filter(ImageFilter.UnsharpMask(radius, percent, threshold)), cb, cr)).convert('RGB')

if __name__ == '__main__':
    src, out = sys.argv[1:3]; box = tuple(int(v) for v in sys.argv[3:7])
    im = Image.open(src).convert('RGB'); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rectangle(box, fill=255)
    im.paste(tajam(im), (0, 0), m.filter(ImageFilter.GaussianBlur(6))); im.save(out, optimize=True)
