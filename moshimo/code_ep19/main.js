import {THREE,C,cl,ez,eo,back,FONT,tx} from './lib.js';
import {S,D,CUT,END,Z0} from './tm.js';
import {SC_} from './scenes.js';
const W=1080,H=1920,Q=new URLSearchParams(location.search),RS=+(Q.get('rs')||1);
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});r.setSize(W*RS,H*RS,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.18;
const o=document.createElement('canvas');o.width=W;o.height=H;document.body.append(o);const x=o.getContext('2d');x.imageSmoothingQuality='high';
const built={};
const CAP=[[1,'','8時間に足りないと、1時間ごとに罰金'],[2,'朝、|4万円|を引かれた','ゆうべ寝たのは、4時間'],[3,'夕方6時|に、消灯','会社の電気が、全部消える'],[4,'残業|が、消えた','早く帰って、寝るしかない'],[5,'枕とふとん|が値上がり','静かな部屋も、高くなった'],[6,'深夜のコンビニ|が消えた','店は、夜9時まで'],[7,'眠れない人|は、罰金','毎晩、払いつづけた'],[8,'母が、|熱を出した','ある冬の夜'],[9,'朝まで、|看病した','一睡もしないで'],[10,'罰金は、|8万円|のはず','8時間ぶん、起きていた'],[11,'引かれたのは、|0円','なぜ？'],[12,'',''],[13,'夜ふかし|は、|誰かのため|に','それから、この国では']];
const RED={2:1,3:0,4:0,5:0,6:0,7:0,8:1,9:1,10:1,11:1,13:2};
function out(s,cx,cy,z,col,al='center',lw=.2){x.font=`900 ${z}px ${FONT}`;x.textAlign=al;x.textBaseline='middle';x.lineJoin='round';x.strokeStyle='rgba(10,20,22,.92)';x.lineWidth=z*lw;x.strokeText(s,cx,cy);x.fillStyle=col;x.fillText(s,cx,cy)}
function parts(ps,cx,cy,z){x.font=`900 ${z}px ${FONT}`;const w=ps.map(p=>x.measureText(p[0]).width);let X=cx-w.reduce((a,b)=>a+b,0)/2;x.textBaseline='middle';x.lineJoin='round';ps.forEach((p,i)=>{x.textAlign='left';x.strokeStyle='rgba(10,20,22,.92)';x.lineWidth=z*.2;x.strokeText(p[0],X,cy);X+=w[i]});X=cx-w.reduce((a,b)=>a+b,0)/2;ps.forEach((p,i)=>{x.fillStyle=p[1];x.fillText(p[0],X,cy);X+=w[i]})}
function overlay(t){let g=x.createLinearGradient(0,0,0,620);g.addColorStop(0,'rgba(8,18,20,.72)');g.addColorStop(1,'rgba(8,18,20,0)');x.fillStyle=g;x.fillRect(0,0,W,620);g=x.createLinearGradient(0,1080,0,H);g.addColorStop(0,'rgba(8,18,20,0)');g.addColorStop(.45,'rgba(8,18,20,.36)');g.addColorStop(1,'rgba(8,18,20,.74)');x.fillStyle=g;x.fillRect(0,1080,W,H-1080);
 const Y='#FFC94A',w='#FFFAEC';
 const k=ez(t,Z0+.75,.35);
 if(k<1){x.globalAlpha=1-k;parts([['もし、',w],['8時間',Y],['寝ないと',w]],540,300,104);parts([['罰金',Y],['になったら？',w]],540,432,112);
  const r=Math.max(0,Z0-t),dn=t>=Z0;out(dn?'':'施行まで',540,1290,50,'#F3E6CB');if(!dn){x.save();x.translate(540,1385);out('0:0'+r.toFixed(2),0,0,132,r<1?'#FF6A43':w);x.restore()}else{const b=back(t,Z0,.3);x.save();x.translate(540,1370);x.scale(b,b);out('消灯',0,0,190,'#FF6A43');x.restore()}x.globalAlpha=1}
 const pg=(t>=CUT[1]&&t<CUT[2])||(t>=CUT[10]&&t<CUT[11]);if(k>0&&!pg){x.globalAlpha=k;parts([['もし、',w],['8時間寝ないと罰金',Y],['になったら？',w]],540,262,50);
  // 黒塗りの第2条（最初から見えている印）
  const rev=t>=S[12]+1.9;x.save();x.translate(540,345);x.fillStyle='#F6EBD0';x.beginPath();x.roundRect(-205,-32,410,64,8);x.fill();x.fillStyle=C.red;x.font=`900 36px ${FONT}`;x.textAlign='left';x.textBaseline='middle';x.fillText('第2条',-188,1);if(rev){x.fillStyle=C.green;x.font=`900 27px ${FONT}`;x.fillText('人のためなら、睡眠',-66,1)}else{x.fillStyle='#17130f';x.fillRect(-62,-18,250,36)}x.restore();x.globalAlpha=1}
 const c=[...CAP].reverse().find(q=>t>=S[q[0]]-.12);if(c&&t<S[14]-.2){if(c[1]===''){if(c[2]){x.globalAlpha=ez(t,S[c[0]]+.5,.3);out(c[2],540,1500,44,'#F3E6CB');x.globalAlpha=1}}else{const e=back(t,S[c[0]]-.12,.28),L=c[1].split('|'),hi=RED[c[0]]??1;x.save();x.translate(540,1330);x.scale(.8+.2*e,.8+.2*e);x.globalAlpha=cl(e*1.5);const n=c[1].replace(/\|/g,'').length;let z=Math.min(98,860/n);if(n>11){parts(L.slice(0,2).map((q,i)=>[q,hi===i?Y:w]),0,-52,96);parts(L.slice(2).map((q,i)=>[q,hi===i+2?Y:w]),0,52,96);if(c[2])out(c[2],0,146,44,'#F3E6CB')}else{parts(L.map((q,i)=>[q,i===hi?Y:w]),0,0,z);if(c[2])out(c[2],0,92,44,'#F3E6CB')}x.restore()}}
 if(t>=S[14]-.2){const e=back(t,S[14]-.1,.35);x.save();x.translate(540,1300);x.scale(e,e);parts([['あなたは昨日、',w]],0,-62,92);parts([['何時間',Y],['寝た？',w]],0,56,128);x.restore();const q=ez(t,S[14]+2.4,.4);x.globalAlpha=q;out('コメントで教えてください',540,1476,46,'#F3E6CB');x.globalAlpha=1}
 out('※架空の法律の物語です。3DCG・合成音声（VOICEVOX:青山龍星）',540,1880,22,'rgba(243,230,203,.8)','center',.12)}
window.INFO={END,CUT,S,D,Z0};
window.renderAt=(t,q=.93)=>{let i=0;while(i<12&&t>=CUT[i+1])i++;const s=built[i]??=SC_[i]();for(const k in built)if(+k<i-1)delete built[k];if(!s.f){s.f=new THREE.DirectionalLight('#ffe9cf',[.7,.5,.4,.55,.5,.5,.6,.75,.6,.4,0,.5,.7][i]);s.s.add(s.f,s.f.target);s.c.setViewOffset(W,H,0,[60,90,60,150,120,130,130,130,110,60,60,140,150][i],W,H)}s.up(t-CUT[i]);if(i===0&&t>=Z0)s.f.intensity=.12+.58*Math.exp(-(t-Z0)*9);s.f.position.copy(s.c.position);s.f.target.position.copy(s.c.position).add(s.c.getWorldDirection(new THREE.Vector3()));r.render(s.s,s.c);x.drawImage(r.domElement,0,0,W,H);const v=x.createRadialGradient(540,900,520,540,900,1250);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.26)');x.fillStyle=v;x.fillRect(0,0,W,H);
 const u=t-CUT[i];if(i&&u<.13){x.fillStyle=`rgba(255,240,205,${.55*(1-u/.13)})`;x.fillRect(0,0,W,H)}overlay(t);return o.toDataURL('image/jpeg',q)};
document.fonts.ready.then(()=>window.READY=1);
