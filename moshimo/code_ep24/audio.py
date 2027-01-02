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
# 第24話 こたつ
def tone2(f0,f1,d,g,t,k=3):
    n=int(d*SR);x=np.arange(n)/SR;P(t,np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*x/d)/SR)*np.exp(-x*k/d)*np.minimum(1,x/.006),g)
def buzz(t,g=.3):
    for q in(0,.24):P(t+q,_tone(155,.2,.004,.12,(1,.7,.45,.25)),g)
def hit(t,f=523,g=.34): # 決めの一言
    P(t,thud_soft(),.5)
    for h in(0,4,7,12):P(t+.01,_tone(f*2**(h/12),.9,.006,.28,(1,.3)),g*.42)
pop=lambda t,f=520,g=.25:tone2(f*.7,f*1.3,.1,g,t,2)
T=[C[k] for k in range(len(L))]
for k in range(1,25):P(T[k]-.06,whoosh_soft(.18,k),.22)
# 0-2
tone2(300,420,.5,.12,.3);tone2(300,460,.5,.12,1.0);P(T[1],whoosh_soft(.4),.5);P(T[1]+.3,thud_soft(),.5);buzz(T[1]+.38,.34);buzz(T[1]+.95,.2)
P(T[2],whoosh_soft(.5),.4);P(T[2]+.95,chime_soft(784),.2)
# 3-4
P(T[3]+.1,whoosh_soft(.7,4),.3)
n=int(1.1*SR);x=np.arange(n)/SR;P(T[3]+1.35,band(n,250,900)*np.sin(np.pi*x/1.1)*(.6+.4*np.sin(2*np.pi*11*x)),.2);hit(T[4]+.55)
# 5
for k in range(14):P(T[5]+.1+k*.16,tap(),.1+.03*(k%2))
# 6-7
for k in range(9):P(T[6]+.1+k*.31,thud_soft(),.42)
for k in range(7):P(T[7]+.1+k*.31,thud_soft(),.5)
hit(T[7]+.6,392,.42)
# 8-10
for j_ in range(3):
    foot(T[8]+j_*.95,T[8]+j_*.95+.9,.11,.2);buzz(T[8]+j_*.95+.06,.16);pop(T[8]+(j_+1)*.95-.08,700,.22)
pop(T[9]+.3,440);pop(T[9]+.5,560);hit(T[10]+.6)
# 11
n=int(1.1*SR);x=np.arange(n)/SR;P(T[11]+.5,band(n,120,500)*(.5+.5*np.sin(2*np.pi*4*x))*np.sin(np.pi*x/1.1),.35);P(T[11]+1.5,thud_soft(),.5);buzz(T[11]+1.58,.32)
# 12-13
pop(T[12]+.1,620,.2);P(T[12]+.3,chime_soft(1046),.1)
foot(T[13],T[13]+3.55,.105,.18)
for k in range(9):P(T[13]+k*.4,whoosh_soft(.3,k+20),.34)
for k in range(20):P(T[13]+k*.165,_tone(330*2**(k/20),.12,.004,.04,(1,.4)),.17)
# 14-16
P(T[14]+.25,thud_soft(),.5);tone2(330,220,.9,.18,T[14]+.3);P(T[15]+.15,coin_soft(),.28)
for k,h in enumerate((0,4,7,12)):P(T[16]+.05+k*.09,pon(523*2**(h/12)),.3)
P(T[16]+.45,chime_soft(1046),.2)
# 17-18
P(T[17]+.05,whoosh_soft(.5),.4);P(T[17]+.5,thud_soft(),.45);P(T[17]+1.2,_tone(98,1.0,.02,.5,(1,.4)),.3);P(T[18],thud_soft(),.8);P(T[18],low_soft(),.5)
for k in range(4):P(T[18]+1.0+k*.85,_tone(82,.4,.01,.15,(1,.5)),.35)
# 19 無音→ 20
P(T[19]+.05,_tone(1400,.12,.002,.03),.06);hit(T[20]+.5,196,.55);tone2(300,110,1.0,.2,T[20]+.1)
# 21
foot(T[21],T[21]+3.75,.11,.2)
for k in range(6):P(T[21]+k*.63,whoosh_soft(.35,k+40),.34);pop(T[21]+k*.63+.3,500+k*40,.15)
# 22-24
P(T[22]+.05,chime_soft(659),.2);tone2(330,300,1.0,.06,T[22]+1.4);P(T[23]+.9,whoosh_soft(.6),.25);P(T[24]+.15,whoosh_soft(.4),.3)
for k in range(3):P(T[24]+.7+k*.16,tap(),.24)
pop(T[24]+1.7,520,.25);P(T[24]+2.2,thud_soft(),.35)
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
for a0,a1 in((T[1]+.3,T[1]+1.4),(T[17]+1.1,T[20]+.45)):g_[int(a0*SR):int(a1*SR)]=0
g_=np.convolve(g_,np.ones(1200)/1200,'same');am+=mu/np.abs(mu).max()*.2*g_
m=fx+am;m=np.tanh(m*1.5)/1.5;m[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR));m*=.9/np.abs(m).max()
o=wave.open('mix.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes());o.close();print(C[-1],N/SR)
