// Toon kit: materials with ink outline, props, and jointed characters (two-bone IK arms and legs)
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import FACES0 from './faces.js';
export const COL={N:'#25304A',Y:'#F2B632',YD:'#D9971F',MT:'#A9CDBF',MD:'#8DB8A8',R:'#EF5B3F',C:'#FFF6E3',SK:'#F8CFA8',HL:'#3A4869',W:'#ffffff',TEA:'#C98F5E'};
const {N,Y,R,C,HL,W}=COL;
const ramp=new THREE.DataTexture(new Uint8Array([120,185,255]),3,1,THREE.RedFormat);ramp.minFilter=ramp.magFilter=THREE.NearestFilter;ramp.needsUpdate=true;
const ink={};
const inkMat=w=>ink[w]??=(()=>{const m=new THREE.MeshBasicMaterial({color:N,side:THREE.BackSide});m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <begin_vertex>',`vec3 transformed=position+normalize(normal)*${w.toFixed(4)};`)};m.customProgramCacheKey=()=>'ink'+w;return m})();
// smooth CG surfaces instead of flat toon bands
const INK=0;
export const toon=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.62,metalness:0,...o});
// mesh with outline; line=0 for none
export function M(geo,c,{line=.022,cast=true,...o}={}){const m=new THREE.Mesh(geo,c.isMaterial?c:toon(c,o));m.castShadow=cast;m.receiveShadow=true;if(line&&INK){const k=new THREE.Mesh(geo,inkMat(line));k.userData.ink=1;m.add(k)}return m}
export const at=(m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{m.position.set(x,y,z);m.rotation.set(rx,ry,rz);return m};
export const G=(...k)=>{const g=new THREE.Group();k.forEach(x=>x&&g.add(x));return g};
export const box=(w,h,d,c,r=.05,o)=>M(new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.01,h/2.01,d/2.01)),c,o);
export const ball=(r,c,o)=>M(new THREE.SphereGeometry(r,28,20),c,o);
export const cyl=(a,b,h,c,o)=>M(new THREE.CylinderGeometry(a,b,h,28),c,o);
export const cap=(r,h,c,o)=>M(new THREE.CapsuleGeometry(r,h,6,18),c,o);
export const glow=c=>new THREE.MeshBasicMaterial({color:c});
export const phone=(t,s=1,{bg='#DDEBFF',b='#fff',fg=N,from='หัวหน้า'}={})=>{const g=G(box(1.3,2.3,.12,'#1b2238',.1),at(flat(1.18,2.12,glow(bg)),0,0,.068),at(label(t,1.06,t.includes('\n')?.62:.42,{bg:b,fg,size:.62,r:.06}),0,.35,.075),at(label(from,.55,.18,{bg,fg:'#46557F',size:.85}),-.24,.78,.074));g.scale.setScalar(s);return g};
// little clouds of a sigh
export function puff(s=1){const g=G();for(let i=0;i<5;i++)g.add(at(ball(.09+i*.035,'#fff',{line:.014,cast:false}),i*.17,Math.sin(i*2)*.06+i*.02,0));g.scale.setScalar(s);return g}
export const flat=(w,h,c)=>new THREE.Mesh(new THREE.PlaneGeometry(w,h),c.isMaterial?c:glow(c));
export const V=(...a)=>new THREE.Vector3(...a);
let rs=77;export const seed=x=>{rs=x};export const rnd=()=>(rs=(rs*16807)%2147483647)/2147483647;
// text panel
export function label(t,w,h,{bg='#fff',fg=N,size=.6,px=512,r=0,edge=0}={}){const c=document.createElement('canvas');c.width=px;c.height=Math.round(px*h/w);const x=c.getContext('2d');x.fillStyle=bg;x.beginPath();x.roundRect(0,0,c.width,c.height,r*px);x.fill();if(edge){x.lineWidth=edge*px;x.strokeStyle=N;x.stroke()}
 const L=t.split('\n');let f=c.height/L.length*size;x.font=`600 ${f}px Mitr`;const mw=Math.max(...L.map(l=>x.measureText(l).width));if(mw>c.width*.88)f*=c.width*.88/mw;x.font=`600 ${f}px Mitr`;x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';L.forEach((l,i)=>x.fillText(l,c.width/2,c.height*(i+.5)/L.length+f*.06));
 const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;return new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:tx,transparent:!!r,side:THREE.DoubleSide}))}
// live state shared by every character: clock for breathing, mouth level for lip sync
export const live={t:0,mo:0,mw:1,talk:false,blink:false};
const tex={};
export const loadFaces=(ks,FACES=FACES0)=>Promise.all(ks.filter(k=>!tex[k]).map(k=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>{const c=document.createElement('canvas');c.width=c.height=1024;c.getContext('2d').drawImage(i,0,0,1024,1024);const t=tex[k]=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;ok()};i.onerror=no;i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(FACES[k])})));
// ---- props
const SK0=COL.SK;export function cup({empty,label:l,s=1}={}){const pr=[[0,-.36],[.2,-.36],[.27,.3],[.29,.32]].map(p=>new THREE.Vector2(...p));
 const g=G(M(new THREE.LatheGeometry(pr,32),empty?'#EFE9DC':COL.TEA),at(cyl(.3,.3,.05,W),0,.34),at(M(new THREE.SphereGeometry(.27,28,12,0,7,0,Math.PI/2),empty?'#fff':'#F6E4CC'),0,.36));
 g.add(at(cyl(.035,.035,1.0,R,{line:.016}),.06,.5,0,0,0,-.16));
 const n=empty?1:16;for(let i=0;i<n;i++){const a=empty?0:i/n*6.283*2.0,y=-.28+(i%3)*.075,rr=.176+(y+.36)*.106;g.add(at(ball(.045,'#3A2420',{line:0}),Math.sin(a)*rr,y,Math.cos(a)*rr))}
 if(l){const t=label(l,.42,.26,{size:.62,edge:.03,fg:R});g.add(at(t,0,.06,.285))}g.scale.setScalar(s);return g}
export function fridge(open=1.9){const w=2.2,h=3.7,d=1.6,t=.12,c='#BFE0DA',i='#EAF7F5';const g=G(at(box(w,h,t,c),0,h/2,-d/2),at(box(t,h,d,c),-w/2,h/2,0),at(box(t,h,d,c),w/2,h/2,0),at(box(w+t,t,d,c),0,h,0),at(box(w+t,t*1.6,d,c),0,t/2,0),at(flat(w-t,h-t,i),0,h/2,-d/2+t/2+.012));
 const door=G(at(box(w,h,.16,c),w/2,h/2,0),at(box(.09,.9,.1,'#fff'),w-.22,h*.55,.14),at(box(w-.3,.1,.26,'#fff'),w/2,h*.35,-.16),at(box(w-.3,.1,.26,'#fff'),w/2,h*.68,-.16),at(label('ห้ามแดกของคนอื่น',.95,.5,{bg:Y,size:.4}),w*.42,h*.78,.09));at(door,-w/2,0,d/2+.08,0,-open);g.add(door);g.door=door;
 const lp=new THREE.PointLight('#E6FBFF',7,5,1.6);lp.position.set(0,h-.45,.25);g.add(lp,at(box(.7,.06,.3,glow('#fff'),.02,{line:.012,cast:false}),0,h-.12,.1));g.lamp=lp;return g}
export const table=(w,d,h,c='#C98B5B')=>G(at(box(w,.14,d,c),0,h,0),...[[-1,-1],[1,-1],[-1,1],[1,1]].map(([a,b])=>at(cyl(.07,.06,h,c),a*(w/2-.15),h/2,b*(d/2-.15))));
export const plant=(s=1)=>{const g=G(at(cyl(.28,.2,.5,R),0,.25));for(let i=0;i<9;i++){const l=ball(.2,'#4E9A78');l.scale.set(.5,2.4,.25);const a=i/9*6.28,k=.25+(i%2)*.3;l.position.set(Math.sin(a)*k*.7,.95-(i%2)*.1,Math.cos(a)*k*.7);l.rotation.set(Math.cos(a)*k*1.6,0,-Math.sin(a)*k*1.6);g.add(l)}g.scale.setScalar(s);return g};
export const heart=(s,c=R)=>{const h=new THREE.Shape();h.moveTo(0,-.5);h.bezierCurveTo(-.9,.1,-.5,.75,0,.3);h.bezierCurveTo(.5,.75,.9,.1,0,-.5);const m=M(new THREE.ExtrudeGeometry(h,{depth:.16,bevelSize:.05,bevelThickness:.05,bevelSegments:3}),c,{line:.03});m.scale.setScalar(s);return m};
// ---- character
const UP=V(0,1,0),lerp=(a,b,u)=>a+(b-a)*u;
export function mix(a,b,u){const o={...a};for(const k in b){const x=a[k],y=b[k];o[k]=typeof y=='number'?lp0(x,y,u):Array.isArray(y)?y.map((v,i)=>lerp(x?x[i]:v,v,u)):u>=.45?y:x??y}return o}
const lp0=(x,y,u)=>lerp(x??0,y,u);
function ik(a,b,l1,l2,pole){const d=b.clone().sub(a);const L=Math.min(Math.max(d.length(),.18),(l1+l2)*.995);d.normalize();const w=a.clone().addScaledVector(d,L),k=(l1*l1+L*L-l2*l2)/(2*l1*L),B=Math.acos(Math.min(1,Math.max(-1,k)));const p=pole.clone().addScaledVector(d,-pole.dot(d)).normalize();return[a.clone().addScaledVector(d,l1*Math.cos(B)).addScaledVector(p,l1*Math.sin(B)),w]}
const span=(m,a,b)=>{m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(UP,b.clone().sub(a).normalize())};
export const LOOK={cl:{like:'mom',top:'#6A7EA6',cuff:'#4F618A',leg:'#33406A',shoe:N,hair:'#20242F',face:'nong',plain:1},w1:{like:'aunt',top:'#E0A52E',cuff:'#B98217',leg:'#4B5C6C',shoe:N,hair:'#3A2B26',face:'nong',skin:'#D99F74'},a5:{like:'pal',top:'#8C7BC4',cuff:'#6B5CA0',leg:'#33406A',shoe:W,hair:'#1f2230',face:'nong',skin:'#E0A97E'},a6:{like:'mom',top:'#F0D9A8',cuff:'#CDB27B',leg:'#5E6B8C',shoe:N,hair:'#8A4B2C',face:'nong',plain:1},a7:{like:'groom2',top:'#DDE6F2',cuff:'#B9C7DB',leg:'#33406A',shoe:N,hair:'#3A2B26',face:'nong',skin:'#D99F74'},a8:{like:'pal',top:'#4F8F9E',cuff:'#39707D',leg:'#46557F',shoe:W,hair:'#B98A4E',face:'nong'},a9:{like:'mom',top:'#C9665A',cuff:'#A24C42',leg:'#33406A',shoe:N,hair:'#20242F',face:'nong',plain:1,skin:'#E8B48A'},boss:{top:'#46557F',cuff:'#fff',in:'#fff',leg:'#33406A',shoe:'#1b2238',hair:'#7B7F8D',face:'boss',skin:'#EDB98C'},a1:{like:'mom',top:'#7FA8D6',cuff:'#5F86B2',leg:'#46557F',shoe:N,hair:'#5B3A2E',face:'nong',plain:1},a2:{like:'pal',top:'#6FB59B',cuff:'#549A80',leg:'#5E6B8C',shoe:W,hair:'#2B2B35',face:'nong'},a3:{like:'pal',top:'#E9A15F',cuff:'#C98443',leg:'#46557F',shoe:W,hair:'#A5673F',face:'nong'},a4:{like:'mom',top:'#E58FA5',cuff:'#C56F86',leg:'#6B4E7D',shoe:W,hair:'#33262B',face:'nong',plain:1},ning:{top:Y,cuff:COL.YD,in:C,leg:HL,shoe:R,hair:'#2B3757',face:'ning'},pal:{top:'#E4573D',cuff:'#BF4430',leg:'#5E6B8C',shoe:W,hair:'#7A4A30',face:'nong'},mom:{top:'#B07CC6',cuff:'#8F5EA6',leg:'#6B4E7D',shoe:'#8F5EA6',hair:'#A9ACB8',face:'nong'},aunt:{top:'#3E7FB5',cuff:'#2F628D',leg:'#2F4E70',shoe:N,hair:'#4A3B3B',face:'nong'},groom:{top:'#2C3860',cuff:'#fff',in:W,leg:'#2C3860',shoe:N,hair:'#7A4A30',face:'nong'}};
export function person(kind,{blanket,veil,noLegs}={}){const c=LOOK[kind],K=c.like||kind,SK=c.skin||COL.SK,g=new THREE.Group(),A1=.46,A2=.42,L1=.52,L2=.5;
 const vv=a=>a.map(p=>new THREE.Vector2(...p));
 const body=new THREE.Group();g.add(body);
 const prof=vv([[.0,-.12],[.36,-.12],[.4,-.02],[.385,.25],[.35,.55],[.29,.74],[.15,.84],[0,.86]]);const gap=c.in?.42:0;
 const coat=M(new THREE.LatheGeometry(prof,40,gap,6.2832-gap*2),c.top,{side:THREE.DoubleSide});coat.scale.z=.74;body.add(coat);
 if(c.in){const s=M(new THREE.LatheGeometry(prof.map(p=>new THREE.Vector2(p.x*.955,p.y)),40),c.in,{line:0});s.scale.z=.74;body.add(s)}
 if(K=='ning'){for(const s of[-1,1]){body.add(at(box(.19,.1,.05,W,.02,{line:.014}),s*.1,.74,.2,-.7,0,s*-.65));const t=cap(.013,.5,R,{line:0});span(t,V(s*.1,.7,.235),V(.0,.2,.315));body.add(t)}
  const bd=G(box(.2,.26,.03,W,.02,{line:.014}),at(ball(.045,N,{line:0}),0,.04,.02),at(flat(.18,.075,toon(R)),0,.085,.017),at(box(.12,.02,.01,R,.005,{line:0}),0,-.07,.02));at(bd,0,.08,.33);body.add(bd);g.badge=bd}
 if(K=='pal'){const h=M(new THREE.TorusGeometry(.2,.085,12,28),c.cuff);at(h,0,.8,-.02,1.35);body.add(h);for(const s of[-1,1])body.add(at(cap(.014,.2,W,{line:0}),s*.07,.55,.25,-.15));body.add(at(box(.42,.2,.06,c.cuff,.05),0,.12,.28))}
 if(K=='boss'){for(const s of[-1,1])body.add(at(box(.2,.11,.05,W,.02,{line:.014}),s*.1,.74,.2,-.7,0,s*-.65));body.add(at(box(.09,.5,.03,R,.02,{line:.012}),0,.4,.31,-.12),at(box(.11,.09,.05,R,.02,{line:.012}),0,.69,.25))}
 if(K=='groom'){for(const s of[-1,1])body.add(at(M(new THREE.ConeGeometry(.08,.14,16),R),s*.075,.7,.25,0,0,s*Math.PI/2));body.add(at(ball(.035,R),0,.7,.27))}
 if(K=='mom'&&!c.plain)body.add(at(box(.5,.62,.05,'#FFF1D6',.04),0,.18,.285,-.03),at(heart(.13),0,.25,.32));
 if(K=='aunt')body.add(at(box(.26,.12,.03,W,.02,{line:.012}),.13,.5,.25,-.2),at(box(.5,.05,.05,c.cuff,.02),0,.06,.29));
 // staff pass: blue for staff. ning wears a red one
 if(K!='ning')body.add(at(G(box(.15,.2,.025,W,.02),at(flat(.14,.07,toon('#2F6FD0')),0,.055,.014),at(ball(.028,N),0,-.02,.008)),-.19,.42,.285,-.1));
 // head
 const head=new THREE.Group(),R0=.6;head.position.y=.86;body.add(at(cyl(.11,.12,.2,SK),0,.88));const hd=G();hd.position.y=.62;head.add(hd);body.add(head);
 const sk=M(new THREE.SphereGeometry(R0,40,30),SK);sk.receiveShadow=false;sk.scale.set(1,1.06,.92);hd.add(sk);
 const pg=new THREE.PlaneGeometry(1.16,1.16,48,48),P=pg.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),q=1-(x/.612)**2-(y/.648)**2;P.setZ(i,q>0?.92*.612*Math.sqrt(q):-.05)}pg.computeVertexNormals();
 const fm=new THREE.MeshStandardMaterial({roughness:.5,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2});const fc=new THREE.Mesh(pg,fm);fc.renderOrder=2;fc.position.y=.0;hd.add(fc);
 hd.add(at(ball(.055,SK,{line:0}),0,-.13,.565));
 const h=c.hair,sh=(pts,a,l)=>{const m=M(new THREE.LatheGeometry(vv(pts),44,a,l),h,{side:THREE.DoubleSide});m.scale.z=.98;hd.add(m);return m};
 const top=[];for(let i=0;i<9;i++){const a=i/9*1.12;top.push([Math.sin(a)*.665,.02+Math.cos(a)*.72])}
 if(K=='ning'){sh([...top,[.665,.1],[.68,-.25],[.7,-.62],[.64,-.68],[.56,-.6],[.58,0]],1.02,4.243);sh([...top,[.645,.24],[.6,.2]],-1.06,2.12);
  for(const s of[-1,1]){const r=M(new THREE.TorusGeometry(.2,.026,10,36),N,{line:0});at(r,s*.262,.0,.56,0,s*.3);hd.add(r);const gl=new THREE.Mesh(new THREE.CircleGeometry(.2,30),new THREE.MeshBasicMaterial({color:'#fff',transparent:true,opacity:.05,depthWrite:false}));gl.renderOrder=3;at(gl,s*.262,0,.565,0,s*.3);hd.add(gl)}hd.add(at(cap(.02,.07,N,{line:0}),0,.02,.62,0,0,Math.PI/2))}
 else if(K=='boss'){sh([[.6,.3],[.67,.22],[.68,-.05],[.6,-.18],[.56,0]],1.15,3.98);for(const s of[-1,1]){hd.add(at(ball(.1,SK),s*.6,-.1,0));const t=M(new THREE.TorusGeometry(.13,.014,6,16,2.4),h,{line:.008});hd.add(at(t,s*.09,.62,.05,0,0,.3))}}
 else{sh([...top,[.655,.1],[.64,-.12],[.56,-.2]],.95,4.383);sh([...top,[.63,.3],[.59,.27]],-1,2);for(const s of[-1,1])hd.add(at(ball(.1,SK),s*.6,-.08,.0))}
 if(K=='pal'||K=='groom')for(const[x,y,z,a,b]of[[0,.72,.12,.5,.1],[.24,.66,.12,.5,-.6],[-.24,.66,.14,.5,.6],[.05,.72,-.2,-.5,-.2],[-.3,.45,.42,1.3,.5],[.02,.5,.52,1.5,-.2],[.32,.42,.4,1.3,-.5]])hd.add(at(M(new THREE.ConeGeometry(.15,.34,14),h),x,y,z,a,0,b));
 if(K=='mom')hd.add(at(ball(.27,h),0,.82,-.12),at(M(new THREE.TorusGeometry(.17,.05,10,24),R),0,.68,-.1,1.4));
 if(K=='aunt'){const s=M(new THREE.SphereGeometry(.7,36,16,0,6.2832,0,1.25),'#F2F2EC');s.scale.set(1,1.06,.98);s.scale.multiplyScalar(1.1);hd.add(at(s,0,.04,-.03,-.24));hd.add(at(ball(.13,'#F2F2EC'),0,.0,-.7),at(ball(.16,R),0,.28,-.0));hd.children.at(-1).visible=false}
 if(veil){const v=M(new THREE.LatheGeometry(vv([[.1,.8],[.5,.66],[.72,.3],[.8,-.4],[.98,-1.4]]),40,1.5,3.283),'#fff',{line:0,transparent:true,opacity:.62,side:THREE.DoubleSide,cast:false});hd.add(v);for(let i=0;i<7;i++){const a=(i-3)*.36;hd.add(at(ball(.1,i%2?R:'#fff'),Math.sin(a)*.62,.52+Math.cos(a)*.12,Math.cos(a)*.42))}}
 if(blanket){const b=M(new THREE.LatheGeometry(vv([[.2,.92],[.44,.74],[.58,.4],[.68,-.1],[.8,-.62],[.74,-.66],[.5,.3]]),40,.62,5.04),blanket,{side:THREE.DoubleSide});b.scale.z=.86;body.add(b)}
 // limbs
 const limb=(r1,r2,l1,l2,col)=>{const a=cap(r1,l1,col),b=cap(r2,l2,col);g.add(a,b);return[a,b]};
 const aL=limb(.115,.1,A1,A2-.06,c.top),aR=limb(.115,.1,A1,A2-.06,c.top),lL=limb(.15,.13,L1,L2,c.leg),lR=limb(.15,.13,L1,L2,c.leg);
 const hand=s=>{const m=G(at(ball(.125,SK),0,.06,0),at(cap(.045,.09,SK),-s*.12,.07,.04,0,0,s*.7));m.fing=[-.07,0,.07].map(x=>at(cap(.04,.1,SK),x,.19,0));m.add(...m.fing);const cf=cyl(.115,.115,.07,c.cuff);cf.position.y=-.05;m.add(cf);g.add(m);return m};
 const hL=hand(-1),hR=hand(1);const shoe=()=>{const m=ball(.17,c.shoe);m.scale.set(.85,.62,1.35);g.add(m);return m},sL=shoe(),sR=shoe();
 if(noLegs)[...lL,...lR,sL,sR].forEach(m=>m.visible=false);
 g.face=k=>{let n=c.face+'_'+k,v='';if(kind=='ning'&&live.talk&&live.mo>.07)v='@'+(live.mo<.38?.25:live.mo<.7?.55:.95)+'_'+(live.mw<.82?.65:live.mw>1.1?1.2:1);else if(live.blink&&k!='stare'&&k!='shock')v='@blink';const was=fm.map;fm.map=tex[n+v]||tex[n]||tex[n.replace('neutral','annoyed')];if(!fm.map)console.error('missing face '+n);if(!was)fm.needsUpdate=true};
 const D={hip:1.03,x:0,y:0,z:0,ry:0,lean:0,side:0,twist:0,tilt:0,turn:0,nod:0,hL:[-.52,.98,.12],hR:[.52,.98,.12],fL:[-.2,.1,0],fR:[.2,.1,0],pL:[-.5,-.6,-.6],pR:[.5,-.6,-.6],kL:[-.15,0,1],kR:[.15,0,1],e:'neutral',grip:0};
 const ph=rnd()*6;g.base=D;g.pose=p=>{p={...D,...p};const w=live.t,q0=kind=='ning'&&live.talk?live.mo:0;p.side+=Math.sin(w*1.6+ph)*.014;p.tilt+=Math.sin(w*2.1+ph)*.022;p.turn+=Math.sin(w*1.1+ph)*.03;p.nod+=q0*.09;p.hip+=Math.sin(w*2.6+ph)*.006;g.position.set(p.x,p.y,p.z);g.rotation.y=p.ry;body.position.y=p.hip;body.rotation.set(p.lean,p.twist,p.side);head.rotation.set(p.nod,p.turn,p.tilt,'YXZ');body.updateMatrix();
  const q=(x,y,z)=>V(x,y,z).applyMatrix4(body.matrix);
  for(const[s,T,pole,L,H]of[[-1,p.hL,p.pL,aL,hL],[1,p.hR,p.pR,aR,hR]]){const a=q(s*.33,.66,0),[e,w]=ik(a,V(...T),A1,A2,V(...pole));span(L[0],a,e);span(L[1],e,w);const d=w.clone().sub(e).normalize();H.position.copy(w);H.quaternion.setFromUnitVectors(UP,d);H.fing.forEach(f=>f.visible=!p.grip)}
  for(const[s,T,pole,L,F]of[[-1,p.fL,p.kL,lL,sL],[1,p.fR,p.kR,lR,sR]]){const a=q(s*.17,-.04,0),[e,w]=ik(a,V(...T),L1,L2,V(...pole));span(L[0],a,e);span(L[1],e,w);F.position.copy(w).add(V(0,-.03,.09))}
  g.face(p.e);return g};
 g.head=hd;return g}
