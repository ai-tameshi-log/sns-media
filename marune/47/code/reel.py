import cv2,numpy as np,subprocess,sys,math
from posts import P,REEL
W,H,FPS=1080,1920,24
rd=lambda n:cv2.imread(f'lay/{n}.png',cv2.IMREAD_UNCHANGED)
def prem(s):
    a=s[...,3:].astype(np.uint16);return (s[...,:3].astype(np.uint16)*a//255).astype(np.uint8),cv2.merge([255-s[...,3]]*3)
def put(d,L,M=None):
    c,ia=L
    if M is not None:c=cv2.warpAffine(c,M,(W,H));ia=cv2.warpAffine(ia,M,(W,H),borderValue=(255,)*3)
    return cv2.add(cv2.multiply(d,ia,scale=1/255),c)
G=prem(rd('grain'))
def aff(sx,sy,cx,cy,dy=0):return np.float32([[sx,0,cx-sx*cx],[0,sy,cy-sy*cy+dy]])
for k in P:
    out='out/m47_reel12s.mp4'
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss','0','-t','12','-i','marune35.mp4','-map','0:v','-map','1:a','-af','afade=t=out:st=10.8:d=1.2','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-t','12','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for si,i in enumerate(REEL):
        n=f'{k}_{i+1}';bg=rd(n+'_bg')[...,:3];c,b,p,t=[prem(rd(f'{n}_{l}')) for l in 'cbpt']
        s=P[k][i];has=bool(s[4])
        for f in range(3*FPS):
            u=f/FPS;T=si*3+u
            br=1+.013*math.sin(T*2*math.pi/2.6)
            blink=s[2]!='sleep' and (1.5<u<1.66)
            im=put(bg,b if blink else c,aff(1-(br-1)*.6,br,505,1475))
            if has:
                if si==0 or u>.4:pz,py=1,(5*math.sin(T*2.2))
                else:e=u/.4;pz=1+.12*math.sin(e*math.pi)*(1-e*.3);py=0
                im=put(im,p,aff(pz,pz,s[4][0][1],s[4][0][2],py*.6))
            z=1+.05*max(0,u-(.6 if si==0 else 0))/3
            im=cv2.warpAffine(im,aff(z,z,505,1180),(W,H),borderMode=cv2.BORDER_REPLICATE)
            im=put(put(im,t),G);ff.stdin.write(im.tobytes())
    ff.stdin.close();ff.wait()
