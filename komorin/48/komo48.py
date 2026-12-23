# こもりん 新しい型（1222版 komo.py と同じ処理）。絵は sheet.png（ChatGPT 8コマ、1536x1024）。
import cv2,numpy as np,subprocess,math,os
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,24
xs=[(18,378),(402,746),(768,1120),(1148,1516)];ys=[(64,476),(528,952)]
S=cv2.imread('sheet.png')
pan=[S[a:b,p:q] for a,b in ys for p,q in xs]
K="08_年をこす人へ"
a,b,c,e=1,3,4,5
T=["今年、|休んだ人へ。","あったかいの、|持ってきたよ。","大そうじは、|できてなくていい。","休んだ一年も、|ちゃんと一年。","休んでいる人へ、|そっと送ってね。"]
AW,AH,AX,AY=860,1040,75,665
def art(i,z=1,cx=.5,cy=.5):
    im=pan[i-1]
    if z>1:
        h,w=im.shape[:2];ww,hh=w/z,h/z;x=min(max(cx*w-ww/2,0),w-ww);y=min(max(cy*h-hh/2,0),h-hh);im=im[int(y):int(y+hh),int(x):int(x+ww)]
    h,w=im.shape[:2];s=max(AW/w,AH/h);im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    y=(im.shape[0]-AH)//2;x=(im.shape[1]-AW)//2;im=im[y:y+AH,x:x+AW]
    bl=cv2.GaussianBlur(im,(0,0),2.2);return cv2.addWeighted(im,1.45,bl,-.45,0)
m=np.zeros((AH,AW),np.uint8);r=70
cv2.rectangle(m,(r,14),(AW-r,AH-14),255,-1);cv2.rectangle(m,(14,r),(AW-14,AH-r),255,-1)
for p in(r,AW-r):
    for q in(r,AH-r):cv2.circle(m,(p,q),r-14,255,-1)
m=cv2.GaussianBlur(m,(0,0),7);M3=cv2.merge([m]*3);I3=255-M3
def bg(i):
    s=cv2.resize(pan[i-1],(108,192));s=cv2.resize(cv2.GaussianBlur(s,(0,0),22),(W,H),interpolation=cv2.INTER_CUBIC)
    return cv2.addWeighted(s,.28,np.full((H,W,3),(228,240,247),np.uint8),.72,0)
def comp(B,A):
    o=B.copy();R=o[AY:AY+AH,AX:AX+AW];o[AY:AY+AH,AX:AX+AW]=cv2.add(cv2.multiply(A,M3,scale=1/255),cv2.multiply(R,I3,scale=1/255));return o
def text(t):
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);sz=96;L=t.split('|');F='/root/.fonts/YuseiMagic-Regular.ttf'
    while max(d.textlength(l,font=ImageFont.truetype(F,sz)) for l in L)>870:sz-=2
    f=ImageFont.truetype(F,sz)
    for j,l in enumerate(L):d.text((505,500+j*112),l,font=f,fill=(78,64,56,255),anchor='ms')
    return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
def pre(s):al=cv2.merge([s[...,3]]*3);return cv2.multiply(s[...,:3],al,scale=1/255),255-al
def put(d,L):return cv2.add(cv2.multiply(d,L[1],scale=1/255),L[0])
yy,xx=np.mgrid[0:AH,0:AW].astype(np.float32)
wb=np.exp(-(((xx/AW-.5)/.36)**2+((yy/AH-.58)/.30)**2));ws=np.exp(-(((xx/AW-.5)/.28)**2+((yy/AH-.22)/.16)**2))
imgs=[(a,1),(a,1.45),(b,1),(c,1),(e,1)]
for j,(i,z) in enumerate(imgs):cv2.imwrite(f'out/k48_{j+1}.jpg',put(comp(bg(i),art(i,z,.5,.42)),pre(text(T[j]))),[cv2.IMWRITE_JPEG_QUALITY,92])
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-t','12','-i','r11.mp4','-map','0:v','-map','1:a','-af','afade=t=out:st=10.8:d=1.2','-c:v','libx264','-preset','veryfast','-b:v','1900k','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-t','12','-movflags','+faststart','out/k48_reel12s.mp4'],stdin=subprocess.PIPE)
prev=None
for si,(i,ti) in enumerate([(a,0),(b,2),(c,3)]):
    A=art(i);B=bg(i);TT=pre(text(T[ti]))
    for f in range(4*FPS):
        t=si*4+f/FPS;u=f/FPS;br=math.sin(t*2*math.pi/3);sw=math.sin(t*2*math.pi/4)
        z=1+.07*u/4
        mx=(xx-AW*.5)/z+AW*.5-13*sw*ws;my=(yy-AH*.5)/z+AH*.5+9*br*wb
        fr=put(comp(B,cv2.remap(A,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)),TT)
        if prev is not None and f<8:fr=cv2.addWeighted(fr,(f+1)/9,prev,1-(f+1)/9,0)
        ff.stdin.write(fr.tobytes())
    prev=fr
ff.stdin.close();ff.wait()
import glob
f=sorted(glob.glob('out/k48_?.jpg'));cv2.imwrite('s1.jpg',np.hstack([cv2.resize(cv2.imread(x)[239:1681],(300,400),interpolation=cv2.INTER_AREA) for x in f]))
