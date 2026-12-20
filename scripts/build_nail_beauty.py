"""Three full-frame GGS Beauty nail-art slides, 2160x2880, without braids or overlays.
The original Beauty logo, wordmark and scalloped footer come from the finished poster.
Each photo fills the whole canvas proportionally, including behind the header.
The crisp original logo and wordmark sit above the undimmed photo without an added shadow.
No veil, title or page number covers the main photo.
A gentle deterministic skin cleanup evens the hands while preserving the nails and fine detail.
Environment: BEAUTY_BASE (poster PNG), BEAUTY_PHOTOS (beauty_light.py FSR1.png/FSR2.png/FSR3.png;
FSR4.png is the owner's photo enlarged by scripts/perbesar_foto.py).
Output directory is argv[1]."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps, ImageFont
from scipy.ndimage import gaussian_filter
import numpy as np, os, sys

BASE = os.environ.get('BEAUTY_BASE', '/tmp/nail-beauty/src/ggs-beauty-libur-footer-polos.png')
PHOTOS = os.environ.get('BEAUTY_PHOTOS', '/tmp/nail-beauty/bl/')
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/nail-beauty/out/'
os.makedirs(OUT, exist_ok=True)
W, H = 2160, 2880
K = W / 1050
PAPER = (253, 240, 243)
FY0, FR = round(1253.5 * K) + 20, 54
HEAD, FADE = 500, 720
PAGES = [('FSR1', '01'), ('FSR2', '02'), ('FSR3', '03'), ('FSR4', '04')]
# NAIL_PAGES=04 renders only those pages; NAIL_READY lists pages whose photo the owner
# already retouched, used as it is (no clean_hands, no colour or contrast lift).
if os.environ.get('NAIL_PAGES'):
    PAGES = [p for p in PAGES if p[1] in os.environ['NAIL_PAGES'].split(',')]
READY = set(os.environ.get('NAIL_READY', '').split(','))
CENTER = {'04': (.5, .62)}
# Opening hours per page, set in the empty space beside the hands (never across the top),
# in the wordmark's ink with the same white keyline (fonts under NAIL_FONTS).
HOURS = {'04': ('We are open', '09.00\u201321.00')}
FONTS = os.environ.get('NAIL_FONTS', '/tmp/nail4/fonts/')
INK = (196, 24, 92)
HOURS_AT = (455, 1150)

def hours_layer(lines):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f1 = ImageFont.truetype(FONTS + 'PlayfairDisplay-Italic.ttf', 112); f1.set_variation_by_axes([700])
    f2 = ImageFont.truetype(FONTS + 'Nunito.ttf', 76); f2.set_variation_by_axes([900])
    d.text((HOURS_AT[0], HOURS_AT[1]), lines[0], font=f1, fill=INK, anchor='mm')
    d.text((HOURS_AT[0], HOURS_AT[1] + 125), lines[1], font=f2, fill=INK, anchor='mm')
    key = layer.getchannel('A').point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1.5))
    white = Image.new('RGBA', layer.size, (255, 255, 255, 255)); white.putalpha(key)
    white.alpha_composite(layer)
    return white

def clean_hands(photo):
    """Subtle skin-only chroma smoothing and cast correction; dark/metallic nails stay untouched."""
    x = np.asarray(photo.convert('RGB'), np.float32) / 255
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    lum = x @ np.array([.299, .587, .114], np.float32)
    saturation = (x.max(2) - x.min(2)) / np.maximum(x.max(2), .001)
    skin = ((r > g * 1.015) & (g > b * 1.01) & (r - b > .035) &
            (lum > .38) & (saturation < .5)).astype(np.float32)
    mask = gaussian_filter(skin, 3)[..., None]
    smooth = np.asarray(photo.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    cleaned = x * (1 - .12 * mask) + smooth * (.12 * mask)
    tint = np.array([1.015, .995, 1.005], np.float32)
    cleaned = cleaned * (1 - .45 * mask) + np.clip(cleaned * tint, 0, 1) * (.45 * mask)
    return Image.fromarray((np.clip(cleaned, 0, 1) * 255).astype(np.uint8))

def smoothstep(value):
    return value * value * (3 - 2 * value)

base = Image.open(BASE).convert('RGB')
# Keep the original circular logo artwork, without its outer ring and drop shadow.
# The owner's HD logo (checkerboard baked in), cut to its outer gold ring and downsampled once.
LOGO_HD = os.environ.get('BEAUTY_LOGO', '/tmp/nail-beauty/logo-hd.png')
LOGO_D = 340
LOGO_BOX = (140, 130)
# With the HD logo gone, NAIL_LOGO_FROM lifts the placed logo pixel for pixel from a finished
# full-frame nail slide (a hair inside its rim so none of that slide's photo comes along).
LOGO_FROM = os.environ.get('NAIL_LOGO_FROM')
if LOGO_FROM:
    lh = round(LOGO_D * 1228 / 1242)
    logo = Image.open(LOGO_FROM).convert('RGB').crop((LOGO_BOX[0], LOGO_BOX[1], LOGO_BOX[0] + LOGO_D, LOGO_BOX[1] + lh)).convert('RGBA')
    S = 4
    m = Image.new('L', (LOGO_D * S, lh * S), 0)
    ImageDraw.Draw(m).ellipse((2.5 * S, 2.5 * S, (LOGO_D - 2.5) * S, (lh - 2.5) * S), fill=255)
    logo.putalpha(m.resize(logo.size, Image.LANCZOS))
else:
    hd = Image.open(LOGO_HD).convert('RGBA')
    S = 4
    m = Image.new('L', (hd.width * S, hd.height * S), 0)
    ImageDraw.Draw(m).ellipse((3 * S, 3 * S, 1239 * S, 1225 * S), fill=255)
    hd.putalpha(m.resize(hd.size, Image.LANCZOS))
    hd = hd.crop((0, 0, 1242, 1228))
    logo = hd.resize((LOGO_D, round(LOGO_D * 1228 / 1242)), Image.LANCZOS)

# Lift only the original Beauty / Salon & Spa ink; its paper backdrop stays transparent.
WORD_BOX = (1670, 215, 2045, 405)
wordmark = base.crop(WORD_BOX).convert('RGBA')
word_pixels = np.asarray(wordmark.convert('RGB'), dtype=np.int16)
difference = np.max(np.abs(word_pixels - np.array(PAPER, dtype=np.int16)), axis=2)
word_alpha = np.clip((difference - 18) / 28 * 255, 0, 255).astype(np.uint8)
wordmark.putalpha(Image.fromarray(word_alpha))
# Re-matte the lifted ink so it does not break up in the download: each pixel's coverage is how
# far it sits between the paper and its ink colour (Beauty above SPLIT, Salon & Spa below), the
# coverage edge is tightened a little at four times the size, and the ink is filled flat.
ww, wh = wordmark.size
SPLIT = 154
solid = word_alpha > 200
paper = np.array(PAPER, np.float32)
ink = np.zeros((wh, ww, 3), np.uint8)
cover = np.zeros((wh, ww), np.float32)
for rows in (slice(0, SPLIT), slice(SPLIT, wh)):
    colour = np.median(word_pixels[rows][solid[rows]], axis=0).astype(np.float32)
    ink[rows] = colour
    axis = colour - paper
    cover[rows] = np.clip((word_pixels[rows] - paper) @ axis / (axis @ axis), 0, 1)
# The tail of the y dips below SPLIT: keep it in the Beauty ink.
from scipy.ndimage import binary_dilation
top_colour = ink[0].astype(np.float32)[0]
tail = np.zeros((wh, ww), bool)
tail[SPLIT:SPLIT + 12] = binary_dilation(solid[SPLIT - 1], iterations=10)[None, :]
axis = top_colour - paper
ink[tail] = top_colour
cover[tail] = np.clip((word_pixels[tail] - paper) @ axis / (axis @ axis), 0, 1)
big = Image.fromarray((cover * 255).astype(np.uint8)).resize((ww * 4, wh * 4), Image.BICUBIC)
big = big.point(lambda v: max(0, min(255, round((v - 127.5) * 1.8 + 127.5))))
wordmark = Image.fromarray(ink).convert('RGBA')
wordmark.putalpha(big.resize((ww, wh), Image.LANCZOS))

# Full photo, no dulling: the original wordmark is enlarged and given a clean white keyline
# (an outline, not a shadow) so Beauty / Salon & Spa reads on any part of the photo.
WS = 1.0
word_big = wordmark.resize((round(wordmark.width * WS), round(wordmark.height * WS)), Image.LANCZOS)
PADW = 14
canvas_w = Image.new('RGBA', (word_big.width + 2 * PADW, word_big.height + 2 * PADW), (0, 0, 0, 0))
canvas_w.paste(word_big, (PADW, PADW), word_big)
word_big = canvas_w
ka = word_big.getchannel('A').point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1.5))
word_keyline = Image.new('RGBA', word_big.size, (255, 255, 255, 255))
word_keyline.putalpha(ka)
WORD_POS = (2045 + 20 - word_big.width, 300 - word_big.height // 2)

# A translucent paper tint dulls the same header photo, then fades smoothly into it.
tint_mask = Image.new('L', (W, FADE), 148)
fade_mask = Image.new('L', (1, FADE))
fade_pixels = []
for y in range(FADE):
    if y <= 440:
        alpha = 255
    else:
        t = (y - 440) / (FADE - 1 - 440)
        alpha = round(255 * (1 - smoothstep(t)))
    fade_pixels.append(alpha)
fade_mask.putdata(fade_pixels)
fade_mask = fade_mask.resize((W, FADE))

# The original Beauty scallop, with no braid and no additional shadow above it.
S = 2
pm = Image.new('L', (W * S, H * S), 0)
pd = ImageDraw.Draw(pm)
pd.rectangle((0, FY0 * S, W * S, H * S), fill=255)
for x in range(-FR, W + 2 * FR, 2 * FR):
    pd.ellipse(((x - FR) * S, (FY0 - FR) * S, (x + FR) * S, (FY0 + FR) * S), fill=255)
pm = pm.resize((W, H), Image.LANCZOS)

# --- pages (other full-frame Beauty slides exec everything above this marker)
for stem, number in PAGES:
    photo = Image.open(PHOTOS + stem + '.png').convert('RGB')
    if number not in READY:
        photo = clean_hands(photo)
        photo = ImageEnhance.Color(photo).enhance(1.035)
        photo = ImageEnhance.Contrast(photo).enhance(1.02)
    # Cover the entire canvas proportionally: no replacement backdrop and no stretching.
    img = ImageOps.fit(photo, (W, H), Image.LANCZOS, centering=CENTER.get(number, (.5, .5)))
    # Sharpen only luminance after the single final resize: preserve metallic nail colour,
    # avoid repeated resampling, and keep the unchanged logo/footer outside this pass.
    ycbcr = img.convert('YCbCr')
    luminance, cb, cr = ycbcr.split()
    luminance = luminance.filter(ImageFilter.UnsharpMask(radius=.9, percent=100, threshold=2))
    img = Image.merge('YCbCr', (luminance, cb, cr)).convert('RGB')
    img.paste(logo, LOGO_BOX, logo)
    img.paste(word_keyline, WORD_POS, word_keyline)
    img.paste(word_big, WORD_POS, word_big)
    if number in HOURS:
        hl = hours_layer(HOURS[number])
        img.paste(hl, (0, 0), hl)
    img.paste(base, (0, 0), pm)
    out = f'{OUT}ggs-beauty-nail-art-full-bleed-{number}.png'
    img.save(out, optimize=True)
    img.resize((900, 1200), Image.LANCZOS).save(f'{OUT}preview-full-bleed-{number}.png')
    print(out, 'full photo with keylined header', (W, H))
