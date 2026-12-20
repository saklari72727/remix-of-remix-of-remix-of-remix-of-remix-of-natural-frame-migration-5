import sys; sys.path.insert(0,'.')
from build_promo_73 import make_frame
from build_promo_79 import W,H,CX
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob,os
def F(pat,s):
    fs=sorted(glob.glob('/tmp/gr/public/fonts/'+pat+'*'),key=os.path.getsize)
    return ImageFont.truetype(fs[-1],s)
frame,mask=make_frame();x0,y0,x1,y1=mask.getbbox()
sc=Image.open('libur81-inputs/pinterest-ai.png').convert('RGB')
k=max((x1-x0)/sc.width,(y1-y0)/sc.height);sc=sc.resize((round(sc.width*k),round(sc.height*k)),Image.LANCZOS)
img=Image.new('RGB',(W,H),'#f8c6d8');img.paste(sc,(CX-sc.width//2,y0))
# soft light glow behind text for legibility
g=Image.new('L',(W,H),0);ImageDraw.Draw(g).ellipse((CX-760,250,CX+760,1120),fill=150);g=g.filter(ImageFilter.GaussianBlur(140))
img=Image.composite(Image.new('RGB',(W,H),'#fff7f9'),img,g)
d=ImageDraw.Draw(img)
INK,ACC,SOFT='#6e1235','#c2185b','#9a5a73'
d.text((CX,380),'M O H O N   M A A F',font=F('dm-sans-600',52),fill=SOFT,anchor='mm')
d.text((CX,560),'Hari Ini',font=F('playfair-display-500-italic',200),fill=INK,anchor='mm')
d.text((CX,770),'Libur',font=F('playfair-display-700',290),fill=ACC,anchor='mm')
d.line((CX-260,965,CX-60,965),fill=SOFT,width=4);d.line((CX+60,965,CX+260,965),fill=SOFT,width=4)
d.text((CX,965),'♡',font=F('dm-sans-500',50),fill=ACC,anchor='mm') if False else d.ellipse((CX-12,953,CX+12,977),fill=ACC)
d.text((CX,1045),'sampai jumpa besok',font=F('cormorant-garamond-500-italic',84),fill=SOFT,anchor='mm')
d.rounded_rectangle((330,2470,1830,2770),radius=52,fill='#fff4f8',outline='#f3a6c4',width=6)
d.text((CX,2555),'BESOK BUKA KEMBALI',font=F('dm-sans-700',58),fill=ACC,anchor='mm')
d.text((CX,2670),'Sabtu, 12 Desember 2026',font=F('playfair-display-600',100),fill=INK,anchor='mm')
r=frame.copy();r.paste(img,(0,0),mask);r.save('/tmp/gen/f81.png',optimize=True);r.resize((600,800)).save('/tmp/gen/f81p.png')
