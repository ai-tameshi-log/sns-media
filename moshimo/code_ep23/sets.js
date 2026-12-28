import {THREE,C,cl,ez,eo,back,lerp,rnd,mat,mesh,box,cyl,sph,cap,G,at,panel,tx,sign,glow,doll,bag,gift,snow,lights,pt,cam,shot,FONT} from './lib.js';
export const SC=(bg,fog)=>{const s=new THREE.Scene();s.background=new THREE.Color(bg);if(fog)s.fog=new THREE.Fog(fog[0],fog[1],fog[2]);return s};
export const man=(o={})=>doll({coat:C.green,scarf:C.red,hair:'#2E2119',seed:3,...o});
export const mom=(o={})=>doll({coat:'#B4573C',hair:'#8d8781',style:'bun',apron:C.cream,brow:'#77706a',glasses:1,seed:8,...o});
export const cast=[{coat:'#3E6E8E',hair:'#2b2320'},{coat:'#D98C3A',style:'bob',hair:'#5b3a24'},{coat:'#7A4B6B',style:'tail',hair:'#2a1d18'},{coat:'#5C7C4A',hair:'#6b4a2a',hat:C.red},{coat:'#C9A24A',style:'bob',hair:'#33241c'},{coat:'#8A3B32',hair:'#231a16',glasses:1},{coat:'#4F5D75',style:'bun',hair:'#5a4636'},{coat:'#D9CDB4',hair:'#40302a',hat:C.green}];
export const GREEN='#2E8B57';
// スマホ
export function phone(s=1){const b=box(.66,1.3,.07,'#15191c',0,0,0,.05);const p=panel(.58,1.2,420,()=>{});p.position.z=.0365;const g=G(b,p);g.scale.setScalar(s);
 g.draw=(o)=>p.userData.redraw((x,W,H)=>{const r=x.createLinearGradient(0,0,0,H);r.addColorStop(0,o.bg0??'#F7F0DF');r.addColorStop(1,o.bg1??'#E9DCBF');x.fillStyle=r;x.fillRect(0,0,W,H);tx(x,o.time,W/2,H*.075,W*.085,'#5b5344');x.fillStyle=o.barC??C.green;x.beginPath();x.roundRect(W*.07,H*.14,W*.86,H*.1,14);x.fill();tx(x,o.bar,W/2,H*.19,W*.095,'#fff');tx(x,o.label,W/2,H*.33,W*.1,'#7b705c');const v=o.val;tx(x,v,W/2,H*.44,Math.min(W*.2,W*.9/v.length*1.3),o.col??'#1a1a1a');x.fillStyle='#d6c7a4';x.fillRect(W*.1,H*.54,W*.8,3);(o.rows??[]).forEach((q,i)=>{tx(x,q[0],W*.1,H*(.61+i*.085),W*.07,'#7b705c','left',700);tx(x,q[1],W*.9,H*(.61+i*.085),W*.075,q[2]??'#443d30','right')});
  if(o.pop>0){const k=o.pop;x.save();x.translate(W/2,H*.26);x.scale(k,k);x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=24;x.fillStyle='#fff';x.beginPath();x.roundRect(-W*.45,-H*.085,W*.9,H*.17,24);x.fill();x.shadowBlur=0;tx(x,o.popT,-W*.4,-H*.045,W*.065,'#8b7f69','left',700);tx(x,o.popV,0,H*.022,W*.155,o.popC??C.red);x.restore()}});return g}
// 居間
export function living(seed=1,o={}){const day=!!o.day;const s=SC(day?'#cfe3ea':'#0c1518');const LG=lights(s,day?{sky:'#dcecf2',gr:'#7a5a3a',hi:1.0,key:'#fff0d2',ki:2.0,kp:[-2.6,4.2,3.2],tgt:[0,.6,0],sz:4.5}:{sky:'#6f8f9f',gr:'#5a3a22',hi:.55,key:'#ffcf95',ki:1.5,kp:[-2.6,4.2,3.2],tgt:[0,.6,0],sz:4.5});
 s.add(box(7,.1,7,'#8F8A58',0,-.05,0));for(let i=-3;i<=3;i++)s.add(box(.05,.012,7,'#4e4a2c',i*1.05,.004,0));
 const W='#C9B48C';s.add(box(7,1.0,.14,W,0,.5,-2.6),box(7,1.2,.14,W,0,3.2,-2.6),box(2.1,1.7,.14,W,-2.45,1.8,-2.6),box(2.1,1.7,.14,W,2.45,1.8,-2.6),box(.14,3.8,7,'#BFA87E',-3.4,1.9,0),box(.14,3.8,7,'#BFA87E',3.4,1.9,0));
 for(const x of[-1.45,0,1.45])s.add(box(.09,1.75,.16,C.woodD,x,1.82,-2.55));for(const y of[.98,1.82,2.66])s.add(box(3,.08,.16,C.woodD,0,y,-2.55));
 // 窓の外の街
 const sky=mesh(new THREE.PlaneGeometry(16,9),new THREE.MeshBasicMaterial({color:day?'#bfe0f0':'#142a3d'}),0,3,-9,false);s.add(sky);const win=[],bld=new THREE.MeshBasicMaterial({color:day?'#8eaab8':'#0b1a26'});
 for(let i=0;i<13;i++){const h=1+rnd(i+seed)*2.2;s.add(mesh(new THREE.BoxGeometry(.85,h,.5),bld,-5.4+i*.9,h/2-.3,-7.4,false));for(let k=0;k<5;k++)if(rnd(i*9+k)>.4){const w=mesh(new THREE.PlaneGeometry(.12,.14),new THREE.MeshBasicMaterial({color:'#ffd98a'}),-5.65+i*.9+(k%3)*.24,.35+rnd(i*3+k)*h*.7,-7.13,false);w.visible=!day;s.add(w);win.push(w)}}
 // こたつ
 const kt=new THREE.Group();s.add(kt);const q=mesh(new THREE.CylinderGeometry(.95,1.5,.52,4,1),'#A83A2A',0,.26,.2);q.rotation.y=Math.PI/4;kt.add(q);for(const k of[0,1]){const st=mesh(new THREE.CylinderGeometry(1.0+k*.19,1.03+k*.19,.05,4),C.cream,0,.44-k*.17,.2);st.rotation.y=Math.PI/4;kt.add(st)}kt.add(box(1.75,.08,1.75,C.wood,0,.56,.2,.03));
 kt.add(cyl(.26,.17,.1,C.woodD,.58,.65,-.12));for(const[x,y,z]of[[.5,.74,-.05],[.66,.74,-.06],[.58,.74,-.22],[.58,.85,-.11]])kt.add(sph(.095,'#F08A24',x,y,z,14));kt.add(cyl(.075,.06,.15,C.cream,-.62,.67,-.2));kt.visible=!o.nok;
 // 棚・テレビ・暦・時計・電灯
 s.add(box(1.1,.7,.5,C.woodD,-2.6,.35,-2.1,.02),box(.95,.62,.07,'#16191b',-2.6,1.08,-2.1,.02));const tv=sign(o.tv??'ニュース',.86,.52,'#1d3b4a','#ffe9b8',{glow:1});tv.position.set(-2.6,1.08,-2.06);s.add(tv);
 s.add(box(.95,1.5,.45,C.woodD,2.7,.75,-2.1,.02));for(let i=0;i<9;i++)s.add(box(.075,.3+rnd(i)*.1,.24,[C.red,C.green,C.gold,'#3E6E8E',C.cream][i%5],2.36+i*.085,1.68,-2.08));
 const cl_=G(cyl(.27,.27,.06,C.woodD,0,0,0,30),cyl(.235,.235,.07,C.cream,0,.004,0,30));cl_.rotation.x=Math.PI/2;cl_.position.set(-2.35,2.35,-2.5);s.add(cl_);s.add(box(.02,.13,.01,C.ink,-2.35,2.41,-2.455),box(.014,.19,.01,C.ink,-2.35,2.44,-2.45));
 const cd=o.cal??['1月','7'];const cal=panel(.5,.62,300,(x,w,h)=>{x.fillStyle=C.cream;x.fillRect(0,0,w,h);x.fillStyle=C.red;x.fillRect(0,0,w,h*.24);tx(x,cd[0],w/2,h*.12,h*.15,'#fff');tx(x,cd[1],w/2,h*.62,h*.5,C.ink)},{lit:1});cal.position.set(2.35,2.4,-2.52);s.add(cal);
 const bm=new THREE.MeshStandardMaterial({color:'#fff',emissive:'#ffe0a8',emissiveIntensity:day?.3:3});const bulb=mesh(new THREE.SphereGeometry(.1,18,12),bm,0,2.82,.2);
 s.add(cyl(.01,.01,.9,'#222',0,3.4,.2),mesh(new THREE.ConeGeometry(.42,.26,24,1,true),new THREE.MeshStandardMaterial({color:'#E9D9AE',side:THREE.DoubleSide,emissive:'#ffcf85',emissiveIntensity:day?.1:.6}),0,2.9,.2),bulb);const lg=glow('#ffc77a',2.6,0,2.8,.2,day?0:.35);s.add(lg);const lp=pt(s,'#ffbf73',day?0:9,0,2.6,.3,9);
 return{s,tv,LG,sky,win,bm,lg,lp,bld}}
// 街の通り（店が並ぶ）
export function street(night=false,snowy=false,str=true){const s=SC(night?'#0d1a24':'#C79A6B',night?['#0d1a24',9,26]:['#C79A6B',9,28]);
 lights(s,night?{sky:'#53788f',gr:'#4b3526',hi:.6,key:'#a9c4d8',ki:.7,kp:[-4,8,5],tgt:[0,0,-3],sz:9}:{sky:'#ffe2bd',gr:'#6b4a34',hi:.75,key:'#ffd09a',ki:2.1,kp:[-5,7,6],tgt:[0,0,-3],sz:9});
 s.add(box(24,.1,40,snowy?'#D9DEDD':'#8a7b6b',0,-.05,-10));for(let i=0;i<16;i++)s.add(box(5.2,.012,.05,snowy?'#c1c9c9':'#6e6154',0,.004,4-i*1.6));
 const nm=['やおや','くつ','パン','時計','家電','ふとん','薬','花'],cs=[C.red,C.green,C.gold,'#3E6E8E','#7A4B6B','#5C7C4A','#B4573C','#4F5D75'];
 for(let i=0;i<8;i++)for(const d of[-1,1]){const z=2.2-i*2.7,x=d*4.0,k=(i*2+(d>0?1:0))%8,h=3.6+rnd(k+3)*1.6;s.add(box(2.2,h,2.6,['#C7B08A','#B89B78','#D2C2A0','#A98A6B'][k%4],x+d*.4,h/2,z));const w=box(.06,1.15,1.7,mat('#ffdf9c',{e:'#ffc46b',ei:night?1.5:.5}),x-d*.72,.95,z);s.add(w);for(const q of[-.42,.42])s.add(box(.08,1.2,.05,C.woodD,x-d*.74,.95,z+q));
  for(let a=0;a<6;a++){const w1=box(.95,.05,.4,a%2?C.cream:cs[k],x-d*1.1,1.86,z-1+a*.4);w1.rotation.z=d*.38;s.add(w1)}const g=sign(nm[k],1.7,.46,cs[k],C.cream,{px:160,glow:night});g.position.set(x-d*.72,2.45,z);g.rotation.y=-d*Math.PI/2;s.add(g);if(snowy)s.add(box(2.3,.14,2.7,C.white,x+d*.4,h+.06,z,.05));
  for(let a=0;a<3;a++)s.add(box(.36,.3,.36,a%2?C.woodD:C.wood,x-d*1.05,.15,z-.8+a*.75,.02),sph(.13,cs[(k+a)%8],x-d*1.05,.36,z-.8+a*.75,10))}
 if(str)for(let i=0;i<6;i++)for(let a=0;a<13;a++){const u=a/12,x=-3.2+u*6.4,y=3.15-Math.sin(u*Math.PI)*.5,z=1-i*2.7;const b=sph(.06,mat('#c98a4a',{e:['#ffb84a','#ff8a5c','#ffe9b0'][a%3],ei:1.1}),x,y,z,8);b.castShadow=false;s.add(b);if(a%3==1)s.add(glow('#ffc87a',.75,x,y,z,night?.5:.22))}
 return s}
