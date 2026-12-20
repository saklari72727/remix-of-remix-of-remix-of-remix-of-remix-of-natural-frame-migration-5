"""GGS Beauty x GGS Barber "Contact Center" poster, 2160x2880. The header rows and the two-brand footer (scalloped
rose half, gold ribbon half, Book Now! medallion) are copied pixel for pixel from the finished collab poster (BASE);
only the middle is drawn here: title and one contact card per brand with a WhatsApp QR code.
Inputs live outside the repo: BASE (the collab poster asset) and Google Fonts TTFs. Needs `pip install qrcode`."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, sys, os
DIR = os.environ.get('COLLAB_DIR', '/tmp/cc/'); BASE, FONTS = DIR + 'collab.png', DIR + 'fonts/'   # scripts that exec this frame set COLLAB_DIR
W, H, CX = 2160, 2880, 1080
WINE, ROSE, BLUSH = (84, 16, 46), (194, 24, 91), (255, 214, 226)
INK, GOLD, GL, PAPER, CARD = (22, 23, 22), (160, 121, 40), (232, 176, 70), (250, 242, 238), (255, 250, 246)
KICKER, TITLE, SUB = 'H U B U N G I   K A M I', 'Contact Center', 'Booking, tanya harga & jadwal: chat admin kami'
# brand, tagline, WhatsApp shown, wa.me number, Instagram, main colour, accent, text on main colour
BRANDS = [('GGS Beauty', 'S A L O N   &   S P A', '0823-4277-7723', '6282342777723', '@ggsbeauty.hair.co', WINE, ROSE, BLUSH),
          ('GGS Barber', 'B A R B E R   H A I R S T U D I O', '0813-3335-9200', '6281333359200', '@hairstudio.ggs.grt', INK, GOLD, GL)]
def F(name, s, w=None):
    f = ImageFont.truetype(FONTS + name + '.ttf', s)
    if w: f.set_variation_by_axes([w] if name.startswith('playfair') else [14, w])
    return f
def hgrad(stops, xs, x0, x1):
    t = np.clip((np.arange(W, dtype=np.float32) - x0) / (x1 - x0), 0, 1); st = np.array(stops, np.float32)
    return Image.fromarray(np.repeat(np.stack([np.interp(t, xs, st[:, c]) for c in range(3)], 1)[None], H, 0).astype(np.uint8))
def shadow(img, mask, pos, blur, strength, color=(40, 15, 25)):
    sh = Image.new('L', img.size, 0); sh.paste(mask, pos); sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * strength)
    img.paste(Image.new('RGB', img.size, color), (0, 0), sh)
base = Image.open(BASE).convert('RGB')
# header: BASE rows on top, melting into plain paper
ys = np.arange(H, dtype=np.float32); mix = np.clip((ys - 470) / 70, 0, 1)[:, None, None]
img = Image.fromarray((np.asarray(base, np.float32) * (1 - mix) + np.array(PAPER, np.float32) * mix).astype(np.uint8))
# footer: the same shapes as build_libur_collab.py, used only as a mask to lift BASE's footer
S = 2; Y0, R = 2560, 54
pm = Image.new('L', (W * S, H * S), 0); pd = ImageDraw.Draw(pm); pd.rectangle((0, Y0 * S, CX * S, H * S), fill=255)
for x in range(-R, CX + R, 2 * R): pd.ellipse(((x - R) * S, (Y0 - R) * S, (x + R) * S, (Y0 + R) * S), fill=255)
pd.rectangle((CX * S, 0, W * S, H * S), fill=0); pm = pm.resize((W, H), Image.LANCZOS)
gm = Image.new('L', (W, H + 400), 0)
ImageDraw.Draw(gm).polygon([(CX - 400, Y0 - 30), (1950, Y0 - 30), (2150, H + 400), (CX - 400, H + 400)], fill=255)
gm = gm.filter(ImageFilter.GaussianBlur(34)).point(lambda v: 255 if v > 127 else 0).filter(ImageFilter.GaussianBlur(1.2)).crop((0, 0, W, H))
ImageDraw.Draw(gm).rectangle((0, 0, CX - 1, H), fill=0)
med = Image.new('L', (W, H), 0); ImageDraw.Draw(med).ellipse((CX - 182, 2676 - 182, CX + 182, 2676 + 182), fill=255)
both = Image.fromarray(np.maximum(np.asarray(pm), np.asarray(gm)))
shadow(img, both, (0, -10), 30, .4); shadow(img, med, (0, 12), 22, .45)
img.paste(base, (0, 0), Image.fromarray(np.maximum(np.asarray(both), np.asarray(med))))
# --- content --------------------------------------------------------------------------
import qrcode
d = ImageDraw.Draw(img)
kf = F('dmsans', 46, 700); kw = d.textlength(KICKER, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 598, CX + kw / 2 + 62, 694), radius=48, fill=INK); d.text((CX, 646), KICKER, font=kf, fill=BLUSH, anchor='mm')
tf = F('playfair', 230, 700); tw = d.textlength(TITLE, font=tf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((CX, 880), TITLE, font=tf, fill=255, anchor='mm')
img.paste(hgrad([ROSE, (190, 70, 70), GOLD], [0, .5, 1], CX - tw / 2, CX + tw / 2), (0, 0), tl)      # rose to gold: both brands in one title
d = ImageDraw.Draw(img)
d.line((CX - 420, 1050, CX - 60, 1050), fill=ROSE, width=6); d.line((CX + 60, 1050, CX + 420, 1050), fill=GOLD, width=6)
d.regular_polygon((CX, 1050, 22), 4, rotation=45, fill=INK)
d.text((CX, 1140), SUB, font=F('dmsans', 60, 600), fill=INK, anchor='mm')
CY0, CY1 = 1260, 2400
for i, (brand, tag, wa, wa_id, ig, main, acc, on) in enumerate(BRANDS):
    x0, x1 = (110, 1050) if i == 0 else (1110, 2050); cx = (x0 + x1) // 2
    cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).rounded_rectangle((x0, CY0, x1, CY1), radius=70, fill=255)
    shadow(img, cm, (0, 22), 38, .35); d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0, CY0, x1, CY1), radius=70, fill=CARD, outline=acc, width=7)
    d.text((cx, CY0 + 130), brand, font=F('playfair', 112, 700), fill=main, anchor='mm')
    d.text((cx, CY0 + 228), tag, font=F('dmsans', 32, 700), fill=acc, anchor='mm')
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=2, box_size=16); q.add_data('https://wa.me/' + wa_id); q.make()
    qi = q.make_image(fill_color=main, back_color='white').convert('RGB')                      # whole-pixel modules, never resized
    d.rounded_rectangle((cx - 262, CY0 + 290, cx + 262, CY0 + 814), radius=40, fill='white', outline=acc, width=5); img.paste(qi, (cx - qi.width // 2, CY0 + 552 - qi.height // 2))
    d.text((cx, CY0 + 868), 'S C A N   U N T U K   C H A T', font=F('dmsans', 30, 700), fill=acc, anchor='mm')
    d.rounded_rectangle((cx - 380, CY0 + 920, cx + 380, CY0 + 1030), radius=55, fill=main)
    d.text((cx, CY0 + 975), 'WA  ' + wa, font=F('righteous', 60), fill=on, anchor='mm')
    d.text((cx, CY0 + 1082), ig, font=F('righteous', 54), fill=main, anchor='mm')
img.save(sys.argv[1] if len(sys.argv) > 1 else '/tmp/cc/ggs-contact-center-beauty-barber.png', optimize=True)
