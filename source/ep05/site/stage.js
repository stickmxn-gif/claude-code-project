// One renderer that shows any shot, with depth-of-field blur
import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {SHOTS,E} from './shots.js';import {loadFaces,live} from './kit.js';
export async function stage(canvas,samples=4){await loadFaces(E);const r=new THREE.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;
 const cam=new THREE.PerspectiveCamera(42,9/16,.1,80),rt=new THREE.WebGLRenderTarget(4,4,{samples,type:THREE.HalfFloatType}),co=new EffectComposer(r,rt),rp=new RenderPass(new THREE.Scene(),cam),bk=new BokehPass(new THREE.Scene(),cam,{focus:5,aperture:.004,maxblur:.011});co.addPass(rp);co.addPass(bk);co.addPass(new OutputPass());
 const built={};let cur=null;const v=(a,b,u)=>a.map((x,i)=>x+(b[i]-x)*u),ez=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
 const S={cam,blur:true,target:new THREE.Vector3(),size(w,h,d){r.setPixelRatio(d);r.setSize(w,h,false);co.setPixelRatio(d);co.setSize(w,h);cam.aspect=w/h;cam.updateProjectionMatrix()},
  show(i){if(!built[i]){const s=new THREE.Scene();built[i]={s,...SHOTS[i].make(s)}}cur=built[i];rp.scene=bk.scene=cur.s;cam.fov=cur.fov;cam.updateProjectionMatrix()},
  // u: action progress 0..1, t: seconds, free: leave camera where the viewer put it
  draw(u,t,free,act=(u-.18)/.45){if(!cur)return;live.t=t;cur.step(back(act),t,S.k??9);if(!free){const k=ez(u);cam.position.set(...v(...cur.cam,k));S.target.set(...v(...cur.look,k));cam.lookAt(S.target)}bk.enabled=S.blur&&!free;bk.uniforms.focus.value=cur.focus;co.render()}};
 const back=x=>{x=Math.min(1,Math.max(0,x));if(!x)return 0;x-=1;return 1+2*x*x*x+x*x};return S}
