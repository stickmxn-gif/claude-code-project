from ed import ed
import re
ed('site/fx.js',[
("side:THREE.DoubleSide,blending:THREE.AdditiveBlending,fog:false}));m.position.set(x,y/2,z)","side:THREE.BackSide,blending:THREE.AdditiveBlending,fog:false}));m.material.onBeforeCompile=q=>{q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vN,vP;varying float vY;').replace('#include <project_vertex>','#include <project_vertex>\\nvN=normalize(normalMatrix*normal);vP=mvPosition.xyz;vY=uv.y;');q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vN,vP;varying float vY;').replace('#include <opaque_fragment>','#include <opaque_fragment>\\nfloat e=abs(dot(normalize(vN),normalize(vP)));gl_FragColor.a*=2.2*e*e*(.25+.75*vY);')};m.position.set(x,y/2,z)"),
("depthTest:false,depthWrite:false,fog:false}));m.layers","depthWrite:false,fog:false}));m.layers"),
("m.position.copy(q);m.quaternion","m.position.copy(q).addScaledVector(f.setFromMatrixColumn(c.matrixWorld,2),.72);m.quaternion"),
("q=V();\n return t=>","q=V(),f=V();\n return t=>"),
])
s=open('site/shots.js').read()
s=re.sub(r",\[[\d.]+,(9|[\d.]+),'gloom',[^\]]*\]","",s);s=re.sub(r"\[[\d.]+,(9|[\d.]+),'gloom',[^\]]*\],?","",s)
open('site/shots.js','w').write(s)
ed('site/shots.js',[
("s.add(at(q,0,1.97,1.475,0,PI))","s.add(at(q,0,1.97,1.425,0,PI))"),
("const Z=-1.2,X=-.75;","const Z=-1.2,X=-.75,i0=s.children.length;"),
("X,yy(i)-.155,Z+.082)));s.add(at(plant(1.6),-3.4,0,-3.6)","X,yy(i)-.155,Z+.082)));const BD=s.children.slice(i0);s.add(at(box(12,5.2,.2,'#7C97A6',.01,{cast:false}),0,2.6,8),at(clock(.5),-.6,3.8,7.85,0,PI),at(pc(2.6,5.6)),at(pc(-2.6,5.2)),at(plant(1.6),4.6,0,6.8));s.add(at(plant(1.6),-3.4,0,-3.6)"),
("[.75,[2.1,1.7,3.7],[.05,1.5,-.9],50,-.02,0,'lin'],[1,[1.8,1.1,3.4],[.1,1.3,-.8],48,0]]","[.4,[2.0,2.7,3.8],[0,2.2,-.9],50,0,0,'lin'],[.41,[-1.5,2.0,-2.5],[.75,1.95,0],50,.04,1],[.76,[-1.2,1.25,-2.5],[.75,1.5,0],48,-.03,0,'lin'],[.77,[2.2,1.9,3.7],[-.2,1.3,-.9],50,0,1],[1,[1.9,1.5,3.1],[-.25,1.1,-.9],48,0]]"),
("hl.visible=t>T0}","hl.visible=t>T0;const bk=live.cam.position.z<-1.2;BD.forEach(o=>o.visible=!bk);if(bk)hl.visible=false}"),
("a=-2.45+i*.7","a=-1.8+i*.514"),
("{x:1.0,z:.62,ry:PI,lean:-.38","{x:1.0,z:1.0,ry:PI,lean:-.38"),
("[2.95,{z:.5,y:0,hop:0,lean:.1","[2.95,{z:.82,y:0,hop:0,lean:.06"),
("{lean:.62,nod:.45,hip:1.0,hL:[-.55,1.46,.75],hR:[.55,1.46,.75],e:'cry'}","{lean:.2,nod:.28,hip:.96,tilt:.12,hL:[-.34,1.62,.6],hR:[.34,1.62,.6],e:'cry'}"),
("ry:PI/2,lean:.25,y:.12","ry:1.1,lean:.25,y:.12"),("{x:-1.0,ry:PI/2,lean:-.22","{x:-1.0,ry:1.0,lean:-.22"),("x:1.95,ry:-PI/2,hL","x:1.95,ry:-1.1,hL"),
("s.add(at(ch,1.95,0,0,0,-PI/2))","s.add(at(ch,1.95,0,0,0,-1.1))"),
("at(L,.12,1.395,.05,0,.15+0)","at(L,-.02,1.395,.6,0,.15)"),("-.6+.6*u,0,PI/2,-1+u)","-.6+1.2*u,0,1,-1+u)"),
("[.27,[.1,2.3,5.9],[.2,1.95,0],50,.02,0,'lin'],[1,[-.5,2.35,5.5],[.3,2.0,0],50,-.02]]","[.27,[.6,2.5,6.9],[.35,1.95,0],50,.02,0,'lin'],[1,[.1,2.5,6.3],[.4,2.0,0],50,-.02]]"),
("[3.1,{j:0,...DOWN,hip:.82,lean:.3,nod:.3,tilt:.3,side:.1,e:'dead'}","[3.1,{j:0,...DOWN,hip:.95,lean:.12,nod:.16,tilt:.28,side:.08,e:'dead'}"),
("[1,[.5,2.4,-3.0],[0,1.9,1.9],50,.02]]","[1,[.5,2.6,-2.7],[0,1.95,1.9],50,.02]]"),
("c.rotation.y=-.0","c.position.y-=.2;c.scale.setScalar(.72)"),
("turn:(((u*3.2+i*.37)%1)<.5?.85:-.85)","turn:(((u*3.2+i*.37)%1)<.5?.55:-.55)"),
])
