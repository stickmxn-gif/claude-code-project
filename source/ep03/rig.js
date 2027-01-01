let UID=0;const rd=Math.PI/180;
// two-bone IK, elbow/knee always bends to side dir, reach clamped 25..98% so joints never lock or fold through
function ik(a,b,l1,l2,dir,mx=.985){let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1;const m=(l1+l2)*mx,n=(l1+l2)*.3,dd=Math.min(m,Math.max(n,d));dx*=dd/d;dy*=dd/d;const w=[a[0]+dx,a[1]+dy],A=Math.atan2(dy,dx),B=Math.acos(cl((l1*l1+dd*dd-l2*l2)/(2*l1*dd),-1,1));return{e:[a[0]+l1*Math.cos(A+dir*B),a[1]+l1*Math.sin(A+dir*B)],w}}
const pt=p=>p[0].toFixed(1)+' '+p[1].toFixed(1);
const HX={ // hand shapes, wrist at 0,0, fingers up
 fist:`<rect x=-34 y=-62 width=68 height=64 rx=24 fill="${SK}" ${S} stroke-width=7 /><path d="M-14 -58v24M4 -60v24M20 -56v20" ${S} stroke-width=5 /><path d="M-30 -22 Q-8 -34 12 -22" fill=none ${S} stroke-width=6 />`,
 open:[[-26,-96,-40],[-8,-108,-13],[11,-106,15],[27,-92,40]].map(([x,y,t])=>limb(`M${x} -38 L${t} ${y}`,15,SK)).join('')+limb('M-26 -18 L-56 -48',16,SK)+`<rect x=-34 y=-58 width=68 height=62 rx=24 fill="${SK}" ${S} stroke-width=7 /><path d="M-24 -50h48v24h-48z" fill="${SK}"/>`,
 point:limb('M-14 -40 L-16 -116',17,SK)+`<rect x=-34 y=-62 width=68 height=64 rx=24 fill="${SK}" ${S} stroke-width=7 /><path d="M4 -60v24M20 -56v20" ${S} stroke-width=5 /><path d="M-24 -20 Q0 -36 16 -22" fill=none ${S} stroke-width=6 />`,
 relax:[[-20,-86],[-4,-92],[12,-90],[25,-80]].map(([x,y])=>limb(`M${x} -36 L${x*.9} ${y}`,14,SK)).join('')+`<rect x=-32 y=-58 width=64 height=62 rx=24 fill="${SK}" ${S} stroke-width=7 /><path d="M-22 -52h44v22h-44z" fill="${SK}"/>`+limb('M-26 -24 L-40 -54',14,SK),
 thumb:limb('M-26 -34 L-72 -40',19,SK)+`<rect x=-34 y=-62 width=68 height=64 rx=24 fill="${SK}" ${S} stroke-width=7 /><path d="M0 -44h32M0 -28h34M2 -12h30" ${S} stroke-width=5 />`};
const CH={ning:{top:Y,topD:YD,in:C,leg:HL,shoe:R,w:1},boss:{top:'#3C4A73',topD:'#2C3860',in:'#fff',leg:'#2C3860',shoe:'#1b2238',w:1.32},nong:{top:'#6FB59B',topD:'#549A80',in:'#6FB59B',leg:'#7A86A8',shoe:'#fff',w:.92}};
// ---------- expression rig
function eyeX(x,e,sd,k=1){const y=22,id='z'+(++UID),lu=e.lu??.36,ll=e.ll??0,la=(e.la||0)*16*sd,W=40*k,H=44*k;
 if(e.eye=='arc')return `<path d="M${x-34} ${y+10} Q${x} ${y-40} ${x+34} ${y+10}" fill=none ${S} stroke-width=12 />`;
 if(e.eye=='shut')return `<path d="M${x-34} ${y} Q${x} ${y+22} ${x+34} ${y}" fill=none ${S} stroke-width=11 />`;
 if(e.eye=='x')return `<path d="M${x-24} ${y-22}l48 44m0 -44l-48 44" fill=none ${S} stroke-width=12 />`;
 const u=y-H+2*H*lu,b=y+H-2*H*ll,l=u+la,r=u-la,ps=22*(e.ps||1)*k,px=x+(e.px||0),py=y+4+(e.py||0);
 return `<clipPath id=${id}><path d="M${x-60} ${l} L${x+60} ${r} V${b} H${x-60}Z"/></clipPath><g clip-path="url(#${id})"><ellipse cx=${x} cy=${y} rx=${38*k} ry=${42*k} fill="#fff"/><circle cx=${px} cy=${py} r=${ps} fill="${N}"/><circle cx=${px+ps*.36} cy=${py-ps*.36} r=${ps*.32} fill="#fff"/>${e.wet?`<ellipse cx=${x} cy=${y+34} rx=34 ry=14 fill="#9ADCF5"/>`:''}</g><path d="M${x-W} ${l+la*-.3+3} Q${x} ${(l+r)/2-5} ${x+W} ${r+la*.3+3}" fill=none ${S} stroke-width=10 />${ll>.04?`<path d="M${x-30} ${b+2} Q${x} ${b-8} ${x+30} ${b+2}" fill=none ${S} stroke-width=6 />`:''}`}
function mouthX(e){const m=e.m||'flat',y=126,x=(e.mx||0),id='z'+(++UID),L=(d,w=8)=>`<path d="${d}" fill=none ${S} stroke-width=${w} />`;
 const box=(d,inn)=>`<clipPath id=${id}><path d="${d}"/></clipPath><path d="${d}" fill="#7A2430"/><g clip-path="url(#${id})">${inn}</g>${L(d,7)}`;
 switch(m){
 case'smile':return L(`M${x-34} ${y-6} Q${x} ${y+26} ${x+34} ${y-6}`);
 case'frown':return L(`M${x-28} ${y+10} Q${x} ${y-16} ${x+28} ${y+10}`);
 case'smirk':return L(`M${x-26} ${y+4} Q${x+8} ${y+14} ${x+38} ${y-14}`)+L(`M${x+34} ${y-22} q12 4 10 16`,6);
 case'wavy':return L(`M${x-36} ${y+2} q9 -14 18 0 t18 0 t18 0 t18 0`);
 case'pout':return L(`M${x-14} ${y+4} Q${x} ${y-12} ${x+14} ${y+4}`)+L(`M${x-10} ${y+18} h20`,5);
 case'grit':{const d=`M${x-42} ${y-12} Q${x} ${y-20} ${x+42} ${y-12} Q${x+48} ${y+16} ${x+38} ${y+20} Q${x} ${y+12} ${x-38} ${y+20} Q${x-48} ${y+16} ${x-42} ${y-12}Z`;return box(d,`<rect x=${x-60} y=${y-30} width=120 height=60 fill="#fff"/><path d="M${x-60} ${y+2}h120M${x-24} ${y-30}v60M${x-6} ${y-30}v60M${x+12} ${y-30}v60M${x+30} ${y-30}v60" stroke="${N}" stroke-width=4 />`)}
 case'grin':{const d=`M${x-56} ${y-20} Q${x} ${y-2} ${x+56} ${y-20} Q${x+46} ${y+38} ${x} ${y+40} Q${x-46} ${y+38} ${x-56} ${y-20}Z`;return box(d,`<path d="M${x-70} ${y-40}h140v42q-70 26 -140 0z" fill="#fff"/><path d="M${x-28} ${y-30}v44M${x} ${y-30}v48M${x+28} ${y-30}v44" stroke="#C9CFDA" stroke-width=3 /><ellipse cx=${x} cy=${y+40} rx=28 ry=14 fill="${R}"/>`)}
 case'cry':{const d=`M${x-36} ${y+16} Q${x-30} ${y-18} ${x} ${y-18} Q${x+30} ${y-18} ${x+36} ${y+16} Q${x+18} ${y+4} ${x} ${y+14} Q${x-18} ${y+4} ${x-36} ${y+16}Z`;return box(d,`<rect x=${x-40} y=${y-24} width=80 height=14 fill="#fff"/>`)}
 case'o':return box(`M${x-16} ${y+6} a16 22 0 1 0 32 0 a16 22 0 1 0 -32 0Z`,'');
 case'talk':return mouth(e.mo??.6,e.mw||1,x,y);
 default:return L(`M${x-26} ${y} Q${x} ${y+3} ${x+26} ${y}`)}}
function face(e,ch){const bi=e.bi||0,bo=e.bo||0,ar=e.arch||0,k=ch=='boss'?.72:ch=='nong'?1.08:1,ex=ch=='boss'?66:76,bw=ch=='boss'?24:13,bc=ch=='boss'?'#4A4E5C':ch=='nong'?'#6B3F2A':N;
 const br=(sd,r)=>{const y0=ch=='boss'?-44:-66;return`<path d="M${sd*(ex+34)} ${y0+bo+r} Q${sd*ex} ${y0-12-ar+(bi+bo)/2+r} ${sd*(ex-32)} ${y0+bi+r}" fill=none stroke="${bc}" stroke-width=${bw} stroke-linecap=round />`};
 let o='';if(e.blush!==0)o+=`<ellipse cx=-104 cy=98 rx=30 ry=17 fill="${R}" opacity=${e.blush||.28} /><ellipse cx=104 cy=98 rx=30 ry=17 fill="${R}" opacity=${e.blush||.28} />`;
 o+=eyeX(-ex,e,-1,k)+eyeX(ex,e,1,k);
 if(ch=='ning'){const gl=e.glint||0;o+=`<g fill="#fff" fill-opacity=${.14+.86*gl} ${S} stroke-width=8><circle cx=-76 cy=24 r=62 /><circle cx=76 cy=24 r=62 /></g><path d="M-15 16 Q0 6 15 16 M-138 16 L-166 6 M138 16 L166 6" fill=none ${S} stroke-width=8 />`+(gl?`<path d="M-104 50l40 -56M48 50l40 -56" stroke="${MT}" stroke-width=12 stroke-linecap=round />`:'')}
 o+=br(-1,e.bl||0)+br(1,e.br||0)+(ch=='boss'?`<path d="M-24 58 q24 26 48 0" fill=none ${S}/>`:`<path d="M-6 76 Q4 86 10 76" fill=none stroke="${SD}" stroke-width=8 stroke-linecap=round />`);
 if(e.m=='grin'||e.eye=='arc')o+=`<path d="M-92 74 q-14 24 -8 42 M92 74 q14 24 8 42" fill=none stroke="${SD}" stroke-width=7 stroke-linecap=round />`;
 if(ch=='boss')o+=mouthX({...e,m:e.m||'smile'}).replace(/^/,`<g transform="translate(0 28)">`)+`</g><path d="M-74 118 q74 -52 148 0 q-40 6 -74 -10 q-34 16 -74 10z" fill="#6B6F7D" ${S} stroke-width=7 />`;else o+=mouthX(e);
 if(e.stache)o+=`<path d="M-70 106 q70 -50 140 0 q-38 8 -70 -8 q-32 16 -70 8z" fill="#6B6F7D" ${S} stroke-width=7 />`;
 if(e.tear)o+=[-1,1].map(s=>`<path d="M${s*(ex)-14} 60 q-8 70 -4 130 h36 q4 -70 -6 -130z" fill="#9ADCF5" stroke="#5AAFD6" stroke-width=5 />`).join('');
 return o}
function headX(ch,e,turn=0,nod=0,hair=0){const t=turn*24,n=nod*16;let o='';const sh=`M-160 -70 C-172 90 -110 208 0 212 C110 208 172 90 160 -70 C120 -150 -120 -150 -160 -70Z`,bossy=ch=='boss'||e.bossHair;
 if(ch=='nong')o+=`<path d="M120 -150 C250 -190 300 -40 ${250+hair*2} ${120} C240 60 200 -20 130 -70Z" fill="#8A5237" ${S}/><path d="M-196 -40 C-206 -240 206 -240 196 -40 C200 40 190 90 172 110 H-172 C-190 90 -200 40 -196 -40Z" fill="#8A5237" ${S}/>`;
 else if(!bossy)o+=`<path d="M-205 -60 C-215 -260 215 -260 205 -60 C222 40 ${226+hair} 130 ${214+hair} 205 Q${150+hair} 232 ${108+hair} 205 L-${108-hair} 205 Q-${150-hair} 232 -${214-hair} 205 C-${226-hair} 130 -222 40 -205 -60Z" fill="${N}" ${S}/>`;
 if(bossy){const f=ch=='boss'?'#EDB98C':SK;o+=`<path d="M-170 -30 C-180 -236 180 -236 170 -30 C185 120 120 ${ch=='boss'?224:212} 0 ${ch=='boss'?226:212} C-120 212 -185 120 -170 -30Z" fill="${f}" ${S}/><path d="M-172 40 C-222 -60 -176 -146 -148 -134 C-150 -80 -160 -20 -156 50Z M172 40 C222 -60 176 -146 148 -134 C150 -80 160 -20 156 50Z" fill="${ch=='boss'?'#6B6F7D':N}" ${S}/><path d="M-60 -200 q30 -44 60 -4 M-10 -204 q34 -40 60 4" fill=none ${S} stroke-width=7 /><path d="M-70 -150 q56 -28 110 -8" stroke="#fff" stroke-width=14 fill=none opacity=.65 stroke-linecap=round />`}
 else o+=`<path d="${sh}" fill="${SK}" ${S}/><path d="M150 -10 C160 90 104 190 10 208 C70 170 120 90 118 0Z" fill="${SD}" opacity=.4 />`;
 if(e.gloom)o+=`<g opacity=.5>${[-120,-90,-60,-30,0,30,60,90,120].map(x=>`<path d="M${x} -110V${-30+Math.abs(x)%50}" stroke="#4C5A8C" stroke-width=7 />`).join('')}</g><path d="M-160 -70 C-164 0 -150 20 -140 20 H140 C150 20 164 0 160 -70 Z" fill="#4C5A8C" opacity=.28 />`;
 o+=g(t,n,1,0,face(e,ch));
 const bt=t*.4;
 if(ch=='nong')o+=`<path d="M-172 30 C-200 -90 -150 -205 0 -208 C150 -205 200 -90 172 30 C164 -30 150 -66 126 -96 C60 -76 0 -110 -40 -140 C-60 -100 -110 -80 -140 -70 C-160 -40 -166 -10 -172 30Z" fill="#8A5237" ${S}/><path d="M-90 -160 Q-40 -186 30 -180" stroke="#B0714F" stroke-width=14 fill=none stroke-linecap=round /><circle cx=138 cy=-128 r=20 fill="${Y}" ${S} stroke-width=7 />`;
 else if(!bossy)o+=`<path d="M-172 40 C-200 -90 -150 -205 0 -208 C150 -205 200 -90 172 40 C168 -20 158 -60 142 -90 Q92 -80 ${50+bt} -92 L${36+bt} -112 L${24+bt} -90 Q-60 -78 -142 -90 C-158 -60 -168 -20 -172 40Z" fill="${N}" ${S}/><path d="M-112 -140 Q-60 -178 20 -176" fill=none stroke="${HL}" stroke-width=16 stroke-linecap=round /><path d="M-60 -196 Q-78 -140 -72 -96 M60 -196 Q90 -140 92 -92 M-196 60 Q-204 130 -192 196 M196 60 Q204 130 192 196" fill=none stroke="${HL}" stroke-width=6 stroke-linecap=round opacity=.8 />`;
 if(e.vein)o+=g(128,-118,1,8,`<path d="M-26 -8q18 0 18 -18M8 -26q0 18 18 18M26 8q-18 0 -18 18M-8 26q0 -18 -18 -18" fill=none stroke="${R}" stroke-width=11 stroke-linecap=round />`);
 if(e.sweat)o+=[[176,-60,1],[-184,-20,.75],[196,40,.6]].slice(0,e.sweat).map(([x,y,s])=>g(x,y,s,x>0?-12:12,`<path d="M0 -44 C26 0 28 34 0 36 C-28 34 -26 0 0 -44Z" fill="#9ADCF5" stroke="#5AAFD6" stroke-width=6 />`)).join('');
 return o}
// ---------- body rig: pelvis at 0,0
function fig(ch,p,e,mode=''){const c=CH[ch],P={lean:0,tilt:0,turn:0,nod:0,shL:0,shR:0,hL:[-170,0],hR:[170,0],eL:1,eR:-1,fL:[-62,372],fR:[62,372],kL:1,kR:-1,HL:'relax',HR:'relax',wL:0,wR:0,hair:0,flL:1,flR:1,...p};P.lean=cl(P.lean,-50,50);P.tilt=cl(P.tilt,-25,25);P.wL=cl(P.wL,-60,60);P.wR=cl(P.wR,-60,60);const tc='t'+(++UID);
 const sp=280,ne=[Math.sin(P.lean*rd)*sp,-Math.cos(P.lean*rd)*sp],dx=Math.cos(P.lean*rd),dy=Math.sin(P.lean*rd),W=116*c.w,
 sL=[ne[0]-dx*W-dy*34,ne[1]-dy*W+dx*34-P.shL],sR=[ne[0]+dx*W-dy*34,ne[1]+dy*W+dx*34-P.shR],
 A=ik(sL,P.hL,142,132,P.eL),Bb=ik(sR,P.hR,142,132,P.eR),hl=[-50*c.w,10],hr=[50*c.w,10],LL=ik(hl,P.fL,186,184,P.kL,.998),LR=ik(hr,P.fR,186,184,P.kR,.998),
 ha=(P.lean*.5+P.tilt),hc=[ne[0]+Math.sin(ha*rd)*158,ne[1]-Math.cos(ha*rd)*158];
 const seg=(a,b,c2,w1,w2,f)=>[1,0].map(o=>`<path d="M${pt(a)}L${pt(b)}" stroke="${o?N:f}" stroke-width="${w1+(o?17:0)}" stroke-linecap=round /><path d="M${pt(b)}L${pt(c2)}" stroke="${o?N:f}" stroke-width="${w2+(o?17:0)}" stroke-linecap=round />`).join('');
 const arm=(s,J,H,w,sd)=>{const a=Math.atan2(J.w[1]-J.e[1],J.w[0]-J.e[0])/rd+90,ux=Math.cos((a-90)*rd),uy=Math.sin((a-90)*rd);
  return g(J.w[0]+ux*6,J.w[1]+uy*6,.9*(ch=='boss'?1.12:1),a+w,`<g transform="scale(${sd*(sd<0?P.flL:P.flR)} 1)">${H?HX[H]:''}</g>`)+seg(s,J.e,[J.w[0]-ux*4,J.w[1]-uy*4],68*Math.min(1.1,c.w),58,c.top)+`<circle cx=${s[0]} cy=${s[1]} r=${68*Math.min(1.1,c.w)/2+10} fill="${c.top}" clip-path="url(#${tc})"/>`+g(J.w[0]-ux*8,J.w[1]-uy*8,1,a,`<path d="M-26 0H26" stroke="${c.topD}" stroke-width=9 stroke-linecap=round />`)+g(J.e[0],J.e[1],1,0,`<path d="M-12 -4q12 10 24 0" stroke="${c.topD}" stroke-width=7 fill=none stroke-linecap=round />`)};
 const foot=(J,sd)=>g(J.w[0],J.w[1],1,(P['ft'+(sd<0?'L':'R')]||0),`<path d="M-30 -10 H30 Q${40+sd*22} 34 ${30+sd*22} 40 H${-30+sd*22} Q${-44+sd*22} 34 -30 -10Z" fill="${c.shoe}" ${S}/>`);
 const leg=(h,J,sd)=>foot(J,sd)+seg(h,J.e,J.w,76*Math.min(1.12,c.w),56,c.leg);
 const w2=90*c.w,mid=[ne[0]*.5-dx*0,ne[1]*.5],torsoP=`M${pt(sL)} Q${pt([ne[0]-dx*40,ne[1]-dy*40-14])} ${pt([ne[0],ne[1]-6])} Q${pt([ne[0]+dx*40,ne[1]+dy*40-14])} ${pt(sR)} C${pt([sR[0]+10,sR[1]+90])} ${w2+8} -60 ${w2} 44 Q0 66 ${-w2} 44 C${-w2-8} -60 ${pt([sL[0]-10,sL[1]+90])} ${pt(sL)}Z`;
 const loc=(x,y)=>[ne[0]+dx*x-dy*y,ne[1]+dy*x+dx*y];
 let t=`<clipPath id=${tc}><path d="${torsoP}"/></clipPath><path d="M${pt(loc(-34,-52))}L${pt(loc(34,-52))}L${pt(loc(36,16))}L${pt(loc(-36,16))}Z" fill="${SD}" ${S}/><path d="${torsoP}" fill="${c.top}" ${S}/>`;
 if(ch!='nong')t+=`<path d="M${pt(loc(-44,0))} Q${pt(loc(0,26))} ${pt(loc(44,0))} L20 54 H-20Z" fill="${c.in}" ${S} stroke-width=7 />`;
 if(ch=='ning'&&!e.tie){const sw=P.lan||0;t+=`<path d="M${pt(loc(-40,2))} L${sw} -78 L${pt(loc(40,2))}" fill=none stroke="${R}" stroke-width=10 />`+g(sw,-78,.8,sw*-.4,`<rect x=-38 y=0 width=76 height=100 rx=10 fill="#fff" ${S}/><circle cy=34 r=16 fill="${N}"/><path d="M-20 66h40M-16 80h32" stroke="${R}" stroke-width=6 />`)}
 if(ch=='boss'||e.tie)t+=`<path d="M${pt(loc(-14,14))}L${pt(loc(14,14))}L${pt(loc(9,44))}L22 -40L0 -6L-22 -40L${pt(loc(-9,44))}Z" fill="${R}" ${S} stroke-width=7 />`;
 if(ch!='nong')t+=`<path d="M${pt(loc(-46,-10))}L${pt(loc(0,42))}L${pt(loc(-42,62))}L${pt(loc(-66,6))}Z M${pt(loc(46,-10))}L${pt(loc(0,42))}L${pt(loc(42,62))}L${pt(loc(66,6))}Z" fill="${ch=='boss'?'#2C3860':'#fff'}" ${S} stroke-width=7 />`;
 else t+=`<path d="M${pt(loc(-62,4))}Q${pt(loc(0,62))} ${pt(loc(62,4))}" fill=none stroke="${c.topD}" stroke-width=20 stroke-linecap=round /><path d="M${pt(loc(-16,34))}v60M${pt(loc(16,34))}v50" stroke="#fff" stroke-width=7 stroke-linecap=round /><path d="M-50 -50 H50 L64 14 H-64Z" fill="${c.topD}" ${S} stroke-width=7 />`;
 const hd=g(hc[0],hc[1],ch=='boss'?.76:.78,ha,headX(ch,e,P.turn,P.nod,P.hair)),aL=arm(sL,A,P.HL,P.wL,-1),aR=arm(sR,Bb,P.HR,P.wR,1);
 const legs=P.noleg?'':leg(hl,LL,-1)+leg(hr,LR,1);
 const J=[[0,0],ne,hc,sL,A.e,A.w,sR,Bb.e,Bb.w,hl,LL.e,LL.w,hr,LR.e,LR.w];
 const bn=(a,b)=>`<path d="M${pt(a)}L${pt(b)}" stroke="#fff" stroke-width=20 stroke-linecap=round /><path d="M${pt(a)}L${pt(b)}" stroke="#2F6BFF" stroke-width=10 stroke-linecap=round />`;
 const sk=bn(J[0],ne)+bn(ne,hc)+bn(sL,sR)+bn(sL,A.e)+bn(A.e,A.w)+bn(sR,Bb.e)+bn(Bb.e,Bb.w)+(P.noleg?'':bn(hl,hr)+bn(hl,LL.e)+bn(LL.e,LL.w)+bn(hr,LR.e)+bn(LR.e,LR.w))+J.slice(0,P.noleg?9:15).map((q,i)=>`<circle cx=${q[0]} cy=${q[1]} r=17 fill="${[4,7,10,13].includes(i)?R:Y}" stroke="#fff" stroke-width=6 />`).join('');
 const bk=P.back||'',body=legs+(bk.includes('L')?aL:'')+(bk.includes('R')?aR:'')+t+(P.armUnder?(bk.includes('L')?'':aL)+(bk.includes('R')?'':aR)+hd:hd+(bk.includes('L')?'':aL)+(bk.includes('R')?'':aR));
 return mode=='bones'?`<g opacity=.3>${body}</g>${sk}`:mode=='both'?body+sk:{body,J,legs,t,hd,aL,aR}}
const mixP=(a,b,u)=>{const o={...a};for(const k in b){const x=a[k],y=b[k];o[k]=typeof y=='number'?lp(typeof x=='number'?x:0,y,u):Array.isArray(y)&&Array.isArray(x)?y.map((v,i)=>lp(x[i],v,u)):u>=.5?y:(k in a?x:undefined);if(o[k]===undefined)delete o[k]}return o};
