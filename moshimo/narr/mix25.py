import numpy as np,wave,json,re,glob
SR=24000;n=[52736, 54784, 54272, 35840, 30208, 24832, 35584, 36096, 70144, 34816, 69888, 46848, 40448, 42240, 48896, 42752, 38400, 69376, 29952, 53504, 77824, 9984, 46848, 46592, 33536, 50688]
g=lambda f:np.frombuffer(open(glob.glob('/mnt/user-data/uploads/**/'+f,recursive=True)[0],'rb').read(),np.int16)/32768.
v=g('moshimo_ep25_v1.bin');assert len(v)==sum(n)
o=np.cumsum([0]+n);seg=[v[o[i]:o[i+1]] for i in range(26)]
D='/home/claude/sns-media/moshimo/code_ep25/'
L=json.loads(re.search(r'L=(\[.*?\])',open(D+'tm.js').read())[1]);C=np.concatenate([[0],np.cumsum(L)]);T=[(i,.55 if i==21 else .06,0,i) for i in range(26)]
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
