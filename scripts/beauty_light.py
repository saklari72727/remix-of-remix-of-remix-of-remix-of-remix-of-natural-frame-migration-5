"""Beauty-light pass for the owner's salon photos: crops the black video bars, then gently brightens (kept close to the original exposure: the owner found a stronger lift too bright), evens the indoor
colour cast, softens skin texture with an edge-preserving filter and adds a soft glow. Deterministic (no AI), so
faces stay exactly as photographed. Usage: beauty_light.py SRC_DIR OUT_DIR; the poster/video scripts read OUT_DIR."""
from PIL import Image, ImageFilter
from scipy.ndimage import uniform_filter
import numpy as np, sys, os, glob
SRC, OUT = sys.argv[1], sys.argv[2]
NAMES = {'FullSizeRender': 'FSR1', 'FullSizeRender-2': 'FSR2'}
def crop_bars(im):
    a = np.asarray(im.convert('L'), np.float32); rows = np.where(a.mean(1) > 12)[0]; cols = np.where(a.mean(0) > 12)[0]
    return im.crop((cols[0], rows[0] + 2, cols[-1] + 1, rows[-1] - 1))
def guided(l, r, eps):                      # edge-preserving smooth of luminance l
    m = uniform_filter(l, r); v = uniform_filter(l * l, r) - m * m; a = v / (v + eps); b = m - a * m
    return uniform_filter(a, r) * l + uniform_filter(b, r)
def beauty_light(im):
    x = np.asarray(im.convert('RGB'), np.float32) / 255
    mean = x.reshape(-1, 3).mean(0); x = x * (1 + .45 * (mean.mean() / mean - 1))            # ease the yellow cast
    lum = x @ np.array([.299, .587, .114], np.float32)
    x = x * min(1.1, .96 / max(np.percentile(lum, 99.5), .5))                                  # exposure
    x = np.clip(x, 0, 1) ** .93                                                                # lift midtones and shadows
    lum = x @ np.array([.299, .587, .114], np.float32); r = max(5, im.width // 90)
    x = x + (.4 * (guided(lum, r, .004) - lum))[..., None]                                    # soften skin texture
    x = np.clip(x, 0, 1); x = .5 + (x - .5) * 1.06                                             # a little contrast back
    lum = (x @ np.array([.299, .587, .114], np.float32))[..., None]; x = lum + (x - lum) * 1.1 # colour
    x = np.clip(x * np.array([1.015, 1.0, 1.01], np.float32), 0, 1)                            # faint rosy tint
    im2 = Image.fromarray((x * 255).astype(np.uint8))
    g = np.asarray(im2.filter(ImageFilter.GaussianBlur(im.width / 28)), np.float32) / 255
    x = 1 - (1 - x) * (1 - .05 * g)                                                            # soft glow (screen)
    return Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8))
os.makedirs(OUT, exist_ok=True)
for f in sorted(glob.glob(SRC + '/*')):
    stem = os.path.splitext(os.path.basename(f))[0]
    if not (stem.startswith('IMG_') or stem.startswith('FullSizeRender')): continue
    im = crop_bars(Image.open(f).convert('RGB')); beauty_light(im).save(f'{OUT}/{NAMES.get(stem, stem)}.png')
    print(stem, im.size)
