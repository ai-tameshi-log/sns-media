import {THREE,C,cl,ez,eo,back,lerp,FONT,tx} from './lib.js';
import {CUT,END,L} from './tm.js';
import {SC_} from './scenes.js';
import VD from './vd.json';
const W=1080,H=1920,Y='#FFD23A',w='#FFFDF5',R='#FF6A4A',PK='#FFB3A0';
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.2;
const o=document.createElement('canvas');o.width=W;o.height=H;document.body.append(o);const x=o.getContext('2d');
// 字幕（声の長さで割る）
const SUB=[['あと一問で','冬休みが','終わる'],['宿題が','終わるまで','休みは続く'],['だから','最後の一問だけ','残す'],['これが','*牛歩戦術'],['「宿題、終わった？」'],['あと、一問'],['父さんが','教えに来た'],['三時間','なやんでいる'],['時間が進むのも','こまる','時計を','凍らせる'],['これが','*冷凍保存'],['友だちは','みんな','学校へ行った'],['ぼくだけ','ずっと','冬休み'],['春','遠足に','行けない'],['夏','プールにも','入れない'],['秋','運動会にも','出られない'],['でも、もうすぐ','お正月'],['一月一日が','!ない'],['冬休みが','終わらないと','次のお正月は','!来ない'],['お年玉も','!ない'],['あわてて','最後の一問を','開いた'],null,['!…ない'],['ぼくは','「宿題をした」','と書いた'],['「にいちゃん','同じクラスだね」'],['これが','*同級生'],['「はい。','三学期の','宿題です」']];
function out(s,cx,cy,z,col,al='center',lw=.24){x.font=`900 ${z}px ${FONT}`;x.textAlign=al;x.textBaseline='middle';x.lineJoin='round';x.strokeStyle='rgba(20,12,8,.95)';x.lineWidth=z*lw;x.strokeText(s,cx,cy);x.fillStyle=col;x.fillText(s,cx,cy)}
const fit=(s,z,m)=>{x.font=`900 ${z}px ${FONT}`;return Math.min(z,z*m/x.measureText(s).width)};
function pill(a,b,col,k=1){x.save();x.translate(540,300);x.scale(k,k);x.fillStyle=col;x.beginPath();x.roundRect(-370,-56,740,112,56);x.fill();tx(x,a,-325,0,44,'#F4E6CC','left');tx(x,b,330,0,78,col==='#C9301E'?'#fff':Y,'right');x.restore()}
const DAY=(i,u)=>i<10?13:i<12?14:i===12?105:i===13?196:i===14?295:i===15?371:i===16?372:i===17?372+Math.floor(Math.max(0,u-.25)/.33)*3:400;
function overlay(t,i,u){
 if(i<2){out('もし、宿題が終わるまで',540,270,82,Y);out('冬休みが続いたら？',540,392,112,Y)}
 else if(i===20||i===21||i===22){}
 else if(i<20){const pd=i>2?DAY(i-1,9):13,v=DAY(i,u),n=i>=12&&i<16?Math.round(lerp(pd,v,eo(u,0,.5))):v;const ch=i>=10&&u<.5&&pd!==v;pill('冬休み',n+'日目',ch||i===17?'#C9301E':'rgba(28,20,34,.82)',ch?1.1-.1*ez(u,.2,.3):1)}
 else pill('三学期','1日目','#1F4A43',i===23?.8+.2*back(u,0,.3):1);
 const a=SUB[i];if(a){const d=VD[i],st=i===21?.55:.06;const n=a.map(s=>s.replace(/[*!「」、〜…]/g,'').length),S=n.reduce((p,q)=>p+q,0);let k=0,ac=0;for(let j=0;j<a.length;j++){if(u>=st+d*ac/S)k=j;ac+=n[j]}if(u>=st-.06||i!==21){const s=a[k],g=s[0]==='*',m=s[0]==='「',e0=st+d*n.slice(0,k).reduce((p,q)=>p+q,0)/S,e=g?back(u,e0,.22):.9+.1*eo(u,e0,.1);const q=s.replace(/^[*!]/,'');x.save();x.translate(540,[0,1,16,17,19,22].includes(i)?1545:1235);x.scale(e,e);out(q,0,0,fit(q,g?142:96,960),g?Y:m?PK:w);x.restore()}}
 out('お話です・3DCG・合成音声（VOICEVOX:青山龍星、四国めたん、ずんだもん）',540,1868,25,'rgba(255,250,236,.9)','center',.16)}
const built={};window.INFO={END,CUT};
window.renderAt=(t,q=.93)=>{let i=0;while(i<SC_.length-1&&t>=CUT[i+1])i++;const s=built[i]??=SC_[i]();for(const k in built)if(+k!==i)delete built[k];if(!s.f){s.f=new THREE.DirectionalLight('#ffe9cf',.55);s.s.add(s.f,s.f.target);s.c.setViewOffset(W,H,0,(i===20||i===22)?0:-40,W,H)}
 const u=t-CUT[i];s.up(u);s.f.position.copy(s.c.position);s.f.target.position.copy(s.c.position).add(s.c.getWorldDirection(new THREE.Vector3()));s.c.zoom=1+.05*Math.exp(-u*9);s.c.updateProjectionMatrix();r.render(s.s,s.c);x.drawImage(r.domElement,0,0,W,H);const v=x.createRadialGradient(540,900,560,540,900,1250);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.3)');x.fillStyle=v;x.fillRect(0,0,W,H);overlay(t,i,u);return o.toDataURL('image/jpeg',q)};
document.fonts.ready.then(()=>window.READY=1);
