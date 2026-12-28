# 第23話の音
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
# 0 花火と歓声の途中から→ぴたっと無音→風だけ
bed(0,300,1400,.0)
n=int(1.2*SR);P(0,band(n,350,1500)*np.linspace(1,.9,n),.2)
P(0,thud_soft(),.8);P(0,low_soft(),.45)
for k in range(8):voice(.0+k*.06,260+(k*53)%160,430+(k*37)%150,.7,.06)
for k in range(6):P(.05+k*.07,pon(523*2**([0,4,7,12,16,19][k]/12)),.2)
for k,t in enumerate((.35,.7)):P(t,thud_soft(),.45);P(t+.05,band(int(.4*SR),1500,4000)*np.linspace(1,0,int(.4*SR))**2,.16)
n=int(.5*SR);x=np.arange(n)/SR;P(.95,np.sin(2*np.pi*np.cumsum(300+2200*(x/.5)**2)/SR)*np.sin(np.pi*x/.5),.12);P(.9,whoosh_soft(.55),.6)
i0=int(1.42*SR);fx[i0:]*=0
n=int(4.1*SR);x=np.arange(n)/SR;P(1.5,band(n,180,520)*(.6+.4*np.sin(x*1.9))*np.minimum(1,x/.6)*np.minimum(1,(4.1-x)/.3),.11,am)
P(1.5,_tone(82,1.5,.01,.55,(1,.35)),.5);P(4.5,_tone(196,.6,.02,.25),.16)
# 1 スロー
bed(1,90,420,.06);n=int(1.9*SR);x=np.arange(n)/SR;P(C[1],np.sin(2*np.pi*np.cumsum(240-95*x/1.9)/SR)*np.sin(np.pi*x/1.9),.12)
for t in(.3,.8,1.3,1.7):P(C[1]+t,_tone(70,.25,.01,.07),.4)
P(C[1]+2,thud_soft(),.75);P(C[1]+2,low_soft(),.4)
X=lambda t:(P(t,_tone(147,.22,.004,.09,(1,.6,.3)),.32),P(t+.16,_tone(139,.4,.004,.14,(1,.6,.3)),.32))
X(C[1]+2.5)
# 2
room(2);P(C[2]+.1,chime_soft(523.3),.24);voice(C[2]+.45,300,440,.35,.08);voice(C[2]+2.4,170,150,.5,.07)
# 3 はねる
bed(3,220,950,.09,.7)
BO=lambda t,g=.26:(lambda n,x:P(t,np.sin(2*np.pi*np.cumsum(150+230*(1-np.exp(-x*14)))/SR)*np.exp(-x*9)*np.minimum(1,x/.006),g))(int(.35*SR),np.arange(int(.35*SR))/SR)
for k in range(4):BO(C[3]+3.7-(k+1)/1.15,.3)
for k in range(5):BO(C[3]+.25+k/1.15,.13)
for k,t in enumerate((.02,1.2,2.4,3.6)):P(C[3]+t,pon(330+k*70),.24)
P(C[3]+3.7,thud_soft(),.7);P(C[3]+3.7,low_soft(),.4);X(C[3]+4.0)
# 4 機内
bed(4,70,260,.17);P(C[4]+.2,chime_soft(659.3),.24);voice(C[4]+.6,300,360,.4,.06);P(C[4]+3.05,whoosh_soft(.5),.5);P(C[4]+3.1,thud_soft(),.6)
for k in range(5):P(C[4]+3.3+k*.14,tap(),.12)
X(C[4]+3.6)
# 5 鉄棒
bed(5,250,1100,.06,.3)
for k in range(6):P(C[5]+.4+k*.5,_tone(300+(k%2)*40,.22,.05,.08,(1,.5,.4)),.09)
voice(C[5]+1.7,260,220,.6,.08);P(C[5]+3.35,whoosh_soft(.4),.5);P(C[5]+3.73,thud_soft(),.75);P(C[5]+3.73,low_soft(),.4)
# 6 計算
bed(6,250,1100,.05,.3)
for k in range(5):BO(C[6]+.35+k*1.25,.16);P(C[6]+.92+k*1.25,thud_soft(),.28)
P(C[6]+1.0,whoosh_soft(.8),.3);P(C[6]+3.4,pon(523),.26);P(C[6]+4.0,pon(784),.26)
# 7 本番
bed(7,300,1300,.07,.4)
for k in range(3):P(C[7]+.3+k*1.0,_tone(131,.3,.004,.09,(1,.5)),.5);P(C[7]+.3+k*1.0,tap(),.3)
P(C[7]+2.4,whoosh_soft(.6),.3);BO(C[7]+3.0,.36);P(C[7]+3.3,thud_soft(),.7)
for k in range(8):voice(C[7]+3.3+k*.06,260+(k*53)%160,430+(k*37)%150,.8,.06);P(C[7]+3.3+k*.08,pon(523*2**([0,4,7,12,16,19,24,28][k]/12)),.2)
a_=int((C[7]+4.98)*SR);b_=int(C[8]*SR);fx[a_:]*=0;am[a_:b_]*=.15
n=int(.3*SR);x=np.arange(n)/SR;P(C[7]+4.98,np.sin(2*np.pi*np.cumsum(330*np.exp(-x*7))/SR)*(1-x/.3),.32);P(C[7]+5.25,low_soft(),.5);X(C[7]+5.1)
# 8 寝る
room(8,.03)
for k in range(2):P(C[8]+.3+k*1.4,band(int(.9*SR),110,330)*np.sin(np.pi*np.arange(int(.9*SR))/int(.9*SR))**2,.2)
for k in range(4):P(C[8]+2.9+k*.12,pon(523*2**([0,4,7,12][k]/12)),.2)
P(C[8]+2.95,chime_soft(784),.24);voice(C[8]+3.3,170,150,.4,.06);voice(C[8]+4.4,300,470,.45,.08)
# 9
bed(9,250,1100,.05,.25)
for k in range(6):P(C[9]+.3+k*.7,pon(1047*2**([0,-3,-5,0,4,2][k]/12)),.09)
P(C[9]+.05,_tone(110,2.2,.01,.8,(1,.5,.3)),.26)
# 10 問い
bed(10,300,1300,.05,.25);P(C[10]+.1,pon(440),.2)
for k in range(5):BO(C[10]+.35+k*1.2,.14)
for k in range(2):P(C[10]+.9+k*.35,pon(392+k*131),.24)
P(C[10]+2.4,chime_soft(523.3),.15)
m=fx+am;m=np.tanh(m*1.5)/1.5;m[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR));m*=.9/np.abs(m).max()
o=wave.open('mix.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes());o.close();print(C[-1],N/SR)
