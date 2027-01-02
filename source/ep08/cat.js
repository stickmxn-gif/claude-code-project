// ===== cats: y is the ground line, about 400 units tall at scale 1
const CK={doc:{sk:'#98A3AE',sd:'#717D89',w:'#F6F0E2',st:'#5F6B77'},org:{sk:'#E8913A',sd:'#BF6C1E',w:'#FBE9CC',st:'#BD5E18'},blk:{sk:'#454052',sd:'#2C2836',w:'#8B8398',st:'#2A2632'},fat:{sk:'#EAD3AE',sd:'#C9AC7C',w:'#FFF8E8',st:'#C08A4E',fat:1},cal:{sk:'#F4EBDA',sd:'#D2C2A4',w:'#FFFDF4',st:'#C9782F',pt:1},q1:{sk:'#B7A48C',sd:'#96836D',w:'#D8C9B0',st:'#7D6B57'},q2:{sk:'#A39079',sd:'#85735E',w:'#CDBDA4',st:'#6D5C4A'}};
const catHead=(k,e,o={})=>{const c=CK[k],t=o.turn||0,X=t*26,n=(o.nod||0)*14,fk=o.ear||0;let a='';
 const ear=s=>g(s*84,-84,1,s*(16+fk*40+5*Math.max(0,sn(G*3.3+s+k.length*2))**12*2),sp('M-44 26L-6 -84Q2 -94 10 -84L46 30Z',c.pt&&s>0?c.st:c.sk,c.sd,-10,0)+f('M-20 14L0 -52L22 16Z','#E9A79A'));
 const hd='M-132 6C-146 -84 -84 -122 0 -122C84 -122 146 -84 132 6C124 86 72 112 0 112C-72 112 -124 86 -132 6Z';
 a+=ear(-1)+ear(1)+sp(hd,c.sk,c.sd,t<0?16:-16,-12);
 if(c.pt)a+=f('M18 -119C84 -118 140 -80 132 -4Q70 -14 40 -60Z',c.st)+f('M-132 0C-140 -60 -110 -96 -84 -108Q-84 -50 -132 0Z','#4A4350')+p(hd,'none');
 else a+=ln('M0 -112V-74M-32 -110L-26 -80M32 -110L26 -80M-126 18L-98 22M126 18L98 22M-122 46L-98 44M122 46L98 44',c.st,11);
 const ec={sk:c.sk,sd:c.sd},bw=(x,s)=>e.brow===0?'':ln(`M${x+s*24} ${-62+(e.bo||0)+(s<0?e.bl||0:e.br||0)}Q${x} ${-70+((e.bi||0)+(e.bo||0))/2+(s<0?e.bl||0:e.br||0)} ${x-s*22} ${-62+(e.bi||0)+(s<0?e.bl||0:e.br||0)}`,k=='blk'?'#171420':c.st,10);
 let F=g(0,-16,.94,0,eye(-56,e,-1,1,ec)+eye(56,e,1,1,ec))+bw(-54,-1)+bw(54,1);
 F+=el(-20,52,32,25,c.w)+el(20,52,32,25,c.w)+(e.mo!=null?g(0,0,1,0,mouth('talk',0,76,{mo:e.mo*.8})):g(0,68,.72,0,mouth(e.m=='flat'?'flat':e.m,0,6)))+p('M-13 30H13Q10 46 0 48Q-10 46 -13 30Z','#D9796F',6)+ln('M0 48V62',O,5);
 F+=[-1,1].map(s=>ln(`M${s*56} 50L${s*128} ${40+3*sn(G*4)}M${s*56} 62L${s*126} ${70+3*sn(G*4+1)}`,k=='blk'?'#D8D0E0':'#FFFDF4',5)).join('');
 if(o.gl)F+=[-56,56].map(x=>`<circle cx="${x}" cy="-6" r="50" fill="#fff" fill-opacity=".12" stroke="#1F1A26" stroke-width="9"/>`).join('')+ln('M-7 -10q7 -7 14 0',"#1F1A26",8);
 if(o.hp)F+=ln('M-128 -10C-136 -160 136 -160 128 -10','#B9412F',20)+p('M-150 -34h34v70h-34zM116 -34h34v70h-34z','#B9412F',8);
 if(e.tear)F+=[-1,1].map(s=>[0,1,2].map(i=>{const q=(G*1.7+i/3)%1;return el(s*(66+q*90*e.tear),30+q*q*190-50*sn(q*3.1)*e.tear,11,14,'#9FD3E6',`opacity="${1-q*.6}" stroke="${O}" stroke-width="4"`)}).join('')).join('');
 if(e.vein)F+=g(100,-96,1,0,ln('M-20 -6q14 0 14 -14M6 -20q0 14 14 14M20 6q-14 0 -14 14M-6 20q0 -14 -14 -14',R,8));
 return a+g(X,n,1,0,F)};
const paw=(c,a=0,cl0=0)=>g(0,0,1,a,(cl0?[-14,0,14].map(x=>p(`M${x-5} -30L${x} -58L${x+5} -30Z`,'#F6F0E2',5)).join(''):'')+p('M-30 6C-34 -36 34 -36 30 6C28 30 -28 30 -30 6Z',c.w,8)+ln('M-10 -22v16M10 -22v16',O,5));
function cat(k,P={},e={}){if(typeof e=='string')e=EX[e];e={...e};const c=CK[k],W0=c.fat?1.42:1,h=(P.id||0)*1.7+k.length*2.1+k.charCodeAt(0);const br=2.5*sn(G*2.6+h),b=(G*.8+h*.37)%2.9;if(!e.nb&&b<.17&&e.lu!=null)e.lu+=(1.02-e.lu)*(1-Math.abs(b-.085)/.085);
 const wk=P.w,ph=wk!=null?wk:0,bob=wk!=null?-9*Math.abs(sn(ph)):0,tl=sn(G*2.1+h)*26*(P.tw??1),H=P.lean||0;
 const tail=wk!=null?`M50 -70C120 -120 ${120+tl} -240 ${86+tl} -330`:`M70 -26C190 10 ${236+tl*.3} -40 ${206+tl} ${-120-tl*.4}`;
 const body=wk!=null?`M-62 ${-212+br}C${-96*W0} -150 ${-94*W0} -60 -66 -48H66C${94*W0} -60 ${96*W0} -150 62 ${-212+br}Z`:`M-62 ${-212+br}C${-104*W0} -140 ${-150*W0} -10 ${-104*W0} 2H${104*W0}C${150*W0} -10 ${104*W0} -140 62 ${-212+br}Z`;
 const leg=(s,T)=>{const a=[s*40,-160+br],m=T?[(a[0]+T[0])/2+s*26,(a[1]+T[1])/2+34]:null,d=T?`M${q(a)}Q${q(m)} ${q(T)}`:`M${s*36} -130V-16`;const an=T?Math.atan2(T[1]-m[1],T[0]-m[0])/rd+90:0;return ln(d,O,54)+ln(d,c.sk,39)+(T?g(T[0],T[1],1.02,P['a'+(s<0?'L':'R')]??an,paw(c,0,P.claw&&s>0)):g(s*36,-14,1.05,0,paw(c)))};
 const wl=s=>{const u=Math.max(0,s*sn(ph))*34;const d=`M${s*40} -110V${-20-u}`;return ln(d,O,54)+ln(d,c.sk,39)+g(s*40,-16-u,1.05,0,paw(c))};
 const ld=s=>wk!=null&&!P['p'+(s<0?'L':'R')]?wl(s):leg(s,P['p'+(s<0?'L':'R')]);
 const hd=g((P.hx||0)+H*3,-272+br*1.4+(P.hy||0),1,(P.tilt||0)+1.2*sn(G*1.7+h)+H*.4,P.back?sp('M-132 6C-146 -84 -84 -122 0 -122C84 -122 146 -84 132 6C124 86 72 112 0 112C-72 112 -124 86 -132 6Z',c.sk,c.sd,14,-10)+[-1,1].map(s=>p(`M${s*50} -104L${s*88} -176L${s*122} -60Z`,c.sk)).join('')+ln('M-40 -106V-50M0 -112V-50M40 -106V-50',c.st,11):catHead(k,e,P));
 const up=s=>{const T=P['p'+(s<0?'L':'R')];return T&&(T[1]<-130||P.fr)};
 return g(0,bob,1,0,ln(tail,O,46)+ln(tail,c.sk,31)+sp(body,c.sk,c.sd,-16,-8)+(P.back?ln('M-50 -150H50M-64 -100H64M-70 -54H70',c.st,12):f(`M-34 ${-196+br}Q${-60*W0} -60 0 -36Q${60*W0} -60 34 ${-196+br}Z`,c.w))+(P.back?'':(up(-1)?'':ld(-1))+(up(1)?'':ld(1)))+hd+(P.hold||'')+(P.back?'':(up(-1)?ld(-1):'')+(up(1)?ld(1):''))+(P.top||''))}
const CT=(k,x,y,s,P={},e={},o={})=>{const q=P.sq||1,Y=y+(P.dy||0);return(o.fl===0?'':el(x+14*s,y+8*s,170*s*(CK[k].fat?1.3:1),26*s,'#2A140A',`opacity=".38" style="filter:blur(${9*s}px)"`))+`<g style="filter:drop-shadow(${-14*s}px ${10*s}px ${9*s}px rgba(45,20,8,.34))">${g(x+(P.dx||0),Y,[s/Math.sqrt(q)*(o.flip?-1:1),s*q],0,cat(k,P,e))}</g>`};
const ctAt=(k,X,Z,sz,P,e,Yg=1.6)=>{const z=Z-CZ;if(z<.75)return'';const[x,y]=pj(X,Yg,Z);return CT(k,x,y,sz*2.1/z,P,e)};
// ===== props
const BIG=(c,x,y,s,rr,cl0)=>live(x,y,s,ln('M0 900V0',O,232)+ln('M0 900V0',c.sk,206)+ln('M-100 330H-40M-100 430H-30M40 330H100M30 430H100',c.st,26)+(cl0?[-76,-26,26,76].map(u=>p(`M${u-15} -96Q${u+4} -150 ${u+2} -176Q${u+26} -140 ${u+17} -92Z`,'#F6F0E2',8)).join(''):'')+p('M-146 30C-166 -130 -96 -150 -66 -120C-50 -150 50 -150 66 -120C96 -150 166 -130 146 30C136 110 -136 110 -146 30Z',c.w,12)+ln('M-66 -118V-44M0 -128V-50M66 -118V-44',O,9),rr);
const BIN=(x,y,s,rr=0,lid=0)=>live(x,y,s,g(0,-330,1,lid,p('M-166 0Q0 -76 166 0V26H-166Z','#6F8894')+p('M-34 -44q34 -34 68 0','none',12))+sp('M-146 -304H146L122 0H-122Z','#5E7886','#435965',-20,-10)+ln('M-78 -268L-66 -36M0 -268V-36M78 -268L66 -36','#435965',12)+g(0,-150,1,-4,p('M-62 -42H62V42H-62Z','#E9D8A8',7)+tx(0,20,54,'ขยะ',O)),rr);
const CRT=(x,y,s=1)=>live(x,y,s,sp('M-130 0H130V170H-130Z','#B98552','#8E6038',-16,-10)+ln('M-130 56H130M-130 112H130M-60 0V170M60 0V170','#7A4E2E',7)+p('M-130 0H130V170H-130Z','none'));
const BOWL=(x,y,s,full=1)=>live(x,y,s,(full?f('M-70 -46Q0 -96 70 -46Z','#8E5636')+[[-34,-62],[0,-74],[32,-60]].map(([a,b])=>el(a,b,14,11,'#B9774C')).join(''):'')+p('M-96 -50H96L70 24H-70Z','#C4553F')+f('M-18 -26q18 -14 36 0q-4 20 -18 22q-14 -2 -18 -22z','#F6EAD0'));
const BILL=(x,y,s,rr,c,h=520)=>live(x,y,s,sp(`M-250 -${h}H250V${h}L210 ${h-34}L170 ${h}L130 ${h-34}L90 ${h}L50 ${h-34}L10 ${h}L-30 ${h-34}L-70 ${h}L-110 ${h-34}L-150 ${h}L-190 ${h-34}L-250 ${h}Z`,W,'#E6D8BC',-18,-12)+c,rr);
const pawI=(x,y,s,c)=>el(x,y+14*s,26*s,20*s,c)+[-26,-9,9,26].map((u,i)=>el(x+u*s,y-(i%3?20:8)*s,8*s,10*s,c)).join('');
const WATCH=(x,y,s,m)=>live(x,y,s,p('M-34 -260h68v70h-68z','#C98B3E')+`<circle r="196" fill="#E0B22E" stroke="${O}" stroke-width="12"/><circle r="158" fill="${W}" stroke="${O}" stroke-width="8"/>`+[...Array(12)].map((_,i)=>ln(`M${Math.sin(i*30*rd)*128} ${-Math.cos(i*30*rd)*128}L${Math.sin(i*30*rd)*144} ${-Math.cos(i*30*rd)*144}`,O,8)).join('')+ln(`M0 0L${Math.sin(m)*112} ${-Math.cos(m)*112}`,R,12)+el(0,0,14,14,O));
const CLIP=(x,y,s,rr,face)=>live(x,y,s,sp('M-190 -240H190V250H-190Z','#B98552','#8E6038',-16,-12)+p('M-164 -206H164V222H-164Z',W,7)+p('M-60 -262h120v50h-120z','#8C95A0',8)+face,rr);
const TISS=(t,n=12)=>[...Array(n)].map((_,i)=>{const q0=(t*.5+rn(i))%1;return g(rn(i+2)*1080+40*sn(G*2+i),1900-q0*1900,.7+.5*rn(i+5),G*90*(rn(i)-.5)+i*40,p('M-50 -30Q-10 -50 46 -34Q36 0 50 34Q0 24 -44 38Q-36 4 -50 -30Z',W,6))}).join('');
// ===== sets
const SOI=(o={})=>{const nt=o.night;let s=wall(nt?'#8E7F86':'#D9B78C',nt?'#75697A':'#BF9667',1300)+f('M-600 1300H1680V2100H-600Z',nt?'#6E6670':'#9C8B78')+ln('M-600 1306H1680','#5C4A40',14);
 for(const[x,y,w]of[[-30,980,4],[690,420,4],[250,300,3],[880,1120,3]])for(let j=0;j<4;j++)for(let i=0;i<w;i++)if((i*3+j*5+x)%4)s+=r(x+i*76+(j%2)*34,y+j*40,68,32,['#B5674A','#A65A40','#C27A58'][(i+j)%3],3,'opacity=".8"');
 s+=win(730,560,210,250,{cur:'#4E7FA4',night:nt})+f('M-60 430H430L470 540H-100Z','#6F8894')+[...Array(13)].map((_,i)=>ln(`M${-50+i*38} 432L${-84+i*42} 538`,'#567080',6)).join('');
 s+=r(40,560,300,540,'#7A5238',6)+r(66,590,248,510,'#93643F',4)+ln('M190 590V1100M66 840H314','#6B452C',7)+el(280,850,12,12,'#E8C27A');
 s+=ln(`M-100 200Q400 ${300+6*sn(G*1.3)} 1180 180M-100 240Q480 ${370+8*sn(G*1.1)} 1180 226`,'#4A3B38',7);
 s+=[[560,'#C4553F'],[640,'#E9DDC0'],[470,'#4E7FA4']].map(([x,c],i)=>`<g transform="rotate(${4*sn(G*1.8+i)} ${x} 292)">${f(`M${x-34} 290H${x+34}L${x+28} 400H${x-28}Z`,c)}</g>`).join('');
 s+=ln('M560 1310H1180M-80 1420H300M420 1560H900M60 1700H520M760 1800H1200',nt?'#5C5460':'#877663',6)+pot(985,1310,.9,{g:.8});
 if(o.leak)s+=glow(o.bx||540,1150,250,'#FFC46A',o.leak*(.8+.12*sn(G*5)),50);
 return s};
const ARCH='M350 1306V1010Q350 830 540 830Q730 830 730 1010V1306Z';
const CLIN=(o={})=>{let s=wall('#D8935A','#B5693E',1330,'#4F7A72','#416860')+boards(1330,'#8E5A3A','#754729');
 s+=[[170,420,170,210],[380,360,150,190],[560,440,190,150]].map(([x,y,w,h],i)=>r(x-w/2-14,y-h/2-14,w+28,h+28,'#7A4E2E',5)+r(x-w/2,y-h/2,w,h,'#F4E6C4',3)+ln(`M${x-w/2+24} ${y-h/2+30}H${x+w/2-24}M${x-w/2+34} ${y-h/2+54}H${x+w/2-34}`,'#B99C6E',6)+pawI(x,y+h*.16,.9,'#C4553F')).join('');
 s+=r(740,330,420,24,'#7A4E2E',4)+r(740,520,420,24,'#7A4E2E',4)+[0,1,2,3,4,5].map(i=>r(760+i*52,330-90-(i*37)%34,40,90+(i*37)%34,['#4E7FA4','#C4553F','#E0B22E','#8C62B8','#5E9E4C','#C98B3E'][i],3)+r(770+i*58,450,46,70,['#E0B22E','#D9743A','#4E7FA4'][i%3],8)+el(793+i*58,484,13,8,'#F6EAD0')).join('');
 s+=clock(880,690,70,o.h??5,20)+ln('M90 1400V840','#6B452C',14)+f('M10 860L50 700H130L170 860Z','#FFD98A')+el(90,1404,70,16,'#6B452C')+glow(90,850,330,'#FFCF7A',.5+.04*sn(G*7),70)+el(540,1560,620,130,'#A8473A')+el(540,1560,540,100,'#C9684F')+el(540,1560,430,74,'#A8473A')+pot(1010,1400,1.1,{g:.8});return s};
const COUCH=(x,y,s)=>live(x,y,s,sp('M-400 -290Q-400 -350 -340 -350H240Q400 -350 400 -250V-60H-400Z','#8E4B6E','#6C3552',-20,-12)+[-250,-90,70,230].map(u=>el(u,-250,11,11,'#6C3552')).join('')+sp('M-430 -170Q-430 -200 -400 -200H400Q440 -200 440 -160V0H-430Z','#A65C82','#7E3F60',-20,-14)+p('M-390 0h40v50h-40zM360 0h40v50h-40z','#6B452C'));
const CHAIR=(x,y,s)=>live(x,y,s,sp('M-150 -470Q-150 -540 -80 -540H80Q150 -540 150 -470V-60H-150Z','#3F7A6E','#2E5C52',-16,-10)+sp('M-210 -250Q-210 -290 -170 -290Q-130 -290 -130 -250V-130H130V-250Q130 -290 170 -290Q210 -290 210 -250V20H-210Z','#4F9083','#37695E',-16,-10)+p('M-180 20h36v54h-36zM144 20h36v54h-36z','#6B452C'));
const LANE=(o={})=>{const nt=o.night,s=lg(nt?[[0,'#232846'],[1,'#5A4A70']]:[[0,'#8FA9B8'],[1,'#F2C48E']]);let a=s[0]+r(-600,-400,2280,1500,s[1])+el(540,860,170,150,nt?'#8C7FA8':'#FFE0A8','opacity=".8"')+qd([[-900,HY],[1980,HY],[1980,2200],[-900,2200]],'#7C6A5C');const Zs=[30,21,15,10.6,7.4,5.1,3.5,2.3,1.35],C=nt?['#6A5560','#7A6A70','#58606E','#6E5A58','#5E5058']:['#C48A5E','#D6B07A','#8E9C98','#B8785A','#C9A27C'],m=CZ+.4;
 for(let i=0;i<8;i++)for(const d of[-1,1]){const z1=Zs[i],z0=Math.max(Zs[i+1],m);if(z1<=m)continue;const X=d*2.1,h=-(2.6+((i*5+(d>0?2:0))%4)*.6),c=C[(i*3+(d>0?1:0))%5];a+=qd([pj(X,h,z1),pj(X,h,z0),pj(X,1.6,z0),pj(X,1.6,z1)],c)+qd([pj(X,h,z1),pj(X,h,z0),pj(X,h+.16,z0),pj(X,h+.16,z1)],'#00000038');
  const Q=(u,v,y0,y1,c,x='')=>qd([pj(X,y0,z1+(z0-z1)*u),pj(X,y0,z1+(z0-z1)*v),pj(X,y1,z1+(z0-z1)*v),pj(X,y1,z1+(z0-z1)*u)],c,x);const lit=nt&&(i*3+d)%4==0;
  a+=Q(.12,.42,h+.5,h+1.3,lit?'#FFD98A':nt?'#4A4660':'#F3E0B4')+Q(.58,.88,h+.5,h+1.3,nt?'#3E3B54':'#E9D2A0')+Q(.2,.5,.1,1.6,['#7A4E2E','#4E6F84','#8C5A4A'][(i+(d>0?1:0))%3])+Q(.64,.9,.15,.75,lit?'#FFCF7A':nt?'#4A4660':'#DCC594')+qd([pj(X,-.25,z1),pj(X,-.25,z0),pj(X*.8,.05,z0),pj(X*.8,.05,z1)],['#C4553F','#E9DDC0','#4E7FA4','#6F8894'][(i+(d>0?1:0))%4])}
 a+=qd([pj(-1.7,1.6,30),pj(1.7,1.6,30),pj(1.7,1.6,m),pj(-1.7,1.6,m)],nt?'#5C5462':'#9A8A78')+qd([pj(-.1,1.6,30),pj(.1,1.6,30),pj(.1,1.6,m),pj(-.1,1.6,m)],nt?'#4C4654':'#7F7060');
 for(const z of[12,7.5,4.6])if(z>m+.4){const A=pj(-2.1,-2.3,z),B=pj(2.1,-2.1,z),k=PF/(z-CZ)/300;a+=ln(`M${q(A)}Q540 ${(A[1]+B[1])/2+60*k+6*sn(G*1.3+z)} ${q(B)}`,'#3E3434',5*k+1)+[-.5,0,.45].map((u,i)=>{const x=540+(u-CX)*900/(z-CZ)*1.5,y=(A[1]+B[1])/2+28*k;return`<g transform="rotate(${5*sn(G*1.9+i+z)} ${x} ${y})">${f(`M${x-40*k} ${y}H${x+40*k}L${x+34*k} ${y+120*k}H${x-34*k}Z`,['#C4553F','#F3E6C4','#4E7FA4'][(i+(z|0))%3])}</g>`}).join('')}
 for(const[z,d]of[[9,1],[6,-1],[3.9,1],[2.7,-1]])if(z>m+.6){const[x,y]=pj(d*1.72,1.6,z);a+=pot(x,y,PF/(z-CZ)/300,{g:nt?.4:.8})}
 if(nt)a+=glow(...pj(1.5,-1.2,5),140*3/(5-CZ),'#FFD98A',.5,40);return a};
const SITQ=(x,y,s,P={},e={})=>CRT(x,y+12*s,s*1.02)+CH('ning',x,y,s,{fL:[-50,154],fR:[50,154],hL:[-76,-6],hR:[76,-6],...P},e,{fl:0});
