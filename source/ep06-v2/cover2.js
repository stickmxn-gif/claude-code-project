import * as THREE from 'three';
import {SHOTS} from './shots.js';import {G,at,person,ball,cyl,cap,glow} from './kit.js';import {beats,pt,bg} from './fx.js';
const txt=(t,w,h,fs,col,gl)=>{const c=document.createElement('canvas');c.width=1400;c.height=1400*h/w;const x=c.getContext('2d');x.font=`600 ${fs}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.save();x.globalAlpha=.55;x.shadowColor=gl;x.shadowBlur=90;x.fillStyle=gl;x.fillText(t,700,c.height/2);x.restore();x.fillStyle=col;x.fillText(t,700,c.height/2);const m=new THREE.CanvasTexture(c);m.colorSpace=THREE.SRGBColorSpace;return new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:m,transparent:true,depthWrite:false,toneMapped:false,fog:false}))};
SHOTS.push({d:2,make(s){bg(s,'#07060D',9,20);
 s.add(new THREE.HemisphereLight('#39407A','#2A0508',.35));
 const sp=(c,i,p,t,a)=>{const l=new THREE.SpotLight(c,i,30,a,.6,1.4);l.position.set(...p);l.target.position.set(...t);s.add(l,l.target);return l};
 sp('#E8F0DC',24,[-1.6,.2,6.2],[0,2.5,1.6],.5);                     // torch from below
 sp('#FF2A22',120,[3.2,4.6,-.6],[0,2.4,1.6],.6);sp('#3E6BFF',90,[-3.4,4.2,-.6],[0,2.4,1.6],.6);
 const k=txt('13',5.1,3.67,800,'#E5160F','#8A0A08');s.add(at(k,0,4.13,-1.7));
 const F=[],dark=new THREE.MeshStandardMaterial({color:'#0B0C16',roughness:.9});
 for(const d of[-1,1])[3.02,2.52,2.05,1.55,1.05,.55].forEach((y,i)=>{const x=d*(1.6+(i%2?.05:-.03)),z=-1.5,k=[1,.8,.95,.75,.9,.7][i];for(const e of[-1,1]){const q=ball(.06,glow('#FFF2D8'),{cast:false});q.scale.set(1.25*k,.62*k,.4);s.add(at(q,x+e*.15*k,y+(d>0?.12:0),z,0,0,e*.28))}});
 const n=person('ning');s.add(n);const f=beats(n,[[0,{z:1.9,hL:[-.5,1.0,.1],hR:[.5,1.0,.1],nod:.05,tilt:.05,e:'stare'}]]);
 // a hand from nowhere on her shoulder
 const H=G(),sk='#9DB0B4',pm=ball(.17,sk);pm.scale.set(1.15,.62,1);H.add(pm);for(let i=0;i<4;i++){const x=-.165+i*.11,L=[.2,.27,.25,.17][i];H.add(at(cap(.052,.14,sk),x,.0,.16,1.25,0,0),at(cap(.05,L,sk),x+(i-1.5)*.012,-.05-L/2,.26,-.12,0,(i-1.5)*.07))}s.add(H);
 return{env:.06,lens:.06,focus:4.3,cam:[[0,[0,2.45,6.1],[0,3.12,0],50,-.02],[1,[0,2.45,6.1],[0,3.12,0],50,-.02]],step(t){F.forEach(g=>g(t));f(t);at(H,.5,1.77,1.98,.1,-.05,-.22)}}}});
