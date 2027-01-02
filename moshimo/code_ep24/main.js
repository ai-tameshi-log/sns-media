import {THREE,C,cl,ez,eo,back,lerp,FONT,tx} from './lib.js';
import {CUT,END,L} from './tm.js';
import {SC_} from './scenes.js';
import VD from './vd.json';
const W=1080,H=1920,Y='#FFD23A',w='#FFFDF5',R='#FF6A4A',PK='#FFB3A0';
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.2;
const o=document.createElement('canvas');o.width=W;o.height=H;document.body.append(o);const x=o.getContext('2d');
// 字幕（声の長さで割る）
const SUB=[['みかんが','遠い'],['足が出て','千円とられた'],['だから','ぼくはもう','出ない'],['そこで','孫の手を','のばす'],['これが','*遠隔操作'],['でも','トイレに','行きたい'],['そこで','こたつごと','歩く'],['これが','*移動要塞'],['父さんは','ビールのために','三往復'],['ついでに','ジュースをたのむ'],['これが','*他力本願'],['弟は','寝返りで','千円'],['「お茶、入れるね」'],['母さんだけ','何度も','出ていく'],['母さんの罰金は','二万円'],['ぼくは','千円だけ'],['ぼくの','*勝ちだ'],['夜','請求書がとどいた'],null,['!…ぼくだ'],['これが','*自業自得'],['次の日','ぼくは','一日じゅう','走った'],['「あ〜、あったかい」'],['母さんは','もう出てこない'],['「みかん、取って」']];
const TOT=(i,u)=>i===0?0:i===1?(u>.38?1000:0):i<8?1000:i===8?1000+1000*Math.min(3,Math.floor((u+.9)/.95)):i<11?4000:i===11?(u>1.6?5000:4000):i===12?5000:i===13?Math.min(25000,5000+1000*Math.floor(u/3.3*20)):25000;
function out(s,cx,cy,z,col,al='center',lw=.24){x.font=`900 ${z}px ${FONT}`;x.textAlign=al;x.textBaseline='middle';x.lineJoin='round';x.strokeStyle='rgba(20,12,8,.95)';x.lineWidth=z*lw;x.strokeText(s,cx,cy);x.fillStyle=col;x.fillText(s,cx,cy)}
const fit=(s,z,m)=>{x.font=`900 ${z}px ${FONT}`;return Math.min(z,z*m/x.measureText(s).width)};
function pill(a,b,col,k=1){x.save();x.translate(540,300);x.scale(k,k);x.fillStyle=col;x.beginPath();x.roundRect(-370,-56,740,112,56);x.fill();tx(x,a,-325,0,44,'#F4E6CC','left');tx(x,b,330,0,78,col==='#C9301E'?'#fff':Y,'right');x.restore()}
function overlay(t,i,u){
 if(i<3){const k=i===0?1:1;out('もし、こたつを出たら',540,270,82,Y);out('罰金1,000円？',540,392,124,i===1&&u>.38?R:Y)}
 else if(i===18||i===17||i===20){}
 else if(i<21){const v=TOT(i,u),pv=TOT(i,Math.max(0,u-.15));pill(i===20?'ぼくの罰金':'全員の罰金',v.toLocaleString('ja-JP')+'円',v!==pv||i===20?'#C9301E':'rgba(28,20,34,.82)',v!==pv?1.1:1)}
 else if(i===21){const v=25000-1000*Math.min(6,Math.floor(u/.63)+1);pill('はらう残り',v.toLocaleString('ja-JP')+'円','rgba(28,20,34,.82)',(u%.63)<.13?1.08:1)}
 else pill('はらう残り','19,000円','rgba(28,20,34,.82)');
 const a=SUB[i];if(a){const d=VD[i],st=i===19?.75:.06;const n=a.map(s=>s.replace(/[*!「」、〜…]/g,'').length),S=n.reduce((p,q)=>p+q,0);let k=0,ac=0;for(let j=0;j<a.length;j++){if(u>=st+d*ac/S)k=j;ac+=n[j]}if(u>=st-.06||i!==19){const s=a[k],g=s[0]==='*',m=s[0]==='「',e0=st+d*n.slice(0,k).reduce((p,q)=>p+q,0)/S,e=g?back(u,e0,.22):.9+.1*eo(u,e0,.1);const q=s.replace(/^[*!]/,'');x.save();x.translate(540,1235);x.scale(e,e);out(q,0,0,fit(q,g?142:96,960),g?Y:m?PK:w);x.restore()}}
 if(i===5&&u>.2){x.save();x.translate(250,620);x.rotate(-.14);out('ソワソワ',0,Math.sin(u*40)*5,92,'#BFE0FF');x.restore()}
 if(i===1&&u>.38){x.fillStyle=`rgba(224,40,20,${.22*(.5+.5*Math.sign(Math.sin((u-.38)*17)))*Math.exp(-(u-.38)*.8)})`;x.fillRect(0,0,W,H)}
 out('お話です・3DCG・合成音声（VOICEVOX:青山龍星、四国めたん）',540,1868,25,'rgba(255,250,236,.9)','center',.16)}
const built={};window.INFO={END,CUT};
window.renderAt=(t,q=.93)=>{let i=0;while(i<SC_.length-1&&t>=CUT[i+1])i++;const s=built[i]??=SC_[i]();for(const k in built)if(+k!==i)delete built[k];if(!s.f){s.f=new THREE.DirectionalLight('#ffe9cf',.55);s.s.add(s.f,s.f.target);s.c.setViewOffset(W,H,0,i===18?0:-40,W,H)}
 const u=t-CUT[i];s.up(u);s.f.position.copy(s.c.position);s.f.target.position.copy(s.c.position).add(s.c.getWorldDirection(new THREE.Vector3()));s.c.zoom=1+.05*Math.exp(-u*9);s.c.updateProjectionMatrix();r.render(s.s,s.c);x.drawImage(r.domElement,0,0,W,H);const v=x.createRadialGradient(540,900,560,540,900,1250);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.3)');x.fillStyle=v;x.fillRect(0,0,W,H);overlay(t,i,u);return o.toDataURL('image/jpeg',q)};
document.fonts.ready.then(()=>window.READY=1);
