const EX={ // expression library
 neutral:{lu:.38,m:'flat'},smug:{lu:.42,ll:.12,arch:6,br:-20,bl:6,m:'smirk',py:-2},sarcastic:{lu:.4,la:.1,bl:-24,br:8,arch:8,m:'smirk',px:-12},annoyed:{lu:.5,la:.7,bi:14,bo:-8,m:'pout',vein:1,px:12},
 strain:{lu:.18,ll:.2,bi:-16,bo:10,m:'grit',sweat:3,ps:.7},dead:{lu:.58,m:'wavy',gloom:1,ps:.8,bi:-8,bo:6,blush:0},villain:{lu:.4,ll:.1,la:.9,bi:20,bo:-14,m:'smirk',glint:.0},shock:{lu:-.02,ps:.5,bi:-22,bo:-18,arch:10,m:'o',sweat:1},
 creepy:{eye:'arc',bi:-10,bo:-2,arch:8,m:'grin',blush:.6},scared:{lu:.02,ps:.55,bi:-26,bo:8,m:'wavy',sweat:2,wet:1},cry:{lu:.3,bi:-24,bo:12,m:'cry',tear:1,wet:1,ps:.9},brag:{eye:'arc',bi:-6,arch:10,m:'grin'}};
const Yc=1;
// each shot: ch, start pose, end pose, expr start/end
const ACT=[
 {ch:'ning',a:{hL:[-150,20],hR:[160,10],HL:'relax',HR:'relax'},b:{lean:-4,tilt:5,turn:.4,hL:[-104,-14],HL:'fist',wL:30,eL:1,hR:[40,-168],HR:'thumb',flR:-1,wR:0,eR:-1,shR:10,lan:6},ea:EX.neutral,eb:EX.smug},
 {ch:'ning',a:{lean:-46,tilt:14,hL:[-330,60],hR:[60,-150],HR:'fist',eR:1,fL:[330,40],fR:[350,74],kL:-1,kR:-1,ftL:-70,ftR:-60},b:{lean:-34,tilt:16,turn:1,hL:[-300,40],HL:'relax',eL:1,hR:[96,-196],HR:'fist',eR:1,fL:[318,60],fR:[352,84],kL:-1,kR:-1,ftL:-70,ftR:-60},ea:{eye:'shut',m:'smile'},eb:{...EX.neutral,lu:.5,px:16,py:2,bl:-16,m:'frown'}},
 {ch:'ning',a:{tilt:0},b:{tilt:-9,turn:-.5},ea:EX.neutral,eb:EX.sarcastic},
 {ch:'ning',a:{hL:[-90,-330],hR:[90,-330],HL:'open',HR:'open',eL:-1,eR:1},b:{lean:3,nod:.6,shL:26,shR:26,hL:[-150,-440],hR:[165,-436],HL:'open',HR:'open',wL:8,wR:-8,eL:-1,eR:1,fL:[-130,268],fR:[130,268],kL:1,kR:-1},ea:EX.shock,eb:EX.strain},
 {ch:'ning',a:{hR:[190,-300],HR:'open'},b:{hR:[176,-420],HR:'thumb',eR:-1,wR:6},ea:EX.strain,eb:EX.dead},
 {ch:'ning',a:{hL:[-120,20],hR:[120,20]},b:{lean:6,tilt:7,turn:.6,shL:-10,shR:22,hL:[-70,30],HL:'fist',hR:[96,24],HR:'fist'},ea:EX.neutral,eb:EX.annoyed},
 {ch:'ning',a:{lean:0,hL:[-190,10],hR:[190,10]},b:{lean:-3,tilt:-6,turn:.3,nod:.5,shL:8,hL:[-176,-34],HL:'relax',wL:-30,eL:1,hR:[150,-14],HR:'relax',eR:-1,wR:-24,noleg:1},ea:EX.neutral,eb:EX.villain},
 {ch:'boss',a:{hL:[-150,0],hR:[150,0]},b:{lean:4,tilt:12,nod:1,shL:20,shR:20,hL:[-60,-40],HL:'relax',eL:1,wL:-10,hR:[70,-36],HR:'relax',eR:-1,wR:10,fL:[-92,367],fR:[92,367],kL:-1,kR:1},ea:EX.shock,eb:EX.cry},
 {ch:'nong',a:{hL:[-120,0],hR:[120,0]},b:{lean:-3,tilt:-8,nod:.8,shL:24,shR:24,hL:[-92,-84],HL:'fist',eL:1,hR:[92,-84],HR:'fist',eR:-1,wL:0,wR:0,fL:[-66,371],fR:[66,371],kL:-1,kR:1,ftL:14,ftR:-14,hair:4},ea:EX.neutral,eb:EX.scared},
 {ch:'ning',a:{hL:[-150,0],hR:[150,0]},b:{lean:7,tilt:9,turn:.7,hL:[-104,-6],HL:'fist',wL:30,hR:[232,-190],HR:'relax',eR:1,wR:55},ea:EX.neutral,eb:{...EX.creepy,bossHair:1,stache:1,tie:1}}];
const F=(i,u=1,over={})=>{const A=ACT[i];return fig(A.ch,{...mixP(A.a,A.b,u),...over},u>.5?A.eb:A.ea)};
const at=(x,y,s,c,r=0)=>g(x,y,s,r,c);
const sky=(a,b)=>{const id='k'+(++UID);return`<linearGradient id=${id} x2=0 y2=1><stop stop-color="${a}"/><stop offset=1 stop-color="${b}"/></linearGradient><rect width=1080 height=1920 fill="url(#${id})"/>`};
const folder=(x,y,w,c,r=0,t='')=>g(x,y,1,r,`<path d="M${-w/2} -34 h${w*.3} l14 -16 h${w*.22} l14 16 H${w/2} V34 H${-w/2}Z" fill="${c}" ${S} stroke-width=7 /><rect x=${-w/2+18} y=-20 width=${w-36} height=12 fill="#fff"/>${t?`<rect x=${-w*.16} y=-6 width=${w*.32} height=34 rx=5 fill="#fff" stroke="${N}" stroke-width=4 /><text y=20 font-size=26 text-anchor=middle fill="${R}">${t}</text>`:''}`);
const FC=[Y,R,'#6FB59B','#E9C79A','#7C95C9',C];
const box=`<path d="M-150 -70H150V110H-150Z" fill="#C98B5B" ${S}/><path d="M-150 -70L-190 -110M150 -70L190 -110" ${S}/>`;
const SC=[
()=>{ // 1 award
 let o=B(2,R2(0,0,1080,1920,'#7E2F3A')+[...Array(10)].map((_,i)=>`<path d="M${i*120} 0 Q${i*120+30} 900 ${i*120-10} 1920 H${i*120+70} Q${i*120+100} 900 ${i*120+60} 0Z" fill="#9C3E48"/>`).join('')+`<path d="M0 0H1080V120Q945 240 810 120Q675 240 540 120Q405 240 270 120Q135 240 0 120Z" fill="${Y}" ${S}/>`);
 o+=`<path d="M540 -200 L120 1920H960Z" fill="#FFF3C4" opacity=".3"/>`;
 o+=[...Array(46)].map((_,i)=>`<rect x="${rnd()*1080}" y="${rnd()*1800}" width=22 height=12 fill="${[Y,R,MT,C][i%4]}" transform="rotate(${rnd()*180} ${rnd()*1080} 900)"/>`).join('');
 const f=F(0);o+=at(540,1370,1.45,f.body+`<path d="M-92 -200l20 80M-48 -200l-18 80" stroke="${R}" stroke-width=16 /><circle cx=-68 cy=-82 r=42 fill="#DCE3EA" ${S}/><circle cx=-68 cy=-82 r=33 fill=none stroke="${N}" stroke-width=6 stroke-dasharray="8 7"/><text x=-68 y=-70 font-size=34 text-anchor=middle fill="${N}">ดี</text>`+f.aR);
 return o+B(3,g(120,1860,1,0,`<circle r=170 fill="${N}"/>`)+g(480,1960,1,0,`<circle r=170 fill="#33406E"/>`)+g(900,1880,1,0,`<circle r=180 fill="${N}"/>`))+VG+T(540,235,70,'3 สัญญาณ',C,N,24)+T(540,350,92,'หัวหน้าไว้ใจมึงมาก',Y,N,28)},
()=>{ // 2 beach
 let o=sky('#7CC9EA','#D6F1F3')+`<circle cx=860 cy=250 r=90 fill="#FFF3C4"/>`+B(1,`<ellipse cx=250 cy=330 rx=210 ry=46 fill="#fff"/><path d="M0 640 Q160 560 340 640Z" fill="#7FB6A0"/>`)+R2(0,640,1080,660,'#3FA9C6')+[...Array(9)].map((_,i)=>`<path d="M${(i*173)%900} ${690+i*48}q40 -18 80 0t80 0" stroke="#8ED6E4" stroke-width=9 fill=none />`).join('');
 const bs=fig('boss',{hL:[-300,-330],hR:[290,-390],HL:'fist',HR:'open',eL:-1,eR:1,noleg:1},EX.brag);
 o+=at(700,1000,.86,`<path d="M-46 -590 Q14 -730 84 -736 Q48 -660 80 -570Z" fill="#6B7C93" ${S}/>`+bs.body+`<path d="M-440 -500H-190L-180 -350H-450Z" fill="#DCE3EA" ${S}/><path d="M-424 -484H-206L-198 -366H-432Z" fill="#fff" ${S} stroke-width=6 /><text x=-315 y=-406 font-size=54 text-anchor=middle fill="${R}">ด่วน!!</text>`);
 o+=`<path d="M430 1040 Q470 900 510 980 Q560 870 610 970 Q700 860 770 970 Q850 870 890 980 Q950 910 980 1040 Q700 1130 430 1040Z" fill="#fff" ${S}/><path d="M430 1040Q700 1130 980 1040V1130H430Z" fill="#3FA9C6"/><ellipse cx=705 cy=1080 rx=330 ry=36 fill=none stroke="#fff" stroke-width=12 />`;
 o+=[[380,960],[1030,950],[420,1020],[995,1010]].map(([x,y])=>`<circle cx=${x} cy=${y} r=14 fill="#fff" ${S} stroke-width=6 />`).join('');
 o+=`<path d="M0 1290 Q270 1240 540 1290 T1080 1280 V1920H0Z" fill="#F3D9A4"/><path d="M0 1290 Q270 1240 540 1290 T1080 1280" stroke="#fff" stroke-width=20 fill=none />`;
 const f=F(1);o+=`<path d="M40 1240 L330 1600 H930" stroke="${N}" stroke-width=52 fill=none stroke-linecap=round stroke-linejoin=round /><path d="M40 1240 L330 1600 H930" stroke="${R}" stroke-width=34 fill=none stroke-linecap=round stroke-linejoin=round /><path d="M330 1610L280 1760M850 1610L890 1760" ${S} stroke-width=20 />`;
 o+=at(400,1530,1.02,f.body+g(108,-240,1,0,`<path d="M-58 -30 Q-58 58 0 60 Q58 58 58 -30Z" fill="#8A5A3A" ${S}/><ellipse cy=-30 rx=58 ry=17 fill="#fff" ${S}/><path d="M10 -36 L34 -104" stroke="${R}" stroke-width=11 />`)+f.aR);
 return o+B(3,g(60,40,1,0,[0,24,48,75].map(a=>`<path transform="rotate(${a})" d="M0 0 Q200 -90 430 40 Q200 20 0 40Z" fill="#3F7F5E"/>`).join('')))+VG},
()=>{ // 3 ecu
 let o=B(3,sky('#7CC9EA','#3FA9C6')+R2(0,1200,1080,720,'#F3D9A4'))+B(4,`<circle cx=200 cy=400 r=120 fill="#fff" opacity=".6"/><circle cx=900 cy=900 r=90 fill="#fff" opacity=".5"/>`);
 o+=g(540,930,2.75,-8,headX('ning',{...EX.sarcastic},-.5,0));
 const d=(x,y,s)=>g(x,y,s,0,`<path d="M0 -50 C30 0 34 40 0 44 C-34 40 -30 0 0 -50Z" fill="#9ADCF5" stroke="#5AAFD6" stroke-width=7 /><path d="M-12 14q0 14 10 16" stroke="#fff" stroke-width=7 fill=none stroke-linecap=round />`);
 return o+d(330,1215,1.2)+d(760,1090,.9)+d(250,1520,1.5)+d(700,300,.8)+VG+T(540,1740,88,'คิดถึงกูขนาดนั้นเลย?',C,N,28,'textLength="960" lengthAdjust="spacingAndGlyphs"')},
()=>{ // 4 space tower
 let o=sky('#0E1433','#8CCBE8')+[...Array(60)].map(()=>`<circle cx="${rnd()*1080}" cy="${rnd()*700}" r="${2+rnd()*5}" fill="#fff" opacity="${.4+rnd()*.6}"/>`).join('')+g(230,260,1,0,`<circle r=100 fill="${Y}" ${S}/><path d="M-160 30 Q0 90 160 -30" fill=none stroke="${C}" stroke-width=20 />`)+g(860,420,.8,-14,`<path d="M-60 -20H60V20H-60Z" fill="#DCE3EA" ${S}/><rect x=-190 y=-34 width=120 height=68 fill="#7C95C9" ${S}/><rect x=70 y=-34 width=120 height=68 fill="#7C95C9" ${S}/>`);
 o+=B(2,`<ellipse cx=160 cy=930 rx=300 ry=90 fill="#fff" opacity=".9"/><ellipse cx=960 cy=820 rx=280 ry=80 fill="#fff" opacity=".85"/>`);
 let y=985,s=1;for(let i=0;i<30&&y>-60;i++){s=lp(.38,1,cl((y+50)/1035));o+=folder(560+Math.sin(i*.55)*34*s+(985-y)*.03,y,430*s,FC[i%6],Math.sin(i*2.3)*5,i%4==1?['ของพี่เอ','ด่วน','ฝากหน่อย','แก้ v.9'][(i>>2)%4]:'');y-=66*s}
 o+=B(1,`<path d="M0 1640H1080V1920H0Z" fill="${MD}"/>`)+`<ellipse cx=540 cy=1770 rx=330 ry=36 fill="${N}" opacity=".3"/>`;
 const f=F(3);o+=at(540,1500,.86,f.body)+[[300,1330,-30],[790,1330,30],[270,1450,-60],[820,1450,60]].map(([x,y,r])=>g(x,y,1,r,`<path d="M0 0V-46" stroke="#fff" stroke-width=12 stroke-linecap=round />`)).join('');
 return o+B(2,`<ellipse cx=80 cy=1130 rx=240 ry=70 fill="#fff"/><ellipse cx=1040 cy=1190 rx=230 ry=66 fill="#fff"/>`)+B(3,folder(60,1830,460,R,-24)+folder(1040,1860,460,Y,20))+VG},
()=>{ // 5 buried
 RS=99;let o=B(3,deep());const pile=(y0,y1,n)=>{let q='';for(let i=0;i<n;i++)q+=folder(rnd()*1080,lp(y0,y1,i/n),360+rnd()*120,FC[Math.floor(rnd()*6)],rnd()*70-35);return q};
 o+=pile(900,1100,14);
 const f=F(4);o+=at(640,1290,1.35,f.aR)+folder(800,985,400,R,-16)+folder(700,1040,380,'#6FB59B',12)+pile(1040,1200,9);
 o+=g(400,1230,1.05,-14,headX('ning',EX.dead,0,.5));
 o+=folder(330,1010,470,Y,-10,'ฝากหน่อย')+pile(1430,1900,34)+folder(420,1470,520,'#7C95C9',4,'งานคนอื่น');
 o+=[[150,560,-20],[930,470,24]].map(([x,y,r])=>g(x,y,1,r,`<rect x=-80 y=-105 width=160 height=210 fill="#fff" ${S}/><path d="M-50 -60h100M-50 -20h100M-50 20h60" stroke="${MD}" stroke-width=12 />`)).join('');
 return o+B(3,folder(60,1880,560,R,-18)+folder(1030,1890,560,Y,16))+VG},
()=>{ // 6 pat
 let o=B(3,deep())+B(2,beam);
 const n=F(5),b=fig('boss',{lean:7,tilt:6,turn:.5,hL:[-190,20],HL:'fist',wL:40,hR:[250,-180],HR:'relax',eR:1,wR:55},EX.brag);
 o+=at(290,1500,1.28,b.legs+b.aL+b.t+b.hd)+at(815,1560,1.16,n.body)+at(290,1500,1.28,b.aR);
 o+=g(420,1075,.55,0,`<path d="M0 -80 Q8 -8 80 0 Q8 8 0 80 Q-8 8 -80 0 Q-8 -8 0 -80Z" fill="#fff" ${S} stroke-width=6 />`);
 o+=[[575,1200,-50],[610,1160,-20]].map(([x,y,r])=>g(x,y,1,r,`<path d="M0 -60V-104" stroke="${C}" stroke-width=13 stroke-linecap=round />`)).join('');
 o+=g(520,430,1,0,`<path d="M-440 -150 H440 Q480 -150 480 -110 V70 Q480 110 440 110 H-120 L-190 220 L-210 110 H-440 Q-480 110 -480 70 V-110 Q-480 -150 -440 -150Z" fill="#fff" ${S}/><text y=-40 font-size=66 text-anchor=middle fill="${N}">ทำเหมือนเป็น</text><text y=60 font-size=88 text-anchor=middle fill="${R}">บริษัทตัวเองเลย</text>`);
 return o+B(3,plant(1010,1980,2.4))+VG},
()=>{ // 7 villain
 let o=B(3,sky('#141A38','#33406E')+[...Array(9)].map((_,i)=>`<rect x=${i*125-20} y=${640+(i*97)%300} width=110 height=900 fill="#0E1430"/>`).join('')+[...Array(50)].map(()=>`<rect x="${rnd()*1080}" y="${760+rnd()*560}" width=16 height=22 fill="${Y}" opacity="${.4+rnd()*.6}"/>`).join('')+[0,1,2,3].map(i=>`<path d="M${i*340+20} 0V1500" stroke="#0A0E22" stroke-width=26 />`).join(''));
 o+=`<path d="M190 1560 V620 Q200 400 540 390 Q880 400 890 620 V1560Z" fill="#3A1D24" ${S}/><path d="M250 1560 V650 Q260 460 540 450 Q820 460 830 650 V1560Z" fill="#54303A" ${S}/>`+[[380,620],[700,620],[300,860],[780,860],[380,1100],[700,1100]].map(([x,y])=>`<circle cx=${x} cy=${y} r=15 fill="#3A1D24"/>`).join('');
 const f=F(6);o+=at(540,1500,1.42,f.body);
 o+=`<path d="M0 1550H1080V1920H0Z" fill="#2A1519"/><path d="M0 1550H1080" ${S}/>`;
 o+=g(770,1500,1.15,0,`<path d="M-120 70 C-140 -40 -60 -80 10 -70 C90 -80 130 -20 120 70Z" fill="#F4F1EA" ${S}/><path d="M112 40 q80 -10 60 -90" fill=none stroke="${N}" stroke-width=36 stroke-linecap=round /><path d="M112 40 q80 -10 60 -90" fill=none stroke="#F4F1EA" stroke-width=20 stroke-linecap=round /><path d="M-150 -50 L-144 -122 L-104 -94 H-60 L-20 -122 L-14 -50 Q-20 14 -82 14 Q-144 14 -150 -50Z" fill="#F4F1EA" ${S}/><path d="M-120 -48q12 12 24 0M-68 -48q12 12 24 0" ${S} stroke-width=7 fill=none /><path d="M-92 -24h20l-10 10z" fill="${R}"/>`)+at(540,1500,1.42,f.aR);
 o+=`<path d="M0 1920 L540 900 L1080 1920Z" fill="#FF8A5C" opacity=".16"/>`+g(230,1590,1,0,`<rect x=-150 y=-46 width=300 height=92 rx=8 fill="${Y}" ${S}/><text y=16 font-size=48 text-anchor=middle fill="${N}">ประธานนิ่ง</text>`);
 return o+B(3,g(930,1860,1.4,0,`<rect x=-90 y=-160 width=180 height=260 rx=20 fill="#111a30"/>`))+VG+VG},
()=>{ // 8 rain
 let o=B(2,sky('#4E5B7C','#8792AE')+R2(140,0,800,1330,'#5F6E93')+[0,1,2,3].map(j=>[0,1,2,3].map(i=>R2(190+i*185,60+j*250,140,180,(i==2&&j==1)?'#FFE9A8':'#46547A',S)).join('')).join('')+R2(400,1060,280,270,'#2C3860',S));
 o+=B(1,g(630,440,.27,0,fig('ning',{hR:[190,-440],HR:'open',eR:-1,noleg:1},EX.brag).body));
 o+=R2(0,1330,1080,590,'#69748F')+`<ellipse cx=540 cy=1730 rx=400 ry=70 fill="#8E9BB8"/><ellipse cx=540 cy=1730 rx=280 ry=44 fill="#A6B2CB"/>`;
 const f=F(7);o+=at(540,1270,1.12,f.legs+f.t+f.hd)+g(545,1200,1.12,4,`<path d="M-90 -80 l10 -90 h50 l6 90z" fill="${MT}" ${S}/>`+g(60,-90,.55,0,plant(0,0,1))+box+`<text x=2 y=-14 font-size=36 text-anchor=middle fill="${N}">ของกู</text>`)+at(540,1270,1.12,f.aL+f.aR);
 o+=[...Array(70)].map(()=>{const x=rnd()*1150,y=rnd()*1850,l=50+rnd()*60;return`<path d="M${x} ${y}l${-l*.25} ${l}" stroke="#D6E4F5" stroke-width="${3+rnd()*4}" opacity="${.35+rnd()*.5}" stroke-linecap="round"/>`}).join('')+[[260,1690],[830,1700],[420,1800],[700,1790]].map(([x,y])=>`<path d="M${x-26} ${y}q-6 -30 -18 -36M${x+26} ${y}q6 -30 18 -36M${x} ${y-4}v-34" stroke="#fff" stroke-width=7 stroke-linecap=round fill=none />`).join('');
 return o+B(3,[...Array(9)].map(()=>{const x=rnd()*1100,y=rnd()*1700;return`<path d="M${x} ${y}l-50 200" stroke="#fff" stroke-width=16 opacity=".5"/>`}).join(''))+VG},
()=>{ // 9 ots nong
 let o=B(2,sky('#33406E','#54639A')+R2(330,420,420,1000,'#1F2A47')+R2(360,450,360,970,'#FFE9A8')+R2(0,1420,1080,500,'#2A3558'))+`<path d="M360 1420 L720 1420 L960 1920 H120Z" fill="#FFE9A8" opacity=".25"/>`;
 const f=F(8);o+=`<ellipse cx=570 cy=1628 rx=190 ry=28 fill="${N}" opacity=".4"/>`+at(570,1210,1.02,f.legs+f.t+f.hd)+envl(572,1105,.8,-3,'v.1')+at(570,1210,1.02,f.aL+f.aR);
 o+=[[400,1060],[744,1060]].map(([x,y],i)=>`<path d="M${x} ${y}q${i?14:-14} 14 0 28t0 28" stroke="${C}" stroke-width=9 fill=none stroke-linecap=round />`).join('');
 return o+B(3,`<path d="M-60 1920 V1290 Q-40 1120 140 1110 Q330 1120 350 1290 V1920Z" fill="#3A1D24"/><path d="M-10 1330 C-40 900 330 900 310 1330 Q300 1400 260 1400 H40 Q0 1400 -10 1330Z" fill="${N}"/><path d="M-80 1920 Q-60 1500 150 1480 Q400 1500 420 1920Z" fill="${YD}"/>`)+B(3,`<path d="M0 1800H1080V1920H0Z" fill="#2A1519"/>`)+VG},
()=>{ // 10 mirror of 6
 let o=B(3,deep())+R2(0,0,1080,1920,'#F7B5B5','opacity=".25"')+B(2,beam);
 const n=F(9),k=fig('nong',{lean:6,tilt:8,turn:-.4,shL:20,shR:20,hL:[-60,20],HL:'fist',hR:[84,18],HR:'fist',fL:[-40,372],fR:[40,372]},EX.scared);
 o+=at(300,1500,1.28,n.legs+n.aL+n.t+n.hd)+at(815,1570,1.16,k.body)+at(300,1500,1.28,n.aR);
 o+=[[110,760,.9],[600,640,.7],[90,1010,.55],[930,800,.6]].map(([x,y,s])=>g(x,y,s,8,`<path d="M0 40 C-90 -20 -50 -80 0 -36 C50 -80 90 -20 0 40Z" fill="${R}" ${S}/>`)).join('');
 o+=g(520,430,1,0,`<path d="M-440 -150 H440 Q480 -150 480 -110 V70 Q480 110 440 110 H-120 L-190 220 L-210 110 H-440 Q-480 110 -480 70 V-110 Q-480 -150 -440 -150Z" fill="#fff" ${S}/><text y=-40 font-size=66 text-anchor=middle fill="${N}">เราอยู่กันแบบ</text><text y=60 font-size=88 text-anchor=middle fill="${R}">ครอบครัวนะคะ</text>`);
 return o+B(3,plant(1010,1980,2.4))+VG}];
const CAPS=[,['ข้อแรก วันอาทิตย์ แม่งก็ยังทัก',1810],,['งานคนอื่น ก็โยนมาให้มึง',1840],['เออ กูเก่งไง',300],,['ได้... กูจัดให้',250],['กูไล่แม่งออกเลย',200],['พี่... หนูลาออกนะ',260]];
function shot(i){RS=7+i;const c=CAPS[i];let o=DEF+SC[i]();if(c)o+=`<g id=cp>${T(540,c[1],i==1||i==3?70:96,c[0],i==7?R:C,i==7?C:N,28)}</g>`;const e=document.getElementById('s');e.setAttribute('viewBox','0 0 1080 1920');e.innerHTML=o}
function thumb(i,u){const A=ACT[i],e=document.getElementById('s'),p=mixP(A.a,A.b,u);e.innerHTML=DEF+R2(-2000,-2000,5000,5000,'#EAF2EE')+`<g id=bx>${fig(A.ch,p,u>.5?A.eb:A.ea,'bones')}</g>`;const b=document.getElementById('bx').getBBox(),h=Math.max(b.height,b.width*1.3)*1.06,w=h/1.3;e.setAttribute('viewBox',`${b.x+b.width/2-w/2} ${b.y+b.height/2-h/2} ${w} ${h}`)}
