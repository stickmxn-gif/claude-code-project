// Renderer with a real wide-lens pass: barrel curve, colour fringe and dark corners, plus a keyframed flying camera
import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {SHOTS,E} from './shots.js';import {loadFaces,live,seed} from './kit.js';
const LENS={uniforms:{tDiffuse:{value:null},k:{value:.3},sp:{value:0},fl:{value:0},gl:{value:0},tr:{value:0},tm:{value:0},gr:{value:0},pu:{value:0},asp:{value:.5625},vig:{value:.5}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform sampler2D tDiffuse;uniform float gr,pu,k,asp,vig,sp,fl,gl,tr,tm;float hs(float n){return fract(sin(n*91.7)*4375.5);}varying vec2 v;
 vec2 w(vec2 p,float q){vec2 a=vec2(asp,1.);float m=dot(a,a)*.25;vec2 d=(p-.5)*a;float r=dot(d,d);return .5+d*(1.+q*r/m)/(1.+q)/a;}
 void main(){vec2 d=(v-.5)*vec2(asp,1.);float r=dot(d,d)/((asp*asp+1.)*.25);float c=.004*r;
 vec3 o=vec3(texture2D(tDiffuse,w(v,k+c*2.)).r,texture2D(tDiffuse,w(v,k)).g,texture2D(tDiffuse,w(v,k-c*2.)).b);
 float g=dot(o,vec3(.3,.6,.1));o=max(vec3(0.),mix(vec3(g),o,1.32));o*=mix(1.,smoothstep(1.5,.3,r),vig);
 float gg=dot(o,vec3(.33)),sw=1.-v.y+.05*sin(v.x*9.+tm*3.);float gm=smoothstep(0.,.12,(o.g-max(o.r,o.b*.97))/(max(o.g,.02)))*smoothstep(0.,.18,gr*1.4-sw);o=mix(o,vec3(gg)*vec3(.98,1.,1.06),gm);
 float pm=smoothstep(.02,.2,(min(o.r,o.b)-o.g)/(max(o.b,.02)))*smoothstep(0.,.25,pu*1.5-sw);o=mix(o,vec3(gg)*vec3(1.,1.,1.05),pm);
 float an=(atan(d.y,d.x)+3.1416)*26.,f=floor(tm*14.),h=hs(floor(an)+f*7.);float ln=step(.45,h)*smoothstep(0.,.35,.5-abs(fract(an)-.5))*smoothstep(.55-.35*h,1.05,r);o=mix(o,vec3(1.3),ln*sp);
 float top=smoothstep(.35,1.,v.y);float vl=step(.6,hs(floor(v.x*46.)))*smoothstep(.45+.4*hs(floor(v.x*46.)+3.),1.,v.y);o=mix(o,o*vec3(.34,.38,.72),gl*.75);o=mix(o,vec3(.05,.05,.16),gl*(top*.45+vl*.4));
 o=mix(o,o*vec3(1.35,.42,.38)+vec3(.05,0.,0.),tr*smoothstep(.0,1.1,r+.25));o=mix(o,vec3(1.6),fl);gl_FragColor=vec4(o,1.);}`};
export async function stage(canvas,samples=4){await loadFaces(E);const r=new THREE.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=.74;
 const pm=new THREE.PMREMGenerator(r),env=pm.fromScene(new RoomEnvironment(),.04).texture;
 const cam=new THREE.PerspectiveCamera(42,9/16,.04,80),rt=new THREE.WebGLRenderTarget(4,4,{samples,type:THREE.HalfFloatType}),co=new EffectComposer(r,rt),rp=new RenderPass(new THREE.Scene(),cam),bk=new BokehPass(new THREE.Scene(),cam,{focus:5,aperture:.003,maxblur:.009}),ln=new ShaderPass(LENS),fxp=new RenderPass(new THREE.Scene(),cam);fxp.clear=false;{const go=fxp.render.bind(fxp);fxp.render=(...a)=>{const s=fxp.scene,b=s.background;s.background=null;r.shadowMap.autoUpdate=false;cam.layers.set(1);go(...a);cam.layers.set(0);r.shadowMap.autoUpdate=true;s.background=b};const gb=bk.render.bind(bk);bk.render=(...a)=>{const H=cur.air??=(()=>{const q=[];cur.s.traverse(o=>{if(o.userData.air)q.push(o)});return q})();H.forEach(o=>o.visible=false);gb(...a);H.forEach(o=>o.visible=true)}}[rp,bk,fxp,ln,new OutputPass()].forEach(p=>co.addPass(p));
 const built={};let cur=null,CI=0;const cl=x=>Math.min(1,Math.max(0,x)),mv=(a,b,u)=>a.map((x,i)=>x+(b[i]-x)*u);
 const back=x=>{x=cl(x);if(!x)return 0;x-=1;return 1+2*x*x*x+x*x};
 // key: [time, position, look, fov, roll, cut, ease]. cut=1 jumps to this key instead of flying to it
 const path=(K,u)=>{let i=0;while(i<K.length-2&&(u>=K[i+1][0]))i++;let a=K[i],b=K[i+1]||a;if(b[5]){b=u>=b[0]?b:a;if(b==a)return a.slice(1,5)}let x=cl((u-a[0])/((b[0]-a[0])||1));x=b[6]=='in'?x*x*x:b[6]=='out'?1-(1-x)**3:b[6]=='lin'?x:x*x*(3-2*x);return[mv(a[1],b[1],x),mv(a[2],b[2],x),a[3]+(b[3]-a[3])*x,(a[4]||0)+((b[4]||0)-(a[4]||0))*x]};
 const S={cam,blur:true,target:new THREE.Vector3(),size(w,h,d){r.setPixelRatio(d);r.setSize(w,h,false);co.setPixelRatio(d);co.setSize(w,h);cam.aspect=w/h;ln.uniforms.asp.value=w/h;cam.updateProjectionMatrix()},
  show(i){CI=i;if(!built[i]){seed(7001+i*977);const s=new THREE.Scene();s.environment=env;built[i]={s,...SHOTS[i].make(s)};s.environmentIntensity=built[i].env??.45}cur=built[i];rp.scene=bk.scene=fxp.scene=cur.s},
  draw(u,t,free,act=(u-.18)/.45){if(!cur)return;live.t=t;live.cam=cam;const sec=u*SHOTS[CI].d;if(!free){const[p,l,f,o]=path(cur.cam,u);cam.position.set(...p);S.target.set(...l);cam.up.set(0,1,0);if(Math.abs(p[0]-l[0])+Math.abs(p[2]-l[2])<.06)cam.up.set(0,0,-1);cam.lookAt(S.target);let z=0,sh=0;for(const[a,g=1]of cur.punch||[]){const q=sec-a;if(q>=0){z+=g*Math.exp(-q*8);sh+=g*Math.exp(-q*6)*(q<.6)}}cam.rotateZ(o+sh*.035*Math.sin(sec*67));cam.translateX(sh*.05*Math.sin(sec*83));cam.translateY(sh*.07*Math.cos(sec*71));cam.fov=f*(1-.13*z)*(1-.1*Math.max(0,u-1));cam.updateProjectionMatrix()}
   cam.updateMatrixWorld();cur.step(sec,t,u);{const q=cur.scr?cur.scr(sec):{};for(const a of['sp','fl','gl','tr','gr','pu'])ln.uniforms[a].value=q[a]||0;ln.uniforms.tm.value=sec}bk.enabled=S.blur&&!free&&!cur.sharp;const q=cur.focus;bk.uniforms.focus.value=typeof q=='function'?q(u):q??cam.position.distanceTo(S.target);ln.uniforms.k.value=S.blur?(cur.lens??.07):0;ln.uniforms.vig.value=S.blur?.6:.3;co.render()}};
 return S}
