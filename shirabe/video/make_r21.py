# しらべ係 リール21：内定が出たら、失業手当の残りは消える？（再就職手当）
# 90日分のマスが、内定の位置で「消える？」→ 再就職手当に変わる。数字は例（90日・日額5,000円）
import sys, math, subprocess, wave
import numpy as np
try: import cairo as C
except ImportError: import cairocffi as C
W,H,FPS,SR=1080,1920,30,24000
VO=[0,4.413,8.688,13.976,18.549,23.091,26.587,29.901,34.453]
D=[3.413,3.275,4.288,3.573,3.541,2.496,2.315,3.552,2.859]
GAP=.35; S=[.15]
for i in range(8): S.append(round(S[i]+D[i]+GAP,3))
END=round(S[8]+D[8]+2.6,2)
BG,CREAM,GOLD,RED,BLUE,GRAY,INK='#0F2629','#FFF8E6','#FFC94A','#FF7352','#6FA8FF','#3B4C4E','#12262B'
FONT='Noto Sans CJK JP'
def hx(h,a=1): h=h.lstrip('#'); return (int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
cl=lambda x,a=0,b=1: max(a,min(b,x))
ez=lambda t,a,d: (lambda x:x*x*(3-2*x))(cl((t-a)/d))
def pop(t,a,d=.3):
    x=cl((t-a)/d); return 0 if x<=0 else 1+2.4*(x-1)**3+1.4*(x-1)**2
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def text(c,s,x,y,size,col,a=1,al='c',stroke=0):
    if a<=0: return
    c.select_font_face(FONT,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(size); e=c.text_extents(s)[4]
    X=x-e/2 if al=='c' else (x if al=='l' else x-e); Y=y+size*.36
    if stroke: c.move_to(X,Y); c.text_path(s); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(stroke); c.set_source_rgba(*hx('#081416',a)); c.stroke()
    c.move_to(X,Y); c.set_source_rgba(*hx(col,a)); c.show_text(s)
def parts(c,ps,x,y,size,a=1,stroke=14):
    c.select_font_face(FONT,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(size); ws=[c.text_extents(p[0])[4] for p in ps]; X=x-sum(ws)/2
    for (s,col),w in zip(ps,ws): text(c,s,X,y,size,col,a,'l',stroke); X+=w
def bgs():
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); c.set_source_rgba(*hx(BG)); c.paint(); g=C.RadialGradient(540,860,60,540,860,1050); g.add_color_stop_rgba(0,.15,.38,.39,1); g.add_color_stop_rgba(1,.04,.11,.12,1); c.set_source(g); c.paint(); return s
BGS=bgs()
TS,GP=84,10; X0=(W-(10*TS+9*GP))/2; Y0=500
def tpos(i): return X0+(i%10)*(TS+GP), Y0+(i//10)*(TS+GP)
def tile(c,i,col,a=1,sc=1,dx=0,dy=0,mark=None):
    if a<=0 or sc<=0: return
    x,y=tpos(i); c.save(); c.translate(x+TS/2+dx,y+TS/2+dy); c.scale(max(sc,.001),max(sc,.001)); rr(c,-TS/2,-TS/2,TS,TS,14); c.set_source_rgba(*hx(col,a)); c.fill()
    if mark: text(c,mark,0,0,40,INK,a*.55)
    c.restore()
def seg(t):
    i=0
    while i<8 and t>=S[i+1]-.12: i+=1
    return i
def count(c,val,y,col,a=1,size=150,sc=1):
    c.save(); c.translate(540,y); c.scale(max(sc,.001),max(sc,.001)); text(c,f'{int(round(val)):,}円',0,0,size,col,a,'c',22); c.restore()
def grid_state(i,u,t):
    # 返り値：各マスの (色, 透明度, 拡大, dx, dy)
    out=[]
    for k in range(90):
        col,a,sc,dx,dy=CREAM,1,1,0,0
        if i==0:
            sc=pop(u,.02+k*.011,.22)
            if u>1.7 and k>=30: w=ez(u,1.7,.4); dx=math.sin(t*26+k)*5*w; a=1-.55*w*(.6+.4*math.sin(t*7+k*.4))
        elif i==1:
            if k<30: col,a=GRAY,.9
            else: q=ez(u,.15+(k-30)*.012,.25); col=GOLD if q>.5 else CREAM; sc=1+.18*math.sin(q*math.pi)
        elif i==2: sc=1+.08*math.sin(cl((u-.2-k*.008)/.3)*math.pi)
        elif i in(3,4,5,6):
            used={3:30,4:0,5:60,6:61}[i]; prev={3:0,4:30,5:0,6:60}[i]
            q=ez(u,.1,.5); cut=prev+(used-prev)*q
            if k<cut: col,a=GRAY,.9
            else:
                col=RED if (i==6 and u>.9) else GOLD
                if i==6 and u>.9: dx=math.sin(t*30+k)*3*math.exp(-(u-.9)*3)
        elif i==7: a=.28
        else: a=.0
        out.append((col,a,sc,dx,dy))
    return out
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); c.set_source_surface(BGS,0,0); c.paint()
    i=seg(t); u=t-(S[i]-.12)
    # 題
    ta=1 if i<8 else 1-ez(u,0,.3)
    rr(c,420,150,240,58,29); c.set_source_rgba(*hx(GOLD,ta)); c.fill(); text(c,'しらべ係',540,179,34,INK,ta)
    parts(c,[('内定',GOLD),('が出たら、',CREAM)],540,270,82,ta); parts(c,[('失業手当の',CREAM),('残り',GOLD),('は？',CREAM)],540,376,82,ta)
    # マス
    for k,(col,a,sc,dx,dy) in enumerate(grid_state(i,u,t)): tile(c,k,col,a,sc,dx,dy)
    # 内定のしるし
    if i==0 and u>1.2:
        x,y=tpos(30); p=pop(u,1.2,.3); c.save(); c.translate(x+TS/2,y+TS/2); c.scale(max(p,.001),max(p,.001)); c.rotate(-.12); rr(c,-110,-52,220,104,18); c.set_source_rgba(*hx(RED)); c.fill(); text(c,'内定',0,0,70,CREAM); c.restore()
    if i in(3,4,5,6) and u>.5:
        used={3:30,4:0,5:60,6:61}[i]
        if used:
            x,y=tpos(used); p=pop(u,.5,.25); c.save(); c.translate(x-GP/2 if used%10 else X0-GP/2,y+TS/2); c.scale(max(p,.001),max(p,.001)); rr(c,-8,-TS/2-8,16,TS+16,8); c.set_source_rgba(*hx(RED)); c.fill(); c.restore()
    # 下の読み
    Y=1470
    if i==0:
        text(c,'90日ぶんの失業手当',540,Y-40,54,CREAM,ez(u,.3,.3)*(1-ez(u,1.7,.3)),'c',12)
        q=pop(u,1.9,.3); c.save(); c.translate(540,Y-10); c.scale(max(q,.001),max(q,.001)); parts(c,[('残り60日は、',CREAM),('消える？',RED)],0,0,92); c.restore()
    elif i==1:
        q=pop(u,.1,.3); c.save(); c.translate(540,Y-50); c.scale(max(q,.001),max(q,.001)); parts(c,[('消えません',GOLD)],0,0,120); c.restore()
        parts(c,[('再就職手当',GOLD),('で、まとめて出る',CREAM)],540,Y+90,64,ez(u,1.2,.3))
    elif i==2:
        text(c,'例',540,Y-100,48,GOLD,ez(u,.1,.3),'c',10); q=pop(u,.5,.3); c.save(); c.translate(540,Y-20); c.scale(max(q,.001),max(q,.001)); parts(c,[('90日',GOLD),(' × ',CREAM),('1日5,000円',GOLD)],0,0,92); c.restore()
        text(c,'（1日の金額は、人によってちがいます）',540,Y+90,38,CREAM,ez(u,1.6,.3)*.85,'c',8)
    elif i in(3,4,5,6):
        n,r,amt={3:(60,70,210000),4:(90,70,315000),5:(30,60,90000),6:(29,0,0)}[i]
        lab={3:'残り60日以上',4:'90日まるごと残り',5:'残り30日以上',6:'残り29日以下'}[i]
        text(c,lab,540,Y-95,58,CREAM,ez(u,.2,.3),'c',12)
        if i!=6:
            parts(c,[(f'{n}日',GOLD),(' × 5,000円 × ',CREAM),(f'{r}%',GOLD)],540,Y-10,60,ez(u,.7,.3))
            k=ez(u,1.1,.9); count(c,amt*k,Y+140,GOLD,ez(u,1.0,.2),150,1+.08*math.sin(cl((u-2.0)/.3)*math.pi))
        else:
            q=pop(u,.9,.3); count(c,0,Y+90,RED,1 if u>.9 else 0,200,q)
    elif i==7:
        parts(c,[('ほかにも',CREAM),('条件',GOLD),('があります',CREAM)],540,880,76,ez(u,.1,.3))
        for j,sx in enumerate(['1年をこえて働く見込み','前の会社に戻るのではない','待期7日のあとに就職 など']):
            a=ez(u,.5+j*.35,.3); rr(c,150,985+j*112,780,90,20); c.set_source_rgba(*hx(CREAM,a*.95)); c.fill(); text(c,sx,540,1030+j*112,44,INK,a)
        q=pop(u,1.9,.3); c.save(); c.translate(540,Y+10); c.scale(max(q,.001),max(q,.001)); parts(c,[('決まったら、',CREAM),('ハローワークへ',GOLD)],0,0,78); c.restore()
    else:
        q=pop(u,.05,.3); c.save(); c.translate(540,560); c.scale(max(q,.001),max(q,.001)); text(c,'あなたなら？',0,0,120,CREAM,1,'c',20); c.restore()
        for j,(sx,col,sub) in enumerate([('早く決める',GOLD,'再就職手当＋お給料'),('もらい切る',BLUE,'90日ぶん、少しずつ')]):
            p=pop(u,.5+j*.9,.3); c.save(); c.translate(540,880+j*330); c.scale(max(p,.001),max(p,.001)); rr(c,-400,-120,800,240,36); c.set_source_rgba(*hx(col)); c.fill(); text(c,'AB'[j],-300,-10,110,INK); text(c,sx,60,-28,84,INK); text(c,sub,60,62,40,INK,.8); c.restore()
        text(c,'コメントで教えてください',540,1560,54,CREAM,ez(u,2.4,.4),'c',12)
    text(c,'出典：ハローワーク「再就職手当」（2026年12月確認）',540,1800,26,CREAM,.75); text(c,'金額は例です。1日の額には上限があり、ほかにも条件があります',540,1840,26,CREAM,.75)
    text(c,'音声 VOICEVOX:春日部つむぎ',540,1880,22,CREAM,.6)
    return s
def audio(out):
    w=wave.open('/mnt/user-data/uploads/Downloads/shirabe_r21_voice.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
    N=int(END*SR); vo=np.zeros(N)
    for a,d,s in zip(VO,D,S):
        q=v[int(a*SR):int((a+d+.05)*SR)].copy(); i=int(s*SR); vo[i:i+len(q)]+=q[:N-i]
    vo*=.9/np.abs(vo).max()
    def tone(f,d,dec): x=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*x)*np.exp(-x/dec)*np.minimum(1,x/.008)
    fx=np.zeros(N)
    def P(t,sg,g): i=int(t*SR); j=min(N,i+len(sg)); fx[i:j]+=sg[:j-i]*g
    P(S[0]+1.08,tone(110,.4,.09),.3); P(S[1]-.02,tone(660,.5,.15),.14)
    for i,f in((3,784),(4,880),(5,784)): P(S[i]-.12+2.0,tone(f,.6,.2),.12)
    P(S[6]-.12+.9,tone(98,.6,.12),.3)
    for j in range(2): P(S[8]-.12+.5+j*.9,tone(523.3+130*j,.4,.12),.12)
    o=wave.open(out,'w'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); m=vo+fx; m*=.95/np.abs(m).max(); o.writeframes((m*32767).astype(np.int16).tobytes())
if __name__=='__main__':
    print('END',END,S)
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2:]]; sh=C.ImageSurface(C.FORMAT_RGB24,270*len(ts),480); c=C.Context(sh)
        for k,t in enumerate(ts): c.save(); c.translate(270*k,0); c.scale(.25,.25); c.set_source_surface(frame(t),0,0); c.paint(); c.restore()
        sh.write_to_png('still.png')
    else:
        audio('mix.wav')
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','mix.wav','-stream_loop','-1','-i','/mnt/user-data/uploads/Downloads/2_23_AM.mp3','-filter_complex',f'[2:a]volume=0.10,afade=t=out:st={END-1.5}:d=1.5[b];[1:a][b]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5[a]','-map','0:v','-map','[a]','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','48000','-t',str(END),'-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
        for n in range(int(END*FPS)): p.stdin.write(bytes(frame(n/FPS).get_data()))
        p.stdin.close(); p.wait()
