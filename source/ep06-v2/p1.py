from ed import ed
ed('site/stage.js',[
("k:{value:.3},asp","k:{value:.3},sp:{value:0},fl:{value:0},gl:{value:0},tr:{value:0},tm:{value:0},asp"),
("uniform float k,asp,vig;","uniform float k,asp,vig,sp,fl,gl,tr,tm;float hs(float n){return fract(sin(n*91.7)*4375.5);}"),
("o*=mix(1.,smoothstep(1.35,.25,r),vig);","""o*=mix(1.,smoothstep(1.5,.3,r),vig);
 float an=(atan(d.y,d.x)+3.1416)*26.,f=floor(tm*14.),h=hs(floor(an)+f*7.);float ln=step(.45,h)*smoothstep(0.,.35,.5-abs(fract(an)-.5))*smoothstep(.55-.35*h,1.05,r);o=mix(o,vec3(1.3),ln*sp);
 float top=smoothstep(.35,1.,v.y);float vl=step(.6,hs(floor(v.x*46.)))*smoothstep(.45+.4*hs(floor(v.x*46.)+3.),1.,v.y);o=mix(o,o*vec3(.34,.38,.72),gl*.75);o=mix(o,vec3(.05,.05,.16),gl*(top*.45+vl*.4));
 o=mix(o,o*vec3(1.35,.42,.38)+vec3(.05,0.,0.),tr*smoothstep(.0,1.1,r+.25));o=mix(o,vec3(1.6),fl);"""),
("[rp,bk,ln,","""fxp=new RenderPass(new THREE.Scene(),cam);fxp.clear=false;{const go=fxp.render.bind(fxp);fxp.render=(...a)=>{const s=fxp.scene,b=s.background;s.background=null;r.shadowMap.autoUpdate=false;cam.layers.set(1);go(...a);cam.layers.set(0);r.shadowMap.autoUpdate=true;s.background=b};const gb=bk.render.bind(bk);bk.render=(...a)=>{const H=cur.air??=(()=>{const q=[];cur.s.traverse(o=>{if(o.userData.air)q.push(o)});return q})();H.forEach(o=>o.visible=false);gb(...a);H.forEach(o=>o.visible=true)}}[rp,bk,fxp,ln,"""),
("ln=new ShaderPass(LENS);","ln=new ShaderPass(LENS),"),
("rp.scene=bk.scene=cur.s","rp.scene=bk.scene=fxp.scene=cur.s"),
("live.t=t;cur.step(back(act),t,u,S.k??9);if(!free)","live.t=t;live.cam=cam;const sec=u*SHOTS[CI].d;if(!free)"),
("show(i){","show(i){CI=i;"),("let cur=null;","let cur=null,CI=0;"),
("cam.rotateZ(o);cam.fov=f;","let z=0,sh=0;for(const[a,g=1]of cur.punch||[]){const q=sec-a;if(q>=0){z+=g*Math.exp(-q*8);sh+=g*Math.exp(-q*6)*(q<.6)}}cam.rotateZ(o+sh*.035*Math.sin(sec*67));cam.translateX(sh*.05*Math.sin(sec*83));cam.translateY(sh*.07*Math.cos(sec*71));cam.fov=f*(1-.13*z);"),
("bk.enabled=","cam.updateMatrixWorld();cur.step(sec,t,u);{const q=cur.scr?cur.scr(sec):{};for(const a of['sp','fl','gl','tr'])ln.uniforms[a].value=q[a]||0;ln.uniforms.tm.value=sec}bk.enabled="),
("S.blur?(cur.lens??.35):0","S.blur?(cur.lens??.07):0"),("S.blur?.85:.3","S.blur?.6:.3"),
])
s=open('site/stage.js').read();s=s.replace("float c=.012*r*(.4+k);","float c=.004*r;");open('site/stage.js','w').write(s)
