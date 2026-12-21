"""Full-frame GGS Beauty hair feed slides, 2160x2880, in the same frame as the nail-art slides:
the photo fills the canvas, the Beauty logo and keylined wordmark sit on it and the scalloped
contact footer closes it; no veil, title or shadow. Photos are 3:4 PNGs already passed through
scripts/beauty_light.py and scripts/perbesar_foto.py. Environment as build_nail_beauty.py
(BEAUTY_BASE, NAIL_LOGO_FROM). Usage: build_hair_beauty.py OUT.png PHOTO.png"""
import os, sys
OUTPUT, PHOTO = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], os.path.dirname(OUTPUT) + '/nail-frame/']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_nail_beauty.py')).read().split('# --- pages')[0])
from pertajam_foto import tajam

img = ImageOps.fit(Image.open(PHOTO).convert('RGB'), (W, H), method=Image.Resampling.LANCZOS, centering=(.5, .5))
img = tajam(img, 1.2, 50, 2)
img.paste(logo, LOGO_BOX, logo)
img.paste(word_keyline, WORD_POS, word_keyline)
img.paste(word_big, WORD_POS, word_big)
img.paste(base, (0, 0), pm)
img.save(OUTPUT, optimize=True)
