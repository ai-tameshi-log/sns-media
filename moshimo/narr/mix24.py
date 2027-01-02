import numpy as np,wave,json,re,glob
SR=24000;n=[29696,43520,46592,45056,34304,43520,44544,33280,59392,43776,34816,53760,27136,54272,47104,34560,25344,48640,91904,11264,32000,69632,32512,52480,25088]
g=lambda f:np.frombuffer(open(glob.glob('/mnt/user-data/uploads/**/'+f,recursive=True)[0],'rb').read(),np.int16)/32768.
v=g('moshimo_ep24_v1.bin');assert len(v)==sum(n)
o=np.cumsum([0]+n);seg=[v[o[i]:o[i+1]] for i in range(25)]
D='/home/claude/sns-media/moshimo/code_ep24/'
L=json.loads(re.search(r'L=(\[.*?\])',open(D+'tm.js').read())[1]);C=np.concatenate([[0],np.cumsum(L)]);T=[(i,.75 if i==19 else .06,0,i) for i in range(25)]
w=wave.open(D+'mix.wav');m=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.;N=len(m);vo=np.zeros(N);prev=0
for (s,a,_,t),q in zip(T,seg):
    q=q.copy();d=len(q)/SR;st=C[s]+a
    if st<prev+.1:print('ずらす',t,round(prev+.12-st,2));st=prev+.12
    if st+d>C[s+1]:print('はみ出し',t,round(st+d-C[s+1],2))
    q[:240]*=np.linspace(0,1,240);q[-240:]*=np.linspace(1,0,240);q*=.09/np.sqrt((q[np.abs(q)>.01]**2).mean());i=int(st*SR);vo[i:i+len(q)]+=q[:N-i];prev=st+d
on=(np.convolve(np.abs(vo),np.ones(4800)/4800,'same')>.003).astype(float);on=np.convolve(on,np.ones(6000)/6000,'same')
g=.85/np.abs(vo).max();du=.62-.27*on;pass
x=m*du;y=vo*g+x;y*=.97/max(1,np.abs(y).max());s=on>.9;db=lambda z:20*np.log10(np.sqrt((z[s]**2).mean()))
print('声',round(db(vo*g),1),'効果音',round(db(x),1),'割合',round(s.mean(),2),N/SR)
o=wave.open(D+'final.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((y*32767).astype(np.int16).tobytes());o.close()
