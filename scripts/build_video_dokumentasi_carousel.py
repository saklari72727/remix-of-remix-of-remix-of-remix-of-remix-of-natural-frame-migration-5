"""GGS Beauty documentation video, full-photo carousel (1080x1440, 24 fps), made to loop. Run from /tmp/edit:
photos in bl/ (from beauty_light.py), ov/intro.png and mg/frame.png from the overlay/magazine scripts, music.mp3,
panzoom.py / mix.sh from the video modules in /tmp. Every photo the owner sent appears once, filling the frame
under the fixed Beauty header and footer, and slides left to the next."""
import subprocess as sp, os
T, FADE = 2.6, 0.4
# (photo, vertical focus 0..1): every owner photo, grouped nail, hair, pedicure/massage, waiting room
PHOTOS = [('IMG_5084', .6), ('FSR1', .5), ('IMG_5082', .5), ('IMG_5079', .5), ('IMG_5101', .5), ('IMG_5080', .6),
          ('IMG_5081', .55), ('FSR2', .5), ('IMG_5089', .5), ('IMG_5090', .45), ('IMG_5091', .65)]
run = lambda *a: sp.run(list(a), check=True)
os.makedirs('cr', exist_ok=True)
args, fc, last, off = ['ffmpeg', '-v', 'error', '-y'], '', '[0]', 0
for i, (ph, fy) in enumerate(PHOTOS):
    a, b = (f'0.5,{fy},1', f'0.5,{fy},1.08') if i % 2 == 0 else (f'0.5,{fy},1.08', f'0.5,{fy},1')
    run('python3', '/tmp/panzoom.py', f'bl/{ph}.png', f'cr/p{i}.mkv', str(T), '--from', a, '--to', b, '--size', '1080x1440')
    args += ['-i', f'cr/p{i}.mkv']
    if i:
        off += T - FADE; fc += f'{last}[{i}]xfade=transition=slideleft:duration={FADE}:offset={off:.3f}[x{i}];'; last = f'[x{i}]'
n = len(PHOTOS)
args += ['-i', 'mg/frame.png', '-loop', '1', '-t', '3', '-i', 'ov/intro.png']      # title card fades out over the first photo
fc += f'{last}[{n}]overlay[f];[{n + 1}]format=rgba,fade=t=out:st=1.7:d=0.5:alpha=1[t];[f][t]overlay=eof_action=pass,format=yuv420p'
run(*args, '-filter_complex', fc, '-c:v', 'libx264', '-qp', '0', '-preset', 'veryfast', '-r', '24', 'cr/cut.mkv')
run('bash', '/tmp/mix.sh', 'cr/cut.mkv', 'final_v3.mp4', '--music', 'music.mp3', '--music-at', '0')
