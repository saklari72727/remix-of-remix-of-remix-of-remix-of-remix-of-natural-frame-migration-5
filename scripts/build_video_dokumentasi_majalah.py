"""GGS Beauty documentation video, magazine/carousel cut (1080x1440, 24 fps). Run from /tmp/edit:
photos in bl/ (from beauty_light.py), the closing poster in ph/poster.png, fonts in fonts/, ov/intro.png from build_video_dokumentasi_overlays.py, music.mp3,
and panzoom.py / mix.sh from the video modules in /tmp. Pages slide left under a fixed Beauty header and footer."""
import subprocess as sp, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/tmp/edit'); import importlib.util
# overlays_lib.py: build_video_dokumentasi_overlays.py cut before its 'plain=frame(' line, plus plain_frame() = frame([0,480,600],[1,1,0])
spec = importlib.util.spec_from_file_location('ov', '/tmp/edit/overlays_lib.py'); ov = importlib.util.module_from_spec(spec); spec.loader.exec_module(ov)
WINE, ROSE, PAPER = (84, 16, 46), (194, 24, 91), (253, 240, 243)
FW, FH, PY0, PY1, G = 1080, 1440, 440, 1250, 10      # photo block between heading band and footer
T, FADE = 3.4, 0.5
def F(name, s, w):
    f = ImageFont.truetype('fonts/' + name + '.ttf', s); f.set_variation_by_axes([w] if name.startswith('playfair') else [14, w]); return f
BIG_L, SM_R = (0, PY0, 660, 810), [(670, PY0, 410, 400), (670, PY0 + 410, 410, 400)]
BIG_R, SM_L = (420, PY0, 660, 810), [(0, PY0, 410, 400), (0, PY0 + 410, 410, 400)]
# page: number, title, cells of (photo, box x,y,w,h, from, to, label or None)
PAGES = [
 ('01', 'Nail', [('IMG_5084', BIG_L, '0.5,0.6,1', '0.45,0.62,1.12', None), ('FSR1', SM_R[0], '0.5,0.45,1', '0.5,0.47,1.1', None), ('IMG_5082', SM_R[1], '0.5,0.5,1.1', '0.5,0.5,1', None)]),
 ('02', 'Hair', [('IMG_5101', (0, PY0, 550, 810), '0.35,0.45,1', '0.38,0.47,1.1', 'Hair Styling'), ('IMG_5080', (560, PY0, 520, 400), '0.5,0.6,1', '0.55,0.6,1.1', 'Hair Treatment'),
                 ('IMG_5081', (560, PY0 + 410, 255, 400), '0.45,0.6,1.08', '0.45,0.6,1', None), ('FSR2', (825, PY0 + 410, 255, 400), '0.6,0.5,1', '0.6,0.5,1.08', None)]),
 ('03', 'Pedicure & Massage', [('IMG_5089', (0, PY0, 536, 810), '0.45,0.5,1.05', '0.5,0.55,1.12', 'Pedicure'), ('IMG_5090', (546, PY0, 534, 810), '0.5,0.5,1', '0.5,0.45,1.1', 'Massage')]),
 ('04', 'Suasana Salon', [('IMG_5091', BIG_L, '0.5,0.6,1', '0.55,0.62,1.1', 'Ruang Tunggu'), ('IMG_5079', (670, PY0, 410, 810), '0.5,0.5,1', '0.5,0.5,1.08', 'Nail')]),
]
run = lambda *a: sp.run(list(a), check=True)
os.makedirs('mg', exist_ok=True)
ov.plain_frame().resize((FW, FH), Image.LANCZOS).save('mg/frame.png')
clips = []
# cover: one photo under the title veil
run('python3', '/tmp/panzoom.py', 'bl/IMG_5079.png', 'mg/c0.mkv', '2.8', '--from', '0.5,0.5,1', '--to', '0.5,0.52,1.1', '--size', '1080x1440')
run('ffmpeg', '-v', 'error', '-y', '-i', 'mg/c0.mkv', '-i', 'ov/intro.png', '-filter_complex', '[0][1]overlay,format=yuv420p', '-c:v', 'libx264', '-qp', '0', '-preset', 'veryfast', '-r', '24', 'mg/page0.mkv')
clips.append(('mg/page0.mkv', 2.8))
for i, (num, title, cells) in enumerate(PAGES, 1):
    txt = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    nf = F('playfair-italic', 96, 500); nw = d.textlength(num, font=nf)
    s = 74
    while d.textlength(title, font=F('playfair', s, 700)) > FW - 60 - nw - 40 - 230: s -= 2
    d.text((48, 372), num, font=nf, fill=ROSE, anchor='lm'); d.text((48 + nw + 28, 372), title, font=F('playfair', s, 700), fill=WINE, anchor='lm')
    d.text((FW - 48, 380), f'{num}  /  0{len(PAGES)}', font=F('dmsans', 26, 700), fill=ROSE, anchor='rm')
    d.rectangle((48, 424, FW - 48, 426), fill=WINE)
    lf = F('dmsans', 22, 700)
    for _, (x, y, w, h), _, _, label in cells:
        if not label: continue
        t = ' '.join(label.upper()); tw = d.textlength(t, font=lf); cx, cy = x + w / 2, y + h - 48
        d.rounded_rectangle((cx - tw / 2 - 22, cy - 24, cx + tw / 2 + 22, cy + 24), radius=24, fill=PAPER); d.text((cx, cy), t, font=lf, fill=ROSE, anchor='mm')
    txt.save(f'mg/txt{i}.png')
    args = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-t', str(T), '-i', 'color=c=0x%02X%02X%02X:s=%dx%d:r=24' % (*PAPER, FW, FH)]
    fc, last = '', '[0]'
    for j, (ph, (x, y, w, h), a, b, _) in enumerate(cells, 1):
        run('python3', '/tmp/panzoom.py', f'bl/{ph}.png', f'mg/p{i}_{j}.mkv', str(T), '--from', a, '--to', b, '--size', f'{w}x{h}')
        args += ['-i', f'mg/p{i}_{j}.mkv']; fc += f'{last}[{j}]overlay={x}:{y}[v{j}];'; last = f'[v{j}]'
    args += ['-i', f'mg/txt{i}.png']; fc += f'{last}[{len(cells) + 1}]overlay,format=yuv420p'
    run(*args, '-filter_complex', fc, '-c:v', 'libx264', '-qp', '0', '-preset', 'veryfast', '-r', '24', '-t', str(T), f'mg/page{i}.mkv')
    clips.append((f'mg/page{i}.mkv', T))
run('python3', '/tmp/panzoom.py', 'ph/poster.png', 'mg/end.mkv', '4.2', '--from', '0.5,0.5,1', '--to', '0.5,0.5,1', '--size', '1080x1440')
clips.append(('mg/end.mkv', 4.2))
# carousel: every page slides left; the header and footer sit on top and never move
args, fc, last, off = ['ffmpeg', '-v', 'error', '-y'], '', '[0]', 0
for c, _ in clips: args += ['-i', c]
for k in range(1, len(clips)):
    off += clips[k - 1][1] - FADE
    fc += f'{last}[{k}]xfade=transition=slideleft:duration={FADE}:offset={off:.3f}[x{k}];'; last = f'[x{k}]'
args += ['-i', 'mg/frame.png']; fc += f'{last}[{len(clips)}]overlay,format=yuv420p'
run(*args, '-filter_complex', fc, '-c:v', 'libx264', '-qp', '0', '-preset', 'veryfast', '-r', '24', 'mg/cut.mkv')
run('bash', '/tmp/mix.sh', 'mg/cut.mkv', 'final_v2.mp4', '--music', 'music.mp3', '--music-at', '0')
