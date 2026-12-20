#!/usr/bin/env bash
# GGS Beauty documentation video (1080x1440, 24 fps): run from /tmp/edit after overlays.py made ov/*.png and the
# photos sit in ph/ (phone-screenshot black bars cropped). Uses the video-modules scripts copied to /tmp.
set -e
pz(){ python3 /tmp/panzoom.py ph/$1.png pc/$2.mkv $3 --from $4 --to $5 --size 1080x1440; }
ovl(){ ffmpeg -v error -y -i pc/$1.mkv -i ov/$2.png -filter_complex "[0][1]overlay=0:0:format=auto,format=yuv420p" -c:v libx264 -qp 0 -preset veryfast -r 24 po/$1.mkv; }
mkdir -p pc po
pz IMG_5079 p0 2.6 0.5,0.5,1 0.5,0.52,1.1;        ovl p0 intro
pz IMG_5084 p1 2.2 0.5,0.55,1 0.45,0.6,1.15;      ovl p1 nail
pz FSR1     p2 2.0 0.5,0.45,1.12 0.5,0.5,1;       ovl p2 nail
pz IMG_5080 p3 2.2 0.5,0.5,1 0.58,0.58,1.15;      ovl p3 hair-treatment
pz IMG_5081 p4 2.0 0.55,0.6,1.12 0.5,0.52,1;      ovl p4 hair-styling
pz FSR2     p5 2.0 0.5,0.5,1 0.55,0.5,1.12;       ovl p5 hair-styling
pz IMG_5089 p6 2.4 0.45,0.42,1.1 0.5,0.6,1.1;     ovl p6 pedicure
pz IMG_5090 p7 2.2 0.5,0.6,1.05 0.5,0.42,1.05;    ovl p7 massage
pz IMG_5091 p8 2.2 0.5,0.45,1 0.55,0.62,1.1;      ovl p8 ruang-tunggu
pz poster   p9 3.8 0.5,0.5,1 0.5,0.5,1; cp pc/p9.mkv po/p9.mkv   # ends on the finished poster
bash /tmp/join.sh cut.mkv po/p0.mkv@0-2.6 po/p1.mkv@0-2.2 po/p2.mkv@0-2 po/p3.mkv@0-2.2 po/p4.mkv@0-2 po/p5.mkv@0-2 po/p6.mkv@0-2.4 po/p7.mkv@0-2.2 po/p8.mkv@0-2.2 po/p9.mkv@0-3.8
bash /tmp/mix.sh cut.mkv final.mp4 --music music.mp3 --music-at 0
