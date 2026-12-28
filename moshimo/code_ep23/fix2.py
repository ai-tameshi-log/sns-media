import re
s=open('scenes.js').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b,1)
def fn(name,body):
    global s
    i=s.index('function '+name+'()'); j=s.index('\n// ',i) if '\n// ' in s[i:] else s.index('\nexport const SC_',i); s=s[:i]+body.strip()+s[j:]
fn('a2','''function a2(){const L=living(5,{day:1,cal:['1月','1'],tv:'2026年 元日'}),s=L.s,c=cam(40);const a=A({face:'o'}),g=gpa({face:'smile',scarf:0});at(a,-.62,.1,.5,.25);at(g,.62,.1,.5,-.3);a.legs(false);g.legs(false);s.add(a,g);const cal=spr(1.5,.95,(x,W,H)=>{x.fillStyle=C.cream;x.fillRect(0,0,W,H);x.fillStyle=C.red;x.fillRect(0,0,W,H*.3);tx(x,'2026年 1月1日',W/2,H*.16,H*.19,'#fff');tx(x,'2回目',W/2,H*.66,H*.5,C.ink)});cal.position.set(0,2.28,-.8);s.add(cal);const cu=cyl(.07,.055,.13,C.cream,.62,.67,.95,14);s.add(cu);
 return{s,c,up(t){a.idle(t);g.idle(t);cal.pop(back(t,.1,.3));a.userData.head.rotation.y=t<1.6?.0:.7*ez(t,1.6,.3);a.face(t<1.6?'o':'flat');arms(a,t<1.5?-2.4:-.7);g.userData.head.rotation.y=-.6*ez(t,1.9,.3);arms(g,-.6,-1.1-Math.max(0,Math.sin(t*1.5))*.4);shot(c,ez(t,0,5.2),[.2,1.6,5.6],[0,1.6,4.9],[0,1.3,0],[0,1.3,0],t)}}}
''')
# トランポリン：主人公がまん中
r("const d=[D(),Kid(),doll({...cast[2],seed:3})][i]","const d=[D(),A({face:'laugh'}),doll({...cast[2],seed:3})][i]")
r("const tr=[-.9","const X4=cross(.55);X4.position.set(.72,.75,1.3);s.add(X4);const R4=ring(s,0,.86,'#FF4A2A',.5);R4.position.y=.3;const tr=[-.9")
r("const u=(t*1.15+i*.37)%1,y=4*.85*u*(1-u);","const T4=3.7,k4=i===1&&t>T4;let u=i===1?((t-T4)*1.15%1+1)%1:(t*1.15+i*.37)%1;if(k4)u=0;const y=4*(i===1?.62:.85)*u*(1-u);")
r("d.face('laugh');q.children[1]","d.face(k4?'o':'laugh');if(k4)arms(d,-.5);q.children[1]")
r("shot(c,ez(t,0,5.4),[.5,1.9,6.7],[0,1.95,5.9],[0,1.3,-.2],[0,1.35,-.2],t)","X4.pop(back(t,4.0,.28));{const k=t>3.7?1+.5*Math.exp(-(t-3.7)*5):.01;R4.scale.set(k,k,1)}shot(c,t<3.7?ez(t,0,3.7):1,[.5,1.9,6.7],[0,1.95,5.9],[0,1.3,-.2],[0,1.35,-.2],t);if(t>3.7)c.position.z-=.7*eo(t,3.7,.5)")
# 飛行機：主人公
r("sit(doll({coat:'#5B2B6B',hair:'#c9b27a',seed:4,face:'laugh',scarf:C.gold}),0,.55)","sit(A({face:'laugh'}),0,.55)")
r("const x=cross();x.position.set(.72,.62,1.35)","const x=cross(.42);x.position.set(.52,.42,1.35)")
# 0.57秒
r("[-.95,-.2,.5].forEach","[-.95,-.28,.36].forEach");r("const T=[A(),Kid(),B()];[-.95","const T=[Kid(),A(),B()];[-.95");r("i===1?.6:.2);s.add(T[i])});const pl","i===1?.55:.15);s.add(T[i])});const pl")
r("(i===1?.74:1)*(1-cr)","(i===0?.74:1)*(1-cr)")
r("pl.position.set(1.05","pl.position.set(.95");r("g.position.set(1.05,1.16,.4)","g.scale.set(.5,.21,1);g.position.set(.86,1.16,.4)")
# 本番
r("const a=A({face:'flat',scarf:C.gold});at(a,0,0,.75)","const a=A({face:'flat'});at(a,0,0,.75)")
s=re.sub(r"if\(t>5\.1\)\{a\.rotation\.y=.*?\}\n","\n",s,1)
fn('a8','''function a8(){const L=living(6,{day:1,cal:['1月','1'],tv:'元日',nok:1}),s=L.s,c=cam(40);const mk=(d,x,col)=>{const f=G(box(1.0,.16,2.6,C.white,0,.08,0,.06),box(.62,.16,.42,'#dfe8ee',0,.24,-.98,.07));const kb=box(1.04,.34,1.75,col,0,.36,.34,.15);f.add(kb,box(1.06,.36,.28,C.cream,0,.37,-.46,.1));d.rotation.x=-Math.PI/2;d.position.set(0,.36,.42);d.legs(false);d.userData.aL.visible=d.userData.aR.visible=false;f.add(d);f.position.set(x,0,.1);s.add(f);return{d,kb}};const g=mk(gpa({face:'o'}),.56,'#3E6E8E'),a=mk(A({face:'o'}),-.56,'#B4573C');const Q=[g,a];const z=[0,1,2,3].map(i=>{const p=spr(.32,.32,(x,W,H)=>tx(x,'Z',W/2,H/2,H*.9,'#FFFAEC'));s.add(p);return p});const H0=L.LG.h.intensity,K0=L.LG.k.intensity;
 return{s,c,up(t){const m=t>2.9,k=ez(t,2.9,.35);L.LG.h.intensity=lerp(.35,H0,k);L.LG.k.intensity=lerp(.35,K0,k);L.sky.material.color.set(m?'#ffd9a0':'#142a3d');Q.forEach((q,i)=>{const b=Math.sin(t*2.1+i*1.4);q.kb.scale.y=1+.07*b;const w=t>(i?3.9:3.2);q.d.face(w?(i?(t>4.4?'laugh':'o'):'smile'):'o');q.d.userData.M.o.scale.set(.8,w?1.1:1.0+.35*b,.5);q.d.userData.E.forEach(e=>e.scale.y=w?1.25:.18)});z.forEach((p,i)=>{const u=(t*.45+i/4)%1;p.pop(m?0:Math.sin(u*3.14)*(.6+u));p.position.set((i%2?.35:-.75)+u*.4+Math.sin(u*6)*.1,.9+u*1.0,-.5)});shot(c,ez(t,0,6),[.25,3.4,4.0],[0,3.2,3.5],[0,.6,-.1],[0,.62,-.2],t)}}}
''')
fn('a9','''function a9(){const s=jinja(),c=cam(42);s.children.filter(o=>o.userData.aL).forEach(o=>o.visible=false);const g=gpa({scarf:C.red}),a=A({face:'smile'}),b=Kid({coat:'#B7A4D0',pant:'#B7A4D0',hat:'#8A6FB0'});at(a,-.62,0,.35,.25);at(g,.2,0,.25,-.1);at(b,.85,0,.6,-.35);s.add(a,g,b);const T=[a,g,b];const cup=T.map((d,i)=>{const q=cyl(.07,.055,.13,C.cream,0,0,0,14);s.add(q);return q});
 return{s,c,up(t){T.forEach((d,i)=>{d.idle(t);d.face('smile');const y=Math.max(0,Math.sin(t*1.3+i)),K=i===2?.7:1;arms(d,-.1,-1.3-y*.5);cup[i].position.set(d.position.x+Math.sin(d.rotation.y)*.4+.2*K,.98*K+y*.12,d.position.z+.4)});a.face(t>1.2&&t<3.4?'laugh':'smile');shot(c,ez(t,0,5),[-.3,1.5,5.4],[0,1.8,6.7],[0,1.1,0],[0,1.35,0],t)}}}
''')
fn('a10','''function a10(){const P=plaza(0),{s}=P,c=cam(42);const a=A({face:'laugh'}),g=gpa({face:'o'});at(a,-.6,0,.4);const f=G(box(.95,.14,2.0,C.white,0,.07,0,.05),box(.55,.13,.35,'#dfe8ee',0,.2,-.74,.06),box(1.0,.3,1.3,'#3E6E8E',0,.3,.26,.12));g.scale.setScalar(.78);g.rotation.x=-Math.PI/2;g.legs(false);g.userData.aL.visible=g.userData.aR.visible=false;g.position.set(0,.3,.3);f.add(g);f.position.set(.62,.5,.2);f.rotation.set(.62,-.1,0);s.add(a,f);
 return{s,c,up(t){P.sw.tick(t);P.bw('','');const u=(t%1.2)-.35,y=JP(u);a.blink(t);a.position.y=y;a.scale.y=1-(u<0?ez(u,-.35,.3)*.15:0);arms(a,y>0?-2.6:-.2);g.userData.E.forEach(e=>e.scale.y=.18);f.children[2].scale.y=1+.06*Math.sin(t*2.1);shot(c,ez(t,0,6),[0,1.7,6.0],[0,1.7,5.6],[0,1.4,0],[0,1.42,0],t)}}}
''')
r("Math.min(H*.6,W*1.55/b.length)","Math.min(H*.6,W*1.55/(b.length||1))")
r("export const SC_=[a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10]","export const SC_=[a0,a1,a2,a4,a5,a6,a3,a7,a8,a9,a10]")
open('scenes.js','w').write(s)
t=open('tm.js').read();t=re.sub(r'L=\[.*?\]','L=[5.6,4.6,5.4,5.8,5.8,5.4,6.2,7.4,6.0,4.8,5.6]',t);open('tm.js','w').write(t)
m=open('main.js').read()
i=m.index('const CAP=');j=m.index('function out(')
m=m[:i]+'''const CAP=[null,u=>u<2?['跳ぶのが、|早すぎた|','スローで見ると']:['|0.3秒|、足りない','先に、着地した'],['同じ1年を、|もう一度|','次の大みそかまで、365日'],u=>u<3.7?['|道具|に、頼る','貯金ぜんぶで、1台']:['ちょうど、|着地|','跳ねるものは、必ず落ちる'],u=>u<3.05?['|空|へ、逃げる','地面から、1万メートル']:['そこも、|床|','足の裏は、ついている'],u=>u<3.4?['|ぶら下がる|','3時間ならんで、やっと1本']:['|腕|が、先に負けた','0時の、5秒前'],null,u=>u<3?['5年分の、|本番|','練習 10万回']:u<5?['今度こそ、|成功|','広場の全員、空中']:['時計が、|1秒早い|','全員、置き去り'],u=>u<3?['もう、|寝る|','足の裏は、どこにもつかない']:['|越えた|','跳んでもいない'],['新しい年は、|静か|','来られたのは、寝ていた人'],null];
const TG=[0,['0時まで','0.3秒'],['主人公','2周目'],['主人公','2周目'],['主人公','3周目'],['主人公','4周目'],['主人公','5周目'],0,u=>u<2.9?['大みそか 21時','6周目']:['2027年','1月1日'],['2027年','1月1日'],0];
const BUB={2:[[.4,1.7,'え、また元日？',330,700],[2.3,5.1,'わしは、今年も9時に寝る',600,700]],4:[[.5,2.6,'地面なんて、ないもん',560,560]],5:[[1.7,3.3,'もう、無理…',560,560]],7:[[5.4,7.2,'また、2026年…？',540,735]],8:[[3.3,4.6,'明けとるぞ',760,620],[4.6,5.8,'…え？',330,620]],9:[[1.2,3.8,'6年、かかった…',370,600]]};
'''+m[j:]
m=m.replace("const T=TG[i];","let T=TG[i];if(typeof T==='function')T=T(u);").replace("if(i===3){const n=u>3.3","if(i===6){const n=u>3.3")
m=m.replace("['足がついてたら？',Y]],540,428,122)","['足がついてたら',Y],['置き去り？',R]],540,420,fit('足がついてたら置き去り？',100,980))").replace("[['今年に、',w],['置き去り',R]]","[['1人だけ、',w],['2026年',R]]")
i=m.index("const e=back(u,({1:"); k=m.index(",.28)",i); m=m[:i]+"const e=back(u,({1:u>=2&&2,3:u>=3.7&&3.7,4:u>=3.05&&3.05,5:u>=3.4&&3.4,7:u>=5?5:u>=3&&3,8:u>=3&&3})[i]||.05"+m[k:]
m=m.replace("['どうやって越す？',w]","['それでも、跳ぶ？',w]").replace("[['跳ぶ','#D9472B'],['ぶら下がる','#3E78A8'],['寝る','#6B7F3A']]","[['跳ぶ','#D9472B'],['寝る','#3E78A8']]").replace("540-330+j*330,1330","330+j*420,1330")
m=re.sub(r"\[\.75,\.6.*?\]\[i\]","[.75,.6,.5,.5,.4,.55,.5,.75,.35,.5,.75][i]",m);m=re.sub(r"\[0,0,-40.*?\]\[i\]","[0,0,-60,-60,0,-40,40,0,-60,0,60][i]",m)
open('main.js','w').write(m)
