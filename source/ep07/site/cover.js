import * as THREE from 'three';
import {SHOTS} from './shots.js';import {COL,G,at,box,label,person,flat,glow,rnd} from './kit.js';import {beats,marks,pt,key,bg} from './fx.js';
const {R,W,N,C}=COL;
SHOTS.push({d:2,make(s){bg(s,'#0C2A22',12,34);key(s,'#FFEBCB',2.1,[-3,7,9],'#8FD0B0',.75);
 const wall=box(30,30,.2,'#0F3A2C',.01);s.add(at(wall,0,3,-3));
 pt(s,'#48F090',42,0,2.6,-1.6,9);pt(s,'#FFE2BE',16,0,3.2,4.2,8);
 const col=(t,c,x,n,ry)=>{const g=G(at(box(1.12,1.12,.34,c,.1),0,0,0),at(label(t,1.05,.9,{bg:'rgba(0,0,0,0)',r:.001,fg:N,size:.74}),0,-.02,.18));n.forEach((v,i)=>g.add(at(box(1.12,1.12,.3,'#FFFaf0',.08),0,-1.2*(i+1),0),at(label(v,1,.85,{bg:'rgba(0,0,0,0)',r:.001,fg:N,size:.66}),0,-1.2*(i+1),.16)));s.add(at(g,x,2.95,0,0,ry,0))};
 col('อ','#F08FB0',-1.55,['1','8','15','22'],.16);col('พฤ','#F28A2E',1.55,['3','10','17','24'],-.16);
 col('จ','#F2C230',-2.95,['30','7','14','21'],.2);col('ศ','#3E8FD8',2.95,['4','11','18','25'],-.2);
 // torn green scraps where the missing column was
 const sc=(x,y,z,k,r)=>s.add(at(box(k,k*.7,.05,'#35B56A',.02),x,y,z,r,r*.7,r*1.3));[[-.95,3.75,.3,.3,.5],[.95,3.95,.25,.24,-.6],[1.0,.6,.9,.26,.9],[-1.02,.35,.9,.3,-.4],[.1,4.05,-.2,.22,.3],[-.5,3.95,.1,.16,1.2]].forEach(a=>sc(...a));
 const n=put(s);const f=beats(n,[[0,{z:1.35,y:0,hL:[-.9,1.75,.3],hR:[.9,1.75,.3],lean:.06,tilt:.06,e:'shock'}]]);
 const k=marks(s,n,[]);
 return{env:.5,lens:.05,cam:[[0,[0,2.3,8.4],[0,2.5,0],50,-.012],[1,[0,2.3,8.4],[0,2.5,0],50,-.012]],step(t){f(t);k(t)}}}});
function put(s){const p=person('ning');s.add(p);return p}
