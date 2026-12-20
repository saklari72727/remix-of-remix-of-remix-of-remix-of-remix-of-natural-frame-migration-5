"""Re-dresses the finished Beauty and Barber price slides in the Nataru look, prices untouched (they change later in harga_promo.py).
Each finished slide (HARGA_NATARU_IN: <name>.png) keeps its logos and wordmark, price card and the footer ribbons (no paper band, fade or shadow band: the bokeh runs edge to edge, top to bottom); the space around the card becomes the soft
bokeh of the finished Nataru poster (COLLAB_DIR/nataru.png), and the title block becomes the AI-drawn NATARU lettering, a red date pill and
red/gold category tabs. Usage: build_harga_nataru.py <in.png> <out.png> <beauty|cowok> <tab index> <tab,tab,...>"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pertajam_foto import tajam
DIR = os.environ.get('COLLAB_DIR', '/tmp/nataru/'); FONTS = DIR + 'fonts/'
W, H, CX = 2160, 2880, 1080
RED, RED_D, GL, INK = (206, 32, 48), (120, 14, 34), (232, 176, 70), (22, 23, 22)
HDR = 495                                                        # rows of the header (logos and wordmark end above it)
LOGO = (310, 317, 156)                                           # Beauty logo disc in the lifted header: centre x, y and radius
RING = 12                                                        # width of the cream ring around the Book Now disc
src, out, brand, cur, tabs = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5].split(',')
PILL = ('HARGA BEAUTY' if brand == 'beauty' else 'HARGA BARBER') + '  ·  PROMO NATARU 14 – 31 DES 2026'
def M(s, w):
    f = ImageFont.truetype(FONTS + 'montserrat.ttf', s); f.set_variation_by_axes([w]); return f

img = Image.open(src).convert('RGB'); a = A0 = np.asarray(img).astype(int)
# the price card: near-white rows of column 300 below the tabs, full width 110..2050, rounded corners
ys = [y for y in range(890, 2500) if (A0[y, 300] >= 245).all()]; cy0, cy1 = ys[0] - 10, ys[-1] + 10
card = Image.new('L', (W, H), 0); ImageDraw.Draw(card).rounded_rectangle((100, cy0, 2060, cy1), radius=70, fill=255)

art = Image.open(DIR + 'nataru.png').convert('RGB')             # the finished Nataru poster: its bokeh edges and lettering
side = art.crop((0, 1150, 130, 2050)); bg = Image.new('RGB', (W, H)); bg.paste(side.resize((W // 2, H)), (0, 0)); bg.paste(side.transpose(Image.FLIP_LEFT_RIGHT).resize((W // 2, H)), (W // 2, 0))
bg = bg.filter(ImageFilter.GaussianBlur(60))
bg = Image.blend(bg, Image.new('RGB', (W, H), (252, 238, 236)), .35)
keep = np.zeros((H, W), np.float32)
# header: no paper band and no fade, the bokeh runs to the top edge; logos and wordmark are matted off the flat header paper
# (column 20 is paper in every row): pixels that differ from the paper stay, the rest becomes bokeh times the paper's own shading
top = a[:HDR].astype(np.float32); paper = top[:, 20:21]; al = np.clip((np.abs(top - paper).max(2) - 4) / 14, 0, 1)
yy, xx = np.mgrid[:HDR, :W]; r2 = (xx - LOGO[0]) ** 2 + (yy - LOGO[1]) ** 2; halo = (r2 > LOGO[2] ** 2) & (r2 < (LOGO[2] + 130) ** 2)
top[halo] = np.broadcast_to(paper, top.shape)[halo]; al[halo] = 0          # the logo's grey drop shadow goes with the paper
al[((top >= paper - 2).all(2)) & (r2 > LOGO[2] ** 2)] = 0   # light glows outside the Beauty logo disc go too
al = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7)), np.float32)[:, :, None] / 255
a = a.astype(np.float32); a[:HDR] = al * top + (1 - al) * np.asarray(bg, np.float32)[:HDR] * np.clip(top / paper, 0, 1); keep[:HDR] = 1
# footer: keep only the two ribbons and the Book Now disc, so the bokeh runs to the bottom edge with no grey shadow band above them
FY = 2470; f = a[FY:]; solid = ((f.max(2) - f.min(2) > 30) | (f.max(2) < 90)).astype(np.uint8) * 255
dark = f.max(2) < 70; col = np.where(dark[:, CX])[0]; rows = range(col[0], col[-1] + 1)
half = [max(np.where(~dark[y, CX:])[0][0], np.where(~dark[y, CX::-1])[0][0]) for y in rows]; r = max(half); yc = FY + rows[int(np.argmax(half))]
foot = Image.new('L', (W, H), 0); foot.paste(Image.fromarray(solid).filter(ImageFilter.MinFilter(3)), (0, FY))
ImageDraw.Draw(foot).ellipse((CX - r - RING, yc - r - RING, CX + r + RING, yc + r + RING), fill=255)
foot = np.asarray(foot.filter(ImageFilter.GaussianBlur(1)), np.float32) / 255
keep = np.maximum(np.maximum(keep, foot), np.asarray(card, np.float32) / 255)[:, :, None]
new = Image.fromarray((a * keep + np.asarray(bg, np.float32) * (1 - keep)).astype(np.uint8))
sh = Image.new('L', (W, H), 0); sh.paste(card.filter(ImageFilter.GaussianBlur(30)).point(lambda v: v * .35), (0, 18))
sh = Image.fromarray((np.asarray(sh, np.float32) * (1 - np.asarray(card, np.float32) / 255) * (1 - foot)).astype(np.uint8))
new.paste(Image.new('RGB', (W, H), (90, 20, 35)), (0, 0), sh); d = ImageDraw.Draw(new)

# NATARU lettering cut from the artwork (with its baubles and holly), feathered into the bokeh
lt = art.crop((140, 495, 2020, 1010)); th = 226 if cy0 > 900 else 208; lw = round(lt.width * th / lt.height); lt = tajam(lt.resize((lw, th), Image.LANCZOS), 1.2, 50)
LY = 472 if cy0 > 900 else 470                                   # below the poster's own header logos, which the crop leaves out
fm = Image.new('L', lt.size, 0); ImageDraw.Draw(fm).rounded_rectangle((30, 20, lw - 30, th - 20), radius=60, fill=255)
new.paste(lt, (CX - lw // 2, LY), fm.filter(ImageFilter.GaussianBlur(22))); d = ImageDraw.Draw(new)
pf = M(38, 800); pw = d.textlength(PILL, font=pf); py = LY + th + 6
d.rounded_rectangle((CX - pw / 2 - 48, py, CX + pw / 2 + 48, py + 64), radius=32, fill=RED_D, outline=GL, width=3)
d.text((CX, py + 32), PILL, font=pf, fill=(255, 255, 255), anchor='mm')
tf = M(42, 700); pad, gap = 34, 14; ws = [d.textlength(t, font=tf) + 2 * pad for t in tabs]
x = CX - (sum(ws) + gap * (len(ws) - 1)) / 2; ty0 = py + 82; ty1 = min(ty0 + 82, cy0 - 26)
for j, (t, w) in enumerate(zip(tabs, ws)):
    on = j == cur
    d.rounded_rectangle((x, ty0, x + w, ty1), radius=41, fill=RED if on else (255, 250, 246), outline=RED if on else GL, width=4)
    d.text((x + w / 2, (ty0 + ty1) / 2), t, font=tf, fill=(255, 255, 255) if on else RED_D, anchor='mm')
    if on: d.polygon([(x + w / 2 - 20, ty1 - 1), (x + w / 2 + 20, ty1 - 1), (x + w / 2, ty1 + 20)], fill=RED)
    x += w + gap
new.save(out, optimize=True)
