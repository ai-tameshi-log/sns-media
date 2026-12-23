from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from scipy import ndimage as N
bg=Image.open('ebg.jpg').convert('RGB');W,H=bg.size
f=Image.open('f73.png').convert('RGB').resize((W,int(1280*W/704)),Image.LANCZOS)
f=f.crop((0,(f.height-H)//2,W,(f.height-H)//2+H))
a=np.asarray(f).astype(int)
dark=a.sum(2)<260                      # 太い線
box=np.zeros(dark.shape,bool);box[690:1580,50:985]=1
m=dark&box
m=N.binary_closing(m,iterations=3)
m=N.binary_fill_holes(m)
l,n=N.label(m);s=N.sum(m,l,range(1,n+1));m=l==(np.argmax(s)+1)
m=N.binary_opening(m,iterations=2)
al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
k=f.convert('RGBA');k.putalpha(al);k=k.crop(al.getbbox());print(k.size)
k.save('kurumi_pet.png')
s=.72;k=k.resize((int(k.width*s),int(k.height*s)),Image.LANCZOS)
mo=Image.open('../k2/lib/momoka.png');h=575;mo=mo.resize((int(mo.width*h/mo.height),h),Image.LANCZOS)
G=1500;kx=14;mx=W-mo.width-8
sh=Image.new('L',bg.size,0);d=ImageDraw.Draw(sh);d.ellipse((kx+60,G-30,kx+k.width+20,G+22),fill=120);d.ellipse((mx+120,G-30,W-10,G+22),fill=120)
sh=sh.filter(ImageFilter.GaussianBlur(9));bg.paste((120,85,60),(0,0),sh)
bg.paste(mo,(mx,G-h),mo);bg.paste(k,(kx,G-k.height),k)
bg.save('first2.jpg',quality=95);bg.resize((504,896)).save('x.jpg');print(kx+k.width,mx)
