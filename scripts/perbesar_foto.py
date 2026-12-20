"""Enlarge a small photo three times with the EDSR super-resolution network (no generative AI),
after cutting it to the slide's 3:4 cover crop, so a nail slide is not a plain blur-up.
Usage: perbesar_foto.py <photo> <EDSR_x3.pb> <out.png> [vertical centering 0-1] [crop width/height, default 0.75; 0.5625 for a 9:16 story]
Needs opencv-contrib-python-headless==4.10.0.84; the model is EDSR_x3.pb from Saafke/EDSR_Tensorflow."""
import cv2, sys, numpy as np
from cv2 import dnn_superres

src, model, out_path = sys.argv[1:4]
cy = float(sys.argv[4]) if len(sys.argv) > 4 else .5
img = cv2.imread(src)
h, w = img.shape[:2]
ratio = float(sys.argv[5]) if len(sys.argv) > 5 else .75
ch = min(h, round(w / ratio))
y0 = round((h - ch) * cy)
img = img[y0:y0 + ch]
sr = dnn_superres.DnnSuperResImpl_create()
sr.readModel(model)
sr.setModel('edsr', 3)
S, O = 256, 16   # strips with overlap keep memory bounded and leave no seams
out = np.zeros((img.shape[0] * 3, img.shape[1] * 3, 3), np.uint8)
for y in range(0, img.shape[0], S):
    a, b, e = max(0, y - O), min(img.shape[0], y + S + O), min(img.shape[0], y + S)
    up = sr.upsample(img[a:b])
    out[y * 3:e * 3] = up[(y - a) * 3:(y - a) * 3 + (e - y) * 3]
cv2.imwrite(out_path, out)
print(out_path, out.shape)
