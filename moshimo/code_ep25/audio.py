# 第24話の音
import re,wave,json,numpy as np
from sfx_soft import *;from sfx_soft import _lp,_tone
L=json.loads(re.search(r'L=(\[.*?\])',open('tm.js').read())[1]);C=[0]
for l in L:C.append(C[-1]+l)
N=int(C[-1]*SR);fx=np.zeros(N);am=np.zeros(N);rng=np.random.default_rng(4)
def P(t,s,g,to=None):
    b=fx if to is None else to;i=int(t*SR);j=min(N,i+len(s))
    if i<N:b[i:j]+=s[:j-i]*g
def band(n,a,b): # なめらかな帯域ノイズ
    f=np.fft.rfft(rng.standard_normal(n));q=np.fft.rfftfreq(n,1/SR);f*=np.exp(-((np.log(q+1)-np.log((a*b)**.5))/(np.log(b/a)/2))**2);x=np.fft.irfft(f,n);return x/np.abs(x).max()
def bed(i,a,b,g,mod=0,k=1):
    n=int((L[i]+.1)*SR);x=band(n,a,b);t=np.arange(n)/SR
    if mod:x*=.65+.35*np.sin(2*np.pi*mod*t+np.sin(t*1.7))
    e=np.minimum(1,np.minimum(t/.15,(n/SR-t)/.15));P(C[i],x*e,g,am)
def rub(t0,t1,step,a,b,g): # ふく・こする音
    t=t0;k=0
    while t<t1:
        n=int(step*.8*SR);e=np.sin(np.pi*np.arange(n)/n)**1.5;P(t,band(n,a,b)*e,g*(.8+.2*(k%2)));t+=step;k+=1
def foot(t0,t1,step,g):
    t=t0
    while t<t1:P(t,_tone(95,.16,.005,.04,(1,.5)),g);t+=step
def coins(t,n=5,g=.13):
    for k in range(n):P(t+k*.11,coin_soft(),g*(1-.1*k))
def voice(t,f0,f1,d,g): # 言葉ではない短い声（あっ・おー）
    n=int(d*SR);x=np.arange(n)/SR;f=f0+(f1-f0)*x/d;p=2*np.pi*np.cumsum(f)/SR;s=sum(np.sin(p*h)*w for h,w in((1,1),(2,.55),(3,.35),(4,.14)));P(t,s*np.minimum(1,x/.03)*np.minimum(1,(d-x)/.08),g)
room=lambda i,g=.05:bed(i,90,420,g)
# 第25話 宿題
def tone2(f0,f1,d,g,t,k=3):
    n=int(d*SR);x=np.arange(n)/SR;P(t,np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*x/d)/SR)*np.exp(-x*k/d)*np.minimum(1,x/.006),g)
def buzz(t,g=.3):
    for q in(0,.24):P(t+q,_tone(155,.2,.004,.12,(1,.7,.45,.25)),g)
def hit(t,f=523,g=.34): # 決めの一言
    P(t,thud_soft(),.5)
    for h in(0,4,7,12):P(t+.01,_tone(f*2**(h/12),.9,.006,.28,(1,.3)),g*.42)
pop=lambda t,f=520,g=.25:tone2(f*.7,f*1.3,.1,g,t,2)
T=[C[k] for k in range(len(L))]
for k in range(1,26):P(T[k]-.06,whoosh_soft(.18,k),.22)
def flip(t,g=.35):P(t,whoosh_soft(.22,int(t*10)),g);P(t+.16,tap(),g*.5)
def scratch(t0,t1,st=.13,g=.1):rub(t0,t1,st,1400,4200,g)
def tick(t,f=1300,g=.12):P(t,_tone(f,.05,.001,.012),g)
# 0-3
for k in range(2):
    P(T[0]+.05+k*1.25,whoosh_soft(.7,k+3),.45);P(T[0]+.9+k*1.25,thud_soft(),.6)
pop(T[1]+.1,600,.2);tone2(392,784,.3,.2,T[1]+.9);scratch(T[2]+.5,T[2]+2.4,.5,.1)
for k in range(5):P(T[3]+.1+k*.39,thud_soft(),.3)
hit(T[3]+.4)
# 4-7
P(T[4]+.05,thud_soft(),.45);foot(T[4],T[4]+.4,.13,.2);pop(T[5]+.1,700,.2);foot(T[6],T[6]+.55,.13,.28);P(T[6]+.55,chime_soft(784),.16)
for k in range(18):tick(T[7]+.05+k*.125,1300 if k%2 else 1000,.16)
# 8-9
for k in range(4):tick(T[8]+.1+k*.45,1300 if k%2 else 1000,.18)
P(T[8]+.1,whoosh_soft(1.4,9),.3);P(T[8]+1.75,thud_soft(),.5);P(T[8]+2.0,chime_soft(1318),.18);hit(T[9]+.45,587)
# 10-11
foot(T[10],T[10]+3.1,.143,.2)
for k in range(3):tone2(880,1100,.12,.07,T[10]+.5+k*.8)
for k,h_ in enumerate((0,4,7,12)):P(T[11]+.05+k*.09,pon(523*2**(h_/12)),.3)
P(T[11]+.45,chime_soft(1046),.2)
# 12-15
for k in(12,13,14,15):
    for q in range(8):P(T[k]+q*.055,_tone(440*2**(q/8),.07,.003,.03,(1,.3)),.14)
foot(T[12],T[12]+2.2,.157,.14);bed(12,1800,5200,.03,3)
for k in range(5):P(T[13]+.2+k*.42,band(int(.3*SR),500,3000)*np.exp(-np.arange(int(.3*SR))/SR/.09),.2)
foot(T[14],T[14]+2.4,.08,.18);tone2(330,247,.7,.14,T[14]+1.6);P(T[15]+.3,chime_soft(880),.18)
# 16-18
flip(T[16]+.4,.5);P(T[16]+.75,_tone(1400,.12,.002,.03),.08);P(T[16]+.75,_tone(98,1.4,.02,.6,(1,.4)),.35)
for k in range(8):flip(T[17]+.25+k*.33,.42)
P(T[17]+.02,_tone(82,2.8,.02,1.4,(1,.4)),.28)
for k in range(5):P(T[18]+.1+k*.35,whoosh_soft(.2,k+60),.3)
tone2(330,200,.6,.2,T[18]+1.1)
# 19-22
P(T[19]+1.2,whoosh_soft(.6,70),.5);P(T[19]+1.9,tap(),.3);P(T[20],thud_soft(),.75);P(T[20],low_soft(),.4)
scratch(T[22]+.35,T[22]+2.0,.14,.2);P(T[22]+2.15,tap(),.25)
# 23-25 チャイム（自作のふし）
for k,f in enumerate((659,523,587,784)):P(T[23]-.35+k*.3,chime_soft(f)[:int(1.0*SR)]*np.linspace(1,0,int(1.0*SR)),.2)
pop(T[23]+.25,620,.25);hit(T[24]+.45,392,.4)
foot(T[25],T[25]+.5,.13,.2);P(T[25]+1.0,thud_soft(),1.0);P(T[25]+1.0,low_soft(),.6);P(T[25]+1.02,band(int(.3*SR),200,1500)*np.exp(-np.arange(int(.3*SR))/SR/.06),.3)
# 曲：軽い弦はじき（自作）
mu=np.zeros(N);be=60/126;ch=[[0,4,7],[9,12,16],[5,9,12],[7,11,14]];ml=[12,None,16,14,None,12,7,None,9,None,12,16,None,14,12,None]
def pl(t,f,g,d=.22):
    n=int(.5*SR);x=np.arange(n)/SR;P(t,(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)+.12*np.sin(6*np.pi*f*x))*np.exp(-x/d)*np.minimum(1,x/.003),g,mu)
for q in range(int(C[-1]/be*2)):
    t=q*be/2;c4=ch[(q//8)%4]
    if t>C[-1]-.5:break
    if q%4==0:pl(t,130.8*2**((c4[0]-(12 if c4[0]>6 else 0))/12),.5,.3)
    if q%4==2:
        for h in c4:pl(t,261.6*2**(h/12),.16)
    e=ml[q%16]
    if e is not None and (q//32)%2==1:pl(t,523.3*2**((e-12)/12),.16)
g_=np.ones(N)
for a0,a1 in((0,0.01),(T[16]+.7,T[18]),(T[19]+1.1,T[23]-.4),(T[25]+1.0,T[25]+1.9)):g_[int(a0*SR):int(a1*SR)]=0
g_=np.convolve(g_,np.ones(1200)/1200,'same');am+=mu/np.abs(mu).max()*.2*g_
m=fx+am;m=np.tanh(m*1.5)/1.5;m[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR));m*=.9/np.abs(m).max()
o=wave.open('mix.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes());o.close();print(C[-1],N/SR)
