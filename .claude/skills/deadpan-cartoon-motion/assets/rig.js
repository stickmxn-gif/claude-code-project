const O='#45210F',SK='#F2B58C',SKD='#DB9068',HR='#2F2B3D',HRL='#4A4560',Y='#EDB12E',YD='#CF8F1C',R='#D8402F',CR='#F6EAD0',NV='#33446E',GR='#3FA24B',GRD='#2B7C3A',W='#FFFDF4';
let U=0,G=0,AM=0,CZ=0,CX=0;const sn=Math.sin;const id=()=>'i'+(++U),rd=Math.PI/180,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const g=(x,y,s,r,c,a='')=>`<g transform="translate(${x} ${y}) rotate(${r||0}) scale(${Array.isArray(s)?s.join(' '):s})" ${a}>${c}</g>`;
const p=(d,f,w=9,a='')=>`<path d="${d}" fill="${f}" stroke="${O}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${a}/>`;
const ln=(d,c=O,w=7,a='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
const f=(d,c,a='')=>`<path d="${d}" fill="${c}" ${a}/>`;
const r=(x,y,w,h,c,rx=0,a='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" rx="${rx}" ${a}/>`;
const el=(x,y,a,b,c,z='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}" ${z}/>`;
const tx=(x,y,z,t,c=O,a='')=>`<text x="${x}" y="${y}" font-size="${z}" text-anchor="middle" fill="${c}" ${a}>${t}</text>`;
const lg=(stops,v=1)=>{const i=id();return[`<linearGradient id="${i}" x1="0" y1="0" x2="${v?0:1}" y2="${v?1:0}">${stops.map(([o,c,k=1])=>`<stop offset="${o}" stop-color="${c}" stop-opacity="${k}"/>`).join('')}</linearGradient>`,`url(#${i})`]};
const rg=(stops,cx=.5,cy=.5,R=.6)=>{const i=id();return[`<radialGradient id="${i}" cx="${cx}" cy="${cy}" r="${R}">${stops.map(([o,c,k=1])=>`<stop offset="${o}" stop-color="${c}" stop-opacity="${k}"/>`).join('')}</radialGradient>`,`url(#${i})`]};
const bl=(b,c)=>`<g style="filter:blur(${b}px)">${c}</g>`;
// shade: same silhouette, darker band on one side, clipped inside
const shade=(d,c,dx,dy,op=.55)=>{const i=id(),m=id();return`<clipPath id="${i}"><path d="${d}"/></clipPath><mask id="${m}"><rect x="-2000" y="-2000" width="4000" height="4000" fill="#fff"/><path d="${d}" fill="#000" transform="translate(${dx} ${dy})"/></mask><g clip-path="url(#${i})"><path d="${d}" fill="${c}" opacity="${op}" mask="url(#${m})"/></g>`};
const sp=(d,c,cd,dx=-16,dy=-12,w=9)=>f(d,c)+shade(d,cd,dx,dy)+p(d,'none',w);
function ik(a,b,l1,l2,dir,mx=.985,sd=0){if(sd){const c=[1,-1].map(k=>ik(a,b,l1,l2,k,mx)),z=c.map(j=>(j.e[0]-a[0])*sd+(j.e[1]-a[1])*.8);const w=.5+.5*Math.tanh((z[0]-z[1])/38);return{e:[0,1].map(i=>c[0].e[i]*w+c[1].e[i]*(1-w)),w:c[0].w}}let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1;const dd=cl(d,(l1+l2)*.3,(l1+l2)*mx);dx*=dd/d;dy*=dd/d;const A=Math.atan2(dy,dx),B=Math.acos(cl((l1*l1+dd*dd-l2*l2)/(2*l1*dd),-1,1));return{e:[a[0]+l1*Math.cos(A+dir*B),a[1]+l1*Math.sin(A+dir*B)],w:[a[0]+dx,a[1]+dy]}}
const q=a=>a[0].toFixed(1)+' '+a[1].toFixed(1);
const lb=(d,w,c)=>ln(d,O,w+15)+ln(d,c,w);
// hands: wrist at 0,0 pointing up
const hand=(k,s,sd)=>{const pm=`M-26 2 C-36 -20 -36 -46 -22 -58 C-6 -66 18 -64 27 -54 C36 -40 34 -16 26 2Z`;
 const fg=a=>a.map(([x,y,t,w=15])=>lb(`M${x} -44L${t} ${y}`,w,s)).join('');
 if(k=='open')return fg([[-20,-94,-36],[-6,-106,-11],[9,-104,14],[22,-90,36]])+lb('M-22 -20L-54 -44',16,s)+p(pm,s,8)+f('M-20 -54h42v26h-42z',s)+ln('M-10 -30q12 -8 22 0',sd,5);
 if(k=='point')return lb('M-12 -44L-14 -112',17,s)+p(pm,s,8)+ln('M4 -60v22M18 -56v18',O,5)+ln('M-22 -18q20 -14 34 -2',O,6);
 if(k=='fist')return p(pm,s,8)+ln('M-12 -60v22M3 -62v22M17 -58v20',O,5)+ln('M-28 -22q20 -12 36 0',O,6);
 if(k=='thumb')return lb('M-20 -40L-28 -98',18,s)+p(pm,s,8)+ln('M2 -48h26M2 -34h28M4 -20h24',O,5);
 return fg([[-17,-82,-18,14],[-3,-88,-3,14],[11,-86,11,14],[22,-76,22,13]])+p(pm,s,8)+f('M-18 -56h38v24h-38z',s)+lb('M-22 -22L-34 -50',14,s)};
const LK={lead:{sk:SK,sd:SKD,hr:HR,hl:HRL,top:Y,td:YD,leg:NV,ld:'#26345A',shoe:'#C8422F',in:CR,gl:1,bob:1,lan:1},
 elder:{sk:'#E9AE88',sd:'#C98560',hr:'#A9A6A6',hl:'#CBC8C4',top:'#8C6AA8',td:'#6E4F8A',leg:'#6B5546',ld:'#54423A',shoe:'#7A4B34',in:'#8C6AA8',bun:1,ap:1,old:1},
 friend:{sk:'#EFAE82',sd:'#D08A60',hr:'#8A4A26',hl:'#AC6538',top:'#D9743A',td:'#B65A28',leg:'#55708E',ld:'#425A76',shoe:'#F3E8D2',in:'#F6EAD0',spk:1,hat:1},
 clerk:{sk:'#F4BE98',sd:'#DB9770',hr:'#26222C',hl:'#454052',top:'#5C86B4',td:'#456B96',leg:'#3B4560',ld:'#2C354C',shoe:'#3A2C28',in:W,bun:1,tie:1}};
const mono=(c='#B7A48C',d='#96836D',h='#8F7D69')=>({sk:c,sd:d,hr:h,hl:c,top:'#A39079',td:'#857461',leg:'#8A7966',ld:'#736453',shoe:'#6D5E4F',in:c,ex:1});
LK.e1={...mono(),bald:1};LK.e2={...mono(),bun:1};LK.e3={...mono('#C2AF96'),spk:1};LK.e4={...mono('#AD9A83'),helm:1};
const EX={neutral:{lu:.42,m:'flat'},sleepy:{lu:.56,m:'flat',bo:4},dead:{lu:.6,ll:.06,m:'flat',bag:1},smug:{lu:.46,bl:-10,m:'smirk'},shock:{lu:-.02,ps:.62,bi:-26,bo:-22,m:'o',ln:1},gasp:{lu:-.02,ps:.5,bi:-30,bo:-20,m:'O',sw:1,ln:1},huh:{lu:.16,bl:-26,br:4,m:'pout'},grit:{lu:.3,bi:16,bo:-12,m:'grit',vein:1},yell:{lu:.14,bi:20,bo:-14,m:'yell',vein:1},sad:{lu:.34,bi:-22,bo:8,m:'frown'},happy:{eye:'arc',bi:-8,m:'grin'},love:{eye:'arc',bi:-8,m:'smile',blush:1},glare:{lu:.48,ll:.08,bi:18,bo:-8,m:'frown'},blow:{eye:'shut',m:'pout',bi:6,blush:1},panic:{lu:.0,ps:.45,bi:-28,bo:4,m:'wavy',sw:2},serve:{lu:.36,m:'smile',bi:-4}};
function eye(x,e,sd,k,c){const i=id(),H=46*k,Wd=37*k,lu=e.lu??.4,ll=e.ll||0,y=10;if(e.eye=='arc')return ln(`M${x-28*k} ${y+12}Q${x} ${y-34} ${x+28*k} ${y+12}`,O,9);if(e.eye=='shut')return ln(`M${x-28*k} ${y+4}Q${x} ${y+24} ${x+28*k} ${y+4}`,O,9);
 const u=y-H+2*H*lu,b=y+H-2*H*ll,ps=16*(e.ps||1),px=x+(e.px||0)*k,py=y+4+(e.py||0);
 return `<clipPath id="${i}"><ellipse cx="${x}" cy="${y}" rx="${Wd}" ry="${H}"/></clipPath>`+el(x,y,Wd,H,c.ex?'#E4D8C6':W)+`<g clip-path="url(#${i})">`+el(px,py,ps,ps*1.1,'#2A1712')+el(px+ps*.35,py-ps*.4,ps*.32,ps*.32,'#fff')+(lu>0?r(x-60,y-H-20,120,u-y+H+20,c.sd)+r(x-60,y-H-20,120,u-y+H+12,c.sk,0,'opacity=".55"')+ln(`M${x-60} ${u}H${x+60}`,O,7):'')+(ll?r(x-60,b,120,60,c.sd)+ln(`M${x-60} ${b}H${x+60}`,O,6):'')+`</g>`+`<ellipse cx="${x}" cy="${y}" rx="${Wd}" ry="${H}" fill="none" stroke="${O}" stroke-width="6.5"/>`+(e.bag?ln(`M${x-22*k} ${y+H+12}q${22*k} 10 ${44*k} 0`,c.sd,6):'')}
function mouth(m,x,y,e_={}){const L=(d,w=8)=>ln(d,O,w),bx=(d,inn)=>{const i=id();return`<clipPath id="${i}"><path d="${d}"/></clipPath>`+f(d,'#6E1F1C')+`<g clip-path="url(#${i})">${inn}</g>`+L(d,7)};
 const teeth=(a,b)=>r(x-80,a,160,b,W),tg=(c)=>el(x,c,30,16,'#D8604F');
 if(m=='talk'){const o=e_.mo||0;if(o<.1)return L(`M${x-20} ${y-3}Q${x} ${y+6} ${x+20} ${y-3}`);const w=20+10*o,h=6+32*o;return bx(`M${x-w} ${y-6}Q${x} ${y-12} ${x+w} ${y-6}Q${x+w} ${y+h} ${x} ${y+h}Q${x-w} ${y+h} ${x-w} ${y-6}Z`,teeth(y-30,28)+tg(y+h))}return{flat:()=>L(`M${x-20} ${y}H${x+20}`),smile:()=>L(`M${x-28} ${y-6}Q${x} ${y+18} ${x+28} ${y-6}`),smirk:()=>L(`M${x-22} ${y+2}Q${x+8} ${y+12} ${x+30} ${y-12}`),frown:()=>L(`M${x-22} ${y+8}Q${x} ${y-14} ${x+22} ${y+8}`),pout:()=>L(`M${x-10} ${y+2}q10 -12 20 0`),wavy:()=>L(`M${x-34} ${y}q9 ${13*sn(G*26)} 17 0t17 0t17 0t17 0`),
 o:()=>bx(`M${x-14} ${y+4}a14 19 0 1 0 28 0a14 19 0 1 0 -28 0Z`,''),O:()=>bx(`M${x-27} ${y+16}C${x-30} ${y-24} ${x+30} ${y-24} ${x+27} ${y+16}C${x+24} ${y+50} ${x-24} ${y+50} ${x-27} ${y+16}Z`,tg(y+42)),
 grit:()=>bx(`M${x-38} ${y-14}H${x+38}Q${x+44} ${y+2} ${x+36} ${y+20}H${x-36}Q${x-44} ${y+2} ${x-38} ${y-14}Z`,teeth(y-30,70)+ln(`M${x-60} ${y+3}h120M${x-20} ${y-30}v70M${x} ${y-30}v70M${x+20} ${y-30}v70`,O,4)),
 grin:()=>bx(`M${x-46} ${y-16}Q${x} ${y-4} ${x+46} ${y-16}Q${x+38} ${y+38} ${x} ${y+38}Q${x-38} ${y+38} ${x-46} ${y-16}Z`,teeth(y-30,30)+tg(y+40)),
 yell:()=>bx(`M${x-44} ${y-20}Q${x} ${y-40} ${x+44} ${y-20}Q${x+56} ${y+56} ${x} ${y+60}Q${x-56} ${y+56} ${x-44} ${y-20}Z`,teeth(y-50,36)+tg(y+56))}[m||'flat']()}
// head centre 0,0. turn -1..1, back=1 shows hair only
function head(k,e,o={}){const c=LK[k],t=(o.turn||0),s=t<0?-1:1,T=Math.abs(t),n=(o.nod||0)*16,hw=o.sway||0;let a='';
 const sh=`M-134 -60C-146 60 -118 156 0 162C118 156 146 60 134 -60C110 -140 -110 -140 -134 -60Z`;
 if(c.bob)a+=sp(`M-160 -50C-172 -196 172 -196 160 -50C172 30 ${178+hw} 110 ${170+hw} 168Q${120+hw} 190 ${80+hw} 168L${-80+hw} 168Q${-120+hw} 190 ${-170+hw} 168C${-178+hw} 110 -172 30 -160 -50Z`,c.hr,'#211C2C',14,-10);
 if(c.bun)a+=sp('M-46 -168C-60 -240 60 -240 46 -168Z',c.hr,c.ex?c.sd:'#00000033',-10,-6);
 if(o.back){const b=c.bald?c.sk:c.hr;return a+(c.bob?ln(`M-60 -150Q-80 0 -70 160M20 -160Q30 0 26 160M100 -120Q120 20 112 160`,c.hl,6):sp(sh.replace('156 0 162','120 0 130').replace('156 146','120 146'),b,c.ex?c.sd:'#00000044',14,-10)+(c.helm?HELM(c):''))+(o.top||'')}
 const ear=x=>c.bob?'':p(`M${x-26} 10a26 32 0 1 0 52 0a26 32 0 1 0 -52 0Z`,c.sk,8)+ln(`M${x+8} 0q-14 8 -4 26`,O,5);
 a+=ear(-136+T*s*-6)+ear(136+T*s*-6)+sp(sh,c.sk,c.sd,-18*s,-14);
 const X=t*34,k1=t>0?1:1-T*.18,k2=t>0?1-T*.18:1,ex=58,ec={...e};
 let F='';F+=eye(-ex,ec,-1,k1,c)+eye(ex*(1-T*.06),ec,1,k2,c);
 const bw=c.old?11:13,br=(x,sd,dy)=>ln(`M${x+sd*28} ${-58+(e.bo||0)+dy}Q${x} ${-70+((e.bi||0)+(e.bo||0))/2+dy} ${x-sd*26} ${-58+(e.bi||0)+dy}`,c.ex?c.hr:c.hr,bw);
 if(c.gl)F+=[-60,62].map(x=>`<circle cx="${x}" cy="12" r="56" fill="#fff" fill-opacity=".1" stroke="#1F1A26" stroke-width="10"/>`).join('')+ln('M-6 6q7 -8 14 0','#1F1A26',9)+ln(`M-116 6L${-140-X} -4M118 6L${140-X} -4`,'#1F1A26',8)+ln('M-92 -14q8 -14 22 -18M30 -14q8 -14 22 -18','#fff',7,'opacity=".8"');
 F+=br(-ex,-1,e.bl||0)+br(ex,1,e.br||0)+ln(s>0?'M4 50q16 6 2 16':'M-4 50q-16 6 -2 16',c.sd==SKD?'#B4683F':O,6)+(e.mo!=null&&e.m!='talk'?`<g transform="translate(0 ${102-102*(.45+.65*e.mo)}) scale(1 ${.45+.65*e.mo})">${mouth(e.m,X*.15,102)}</g>`:mouth(e.m,X*.15,102,e));
 if(!c.ex)F+=el(-94,76,22,12,R,`opacity="${e.blush?.45:.2}"`)+el(94,76,22,12,R,`opacity="${e.blush?.45:.2}"`);
 if(c.old)F+=ln('M-98 48q-10 8 -8 20M98 48q10 8 8 20M-46 112q-10 -14 2 -26M46 112q10 -14 -2 -26',c.sd,5);
 a+=g(X,n,1,0,F);
 if(c.bob)a+=sp(`M-136 64C-162 -60 -128 -168 0 -170C128 -168 162 -60 136 64C138 0 132 -40 112 -74Q${40+X} -62 ${X+14} -76L${X} -94L${X-12} -74Q-60 -62 -112 -74C-132 -40 -138 0 -136 64Z`,c.hr,'#211C2C',10,-8)+ln('M-92 -112Q-50 -146 14 -146',c.hl,13);
 else if(c.bun)a+=p(`M-136 6C-150 -96 -110 -168 0 -170C110 -168 150 -96 136 6C122 -50 100 -84 ${20+X} -110C-60 -84 -120 -60 -136 6Z`,c.hr,9)+ln('M-70 -126Q-30 -150 30 -148',c.hl,10);
 else if(c.spk)a+=p(`M-138 10C-148 -60 -140 -96 -124 -116L-132 -158L-88 -146L-70 -190L-30 -160L0 -204L30 -162L74 -190L86 -146L132 -156L122 -112C142 -90 148 -56 138 10C130 -36 116 -60 104 -74L70 -60L40 -84L4 -62L-34 -84L-66 -60L-104 -76C-118 -58 -130 -36 -138 10Z`,c.hr,9);
 if(c.helm)a+=HELM(c);
 if(c.hat)a+=g(10,-168,1,6,sp('M-52 10L0 -128L52 10Q0 26 -52 10Z','#5B9BD0','#3F7CB0',-10,0)+ln('M-34 -36L30 -8M-18 -78L16 -62',CR,9)+p('M-16 -130a16 16 0 1 0 32 0a16 16 0 1 0 -32 0Z',Y,7));
 if(e.vein)a+=g(c.gl?104:98,-112,1+.18*sn(G*16),8,ln('M-20 -6q14 0 14 -14M6 -20q0 14 14 14M20 6q-14 0 -14 14M-6 20q0 -14 -14 -14',R,8));
 if(e.sw)a+=[[166,-70,1],[-172,-20,.8]].slice(0,e.sw).map(([x,y,z])=>g(x,y+((G*70+x)%60+60)%60-20,z,x>0?-10:10,p('M0 -40C24 0 26 30 0 32C-26 30 -24 0 0 -40Z','#9FD3E6',6))).join('');
 if(e.ln)a+=ln('M-206 -110l-46 -26M-190 -160l-34 -40M-216 -52l-52 -6','#FFF6E0',13);
 return a+(o.top||'')}
const HELM=c=>p('M-150 -46C-146 -190 146 -190 150 -46Q0 -84 -150 -46Z','#D2C2AC',9)+p('M-168 -40Q0 -92 168 -40Q0 -56 -168 -40Z','#C2B098',8);
const EAR=(a=0,b=a,h=1)=>h<.02?'':[-1,1].map(s=>g(s*92,-132,[1,h],s*(18+(s<0?a:b)*88),sp('M-34 20C-62 -40 -40 -128 0 -138C40 -128 62 -40 34 20Z','#9A5A30','#77401F',-10,0)+f('M-16 6C-30 -36 -18 -92 0 -100C18 -92 30 -36 16 6Z','#EFAE93'))).join('');
// figure: pelvis 0,0. arms hL/hR targets, fL/fR feet
function fig(k,P={},e={}){if(typeof e=='string')e=EX[e];e={...e};const c=LK[k];P={lean:0,tilt:0,turn:0,hL:[-98,46],hR:[98,46],fL:[-36,214],fR:[36,214],kL:1,kR:-1,HL:'relax',HR:'relax',wL:0,wR:0,...P};{const h=(P.id??0)*1.9+k.charCodeAt(0)*1.3,s=P.still?.25:1;P.len=196+3.5*s*sn(G*3.1+h);P.tilt=(P.tilt||0)+1.3*s*sn(G*1.9+h);P.sway=(P.sway||0)+4*s*sn(G*2.4+h);P.hL=[P.hL[0],P.hL[1]+3*s*sn(G*3.1+h-.6)];P.hR=[P.hR[0],P.hR[1]+3*s*sn(G*3.1+h-.9)];const b=(G*1.05+h*.41)%2.6;if(!e.nb&&b<.17&&e.lu!=null)e.lu+=(1.02-e.lu)*(1-Math.abs(b-.085)/.085)}
 const L=P.lean*rd,len=P.len,ne=[Math.sin(L)*len,-Math.cos(L)*len],dx=Math.cos(L),dy=Math.sin(L),lo=(x,y)=>[ne[0]+dx*x-dy*y,ne[1]+dy*x+dx*y],SL=lo(-70,30),SR=lo(70,30);
 const A=ik(SL,P.hL,112,104,P.eL||1,.985,P.eL?0:-1),B=ik(SR,P.hR,112,104,P.eR||1,.985,P.eR?0:1),hl=[-32,6],hr=[32,6],LL=ik(hl,P.fL,104,104,P.kL,.998),LR=ik(hr,P.fR,104,104,P.kR,.998);
 const seg=(a,b,d,w1,w2,col,dk)=>{const d1=`M${q(a)}Q${q(b)} ${q(d)}`,D=`M${q(a)}L${q(b)}L${q(d)}`;return ln(D,O,w1+16)+ln(D,col,w1)+ln(D,dk,w1*.3,`opacity=".55" transform="translate(${w1*.3} ${w1*.1})"`)};
 const arm=(s,J,H,w,sd)=>{const a=Math.atan2(J.w[1]-J.e[1],J.w[0]-J.e[0])/rd+90,ux=Math.cos((a-90)*rd),uy=Math.sin((a-90)*rd);return g(J.w[0]+ux*4,J.w[1]+uy*4,.86,a+w,`<g transform="scale(${sd*(P['fl'+(sd<0?'L':'R')]||1)} 1)">${H?hand(H,c.sk,c.sd):''}</g>`)+seg(s,J.e,J.w,46,42,c.top,c.td)+g(J.w[0]-ux*4,J.w[1]-uy*4,1,a,r(-28,-10,56,20,c.ex?c.td:c.td,8,`stroke="${O}" stroke-width="7"`))+g(J.e[0],J.e[1],1,a,ln('M-6 4l14 -10',O,6))};
 const foot=(J,sd,an)=>g(J.w[0],J.w[1],1,an||0,sp(`M-26 -8H26Q${40+sd*16} 16 ${34+sd*16} 30H${-34+sd*16}Q${-40+sd*16} 16 -26 -8Z`,c.shoe,'#00000044',0,-8,8));
 const legs=P.noleg?'':[[hl,LL,-1,P.ftL],[hr,LR,1,P.ftR]].map(([h,J,sd,an])=>seg(h,J.e,[J.w[0],J.w[1]-14],50,44,c.leg,c.ld)+foot(J,sd,an)).join('');
 const tor=`M${q(lo(-58,2))}Q${q(lo(0,-12))} ${q(lo(58,2))}C${q(lo(88,14))} 84 -40 76 30Q0 44 -76 30C-84 -40 ${q(lo(-88,14))} ${q(lo(-58,2))}Z`;
 let t=p(`M${q(lo(-24,-44))}L${q(lo(24,-44))}L${q(lo(26,14))}L${q(lo(-26,14))}Z`,c.sd,8)+sp(tor,c.top,c.td,-18,-6);
 if(!P.back){if(k=='lead')t+=p(`M${q(lo(-30,-2))}Q${q(lo(0,18))} ${q(lo(30,-2))}L16 34H-16Z`,c.in,7)+ln(`M${q(lo(-28,2))}L0 -70L${q(lo(28,2))}`,R,8)+g(0,-70,.72,0,r(-32,0,64,84,W,8,`stroke="${O}" stroke-width="9"`)+r(-28,4,56,22,R)+el(0,46,13,13,c.hr))+p(`M${q(lo(-34,-8))}L${q(lo(0,30))}L${q(lo(-36,44))}L${q(lo(-52,4))}ZM${q(lo(34,-8))}L${q(lo(0,30))}L${q(lo(36,44))}L${q(lo(52,4))}Z`,W,7)+ln('M44 -60v40M-58 -18h26','#B57A14',5);
  else if(c.ap)t+=p(`M${q(lo(-30,30))}H30L62 30Q0 60 -62 30Z`,'#F0E2C8',7)+ln(`M${q(lo(-30,30))}L${q(lo(-34,0))}M${q(lo(30,30))}L${q(lo(34,0))}`,'#F0E2C8',10)+f('M-10 -50c-16 -22 -40 2 10 30c50 -28 26 -52 10 -30q-10 10 -20 0z',R,'transform="translate(0 20)"');
  else if(c.tie)t+=p(`M${q(lo(-30,-6))}L${q(lo(0,34))}L${q(lo(30,-6))}L${q(lo(36,36))}L${q(lo(0,46))}L${q(lo(-36,36))}Z`,W,7)+g(...lo(0,44),1,0,p('M-24 -12L0 0L24 -12V14L0 0L-24 14Z',R,6))+r(28,-90,40,24,W,4,`stroke="${O}" stroke-width="5"`);
  else t+=ln(`M${q(lo(-34,4))}Q${q(lo(0,34))} ${q(lo(34,4))}`,O,6)+(k=='friend'?ln('M-70 -40Q0 -20 70 -40',CR,16):'')}
 const ha=P.lean*.4+P.tilt,hc=[ne[0]+Math.sin(ha*rd)*150,ne[1]-Math.cos(ha*rd)*150],hd=g(hc[0],hc[1],P.hs||1.06,ha,head(k,e,{turn:P.turn,nod:P.nod,back:P.back,top:P.top,sway:P.sway}));
 const aL=arm(SL,A,P.HL,P.wL,-1),aR=arm(SR,B,P.HR,P.wR,1),b=P.bk||'';
 return legs+(b.includes('L')?aL:'')+(b.includes('R')?aR:'')+t+(P.under?(b.includes('L')?'':aL)+(b.includes('R')?'':aR)+hd:hd+(b.includes('L')?'':aL)+(b.includes('R')?'':aR))+(P.hold||'')}
// place a character with a soft cast shadow
const put=(x,y,s,c,o={})=>(o.fl===0?'':el(x+20,y+238*s,130*s,24*s,'#2A140A',`opacity=".35" style="filter:blur(${9*s}px)"`))+`<g style="filter:drop-shadow(${-16*s}px ${12*s}px ${10*s}px rgba(45,20,8,.34))">${g(x,y,[s*(o.flip?-1:1),s],o.r||0,c)}</g>`;
const live=(x,y,s,c,rr=0)=>`<g style="filter:drop-shadow(-8px 8px 7px rgba(45,20,8,.35))">${g(x,y,s,rr,c)}</g>`;
