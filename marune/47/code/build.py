import subprocess,os,sys,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
from parts import *; from posts import P,REEL
W,H=1080,1920;os.makedirs('lay',exist_ok=True);os.makedirs('out',exist_ok=True)
wc={"green":"#DDE8CF","yellow":"#F4E3BF","blue":"#D9E4EA","pink":"#F3DDD3"}
def ras(name,body):
    open(f'lay/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}{body}</svg>')
    subprocess.run(['rsvg-convert',f'lay/{name}.svg','-o',f'lay/{name}.png'],check=True)
def layers(k,i,s):
    L,pose,face,w,props,dx,sc,small=s;n=f'{k}_{i+1}'
    ras(n+'_bg',f'<rect width="{W}" height="{H}" fill="{PAPER}"/><g filter="url(#wash)"><ellipse cx="505" cy="1130" rx="470" ry="420" fill="{wc[w]}"/></g><g filter="url(#handtxt)"><ellipse cx="505" cy="1480" rx="440" ry="36" fill="#E9DCC6"/></g>')
    z=3.53*sc;x=505+dx-150*z;y=1475-267*z
    for t,f in(('c',face),('b','sleep' if face in('normal','blank') else face)):
        m=marune(pose,f)
        if t=='b' and face!='sleep':m=m.replace(zz(),'')
        ras(f'{n}_{t}',f'<g transform="translate({x} {y}) scale({z})"><g filter="url(#hand)">{m}</g></g>')
    ras(n+'_p','<g filter="url(#handtxt)">'+''.join(f'<g transform="translate({x} {y}) scale({z})">{g}</g>' for g,x,y,z in props)+'</g>')
    t=''.join(f'<text x="505" y="{560+j*122}" text-anchor="middle" font-family="{FONT}" font-size="96" fill="{INK}" letter-spacing="2">{l}</text>' for j,l in enumerate(L))
    if small:t+=f'<text x="505" y="775" text-anchor="middle" font-family="{FONT}" font-size="56" fill="#B5634F">{small}</text>'
    ras(n+'_t',t)
ks=list(P)
with ThreadPoolExecutor(2) as ex:list(ex.map(lambda a:layers(*a),[(k,i,s) for k in ks for i,s in enumerate(P[k])]))
ras('grain',f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".55"/>')
rd=lambda n:cv2.imread(f'lay/{n}.png',cv2.IMREAD_UNCHANGED)
def over(d,s):
    a=s[...,3:].astype(np.uint16);return ((d.astype(np.uint16)*(255-a)+s[...,:3].astype(np.uint16)*a)//255).astype(np.uint8)
for k in ks:
    row=[]
    for i in range(5):
        n=f'{k}_{i+1}';im=rd(n+'_bg')[...,:3]
        for l in 'cpt':im=over(im,rd(f'{n}_{l}'))
        im=over(im,rd('grain'));cv2.imwrite(f'out/m47_{i+1}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,93]);row.append(cv2.resize(im,(324,576),interpolation=cv2.INTER_AREA))
    cv2.imwrite('sheet.jpg',np.hstack(row))
