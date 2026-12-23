import numpy as np,wave,re
from sfx_soft import *;from sfx_soft import _lp;from bgm_moshimo import bgm
SR=24000
w=wave.open('moshimo_ep19_voice_b.wav');v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.;assert w.getframerate()==SR
src=open('tm.js').read();VO=eval(re.search(r'VO=(\[.*?\])',src)[1]);D=eval(re.search(r'D=(\[.*?\])',src)[1]);g=eval(re.search(r'const g=(\[.*?\])',src)[1])
S=[.1]
for i in range(14):S.append(S[i]+D[i]+g[i])
END=S[14]+D[14]+3;N=int(END*SR);vo=np.zeros(N);fx=np.zeros(N)
for a,d,s in zip(VO,D,S):
    q=v[max(0,int((a-.03)*SR)):int((a+d+.06)*SR)].copy();f=int(.02*SR);q[:f]*=np.linspace(0,1,f);q[-f:]*=np.linspace(1,0,f);i=int((s-.03)*SR);vo[i:i+len(q)]+=q[:N-i]
def P(t,s,gn):
    i=int(t*SR);j=min(N,i+len(s));fx[i:j]+=s[:j-i]*gn
Z=3.9
for k in(.9,1.9,2.9):P(k,tap(),.10)
P(Z,thud_soft(),.36);P(Z,low_soft(),.26);P(Z+.05,whoosh_soft(1.0),.4)
B=S[1]-.2;P(B-.15,whoosh_soft(.6,3),.35);P(B+1.6,thud_soft(),.42)
for s in(S[2],S[3],S[5],S[6],S[7],S[8],S[9],S[10],S[13],S[14]):P(s-.4,whoosh_soft(.6,int(s)),.3)
P(S[2]-.15+2.3,pon(523.3),.2)
for k in range(4):P(S[4]-.12+k*.42,tap(),.16)
P(S[5]+.3,low_soft(),.14);P(S[6]-.15+1.5,thud_soft(),.28)
for k in range(1,4):P(S[7]-.15+k*1.05,pon(440),.14)
P(S[8]-.2+.35,pon(660),.2);P(S[9]+.5,low_soft(),.12)
P(S[11]-.35,pon(),.22);P(S[11]-.05,coin_soft(),.16)
K=S[12]-.35
for q in(1.55,1.95,2.9):P(K+q,tap(),.14);P(K+q,whoosh_soft(.5,9),.3)
P(K+3.0,chime_soft(),.17);P(S[13]+.6,coin_soft(),.07);P(S[14]+2.2,chime_soft(523.3),.10)
b=bgm(END);b*=.16/np.abs(b).max();duck=np.ones(N)
duck[int((Z+.2)*SR):int((B+.2)*SR)]=.3;duck=np.convolve(duck,np.ones(4800)/4800,'same');b*=duck
b[-int(1.8*SR):]*=np.linspace(1,0,int(1.8*SR));b[:int(.3*SR)]*=np.linspace(0,1,int(.3*SR))
vo*=.9/np.abs(vo).max();m=vo+fx+b;m*=.95/np.abs(m).max()
o=wave.open('mix.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes());print(END,len(vo)/SR)
