"""Transparent 1080x1440 overlays for the GGS Beauty documentation video: the Beauty header and scalloped
footer lifted unchanged from the existing Beauty poster, plus one label pill per service and the intro title."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
BASE='/tmp/edit/src/ggs-beauty-libur-footer-polos.png'; FONTS='/tmp/edit/fonts/'; OUT='/tmp/edit/ov/'
W,H,CX=2160,2880,1080; K=W/1050
WINE,ROSE,PAPER,BLUSH=(84,16,46),(194,24,91),(253,240,243),(255,214,226)
FY0,FR=round(1253.5*K)+20,54
def F(name,s,wght):
    f=ImageFont.truetype(FONTS+name+'.ttf',s)
    f.set_variation_by_axes([wght] if name.startswith('playfair') else [14,wght]); return f
base=Image.open(BASE).convert('RGB'); ys=np.arange(H,dtype=np.float32)
def frame(veil_pts, veil_vals):
    mix=np.clip((ys-460)/40,0,1)[:,None,None]
    top=np.asarray(base,np.float32)*(1-mix)+np.array(PAPER,np.float32)*mix
    a=np.interp(ys,veil_pts,veil_vals)[:,None]*np.ones((1,W))
    ov=Image.fromarray(np.dstack([top,a*255]).astype(np.uint8),'RGBA')
    S=2; pm=Image.new('L',(W*S,H*S),0); pd=ImageDraw.Draw(pm)
    pd.rectangle((0,FY0*S,W*S,H*S),fill=255)
    for x in range(-FR,W+2*FR,2*FR): pd.ellipse(((x-FR)*S,(FY0-FR)*S,(x+FR)*S,(FY0+FR)*S),fill=255)
    pm=pm.resize((W,H),Image.LANCZOS)
    sh=Image.new('L',(W,H),0); sh.paste(pm,(0,-10)); sh=sh.filter(ImageFilter.GaussianBlur(30)).point(lambda v:v*.35)
    shl=Image.new('RGBA',(W,H),(90,20,50,0)); shl.putalpha(sh); ov=Image.alpha_composite(ov,shl)
    ft=base.convert('RGBA'); ft.putalpha(pm); return Image.alpha_composite(ov,ft)
def save(im,name): im.resize((1080,1440),Image.LANCZOS).save(OUT+name+'.png')
plain=frame([0,480,760],[1,1,0]); save(plain,'plain')
lf=F('dmsans',54,700)
for label in ['Nail','Hair Treatment','Hair Styling','Pedicure','Massage','Ruang Tunggu']:
    im=plain.copy(); d=ImageDraw.Draw(im); t='  '.join(label.upper()); tw=d.textlength(t,font=lf); cy=FY0-FR-110
    d.rounded_rectangle((CX-tw/2-50,cy-56,CX+tw/2+50,cy+56),radius=56,fill=PAPER)
    d.text((CX,cy),t,font=lf,fill=ROSE,anchor='mm'); save(im,label.lower().replace(' ','-'))
im=frame([0,480,2300,2520],[1,1,.78,.78]); d=ImageDraw.Draw(im)
d.text((CX,1230),'Hari Ini di',font=F('playfair-italic',130,500),fill=WINE,anchor='mm')
d.text((CX,1420),'GGS Beauty',font=F('playfair',230,700),fill=ROSE,anchor='mm')
DATE='S A B T U ,   1 2   D E S E M B E R   2 0 2 6'; df=F('dmsans',48,700); dw=d.textlength(DATE,font=df); py=1680
d.rounded_rectangle((CX-dw/2-70,py-62,CX+dw/2+70,py+62),radius=62,fill=WINE,outline=(243,166,196),width=4)
d.text((CX,py),DATE,font=df,fill=BLUSH,anchor='mm'); save(im,'intro')
