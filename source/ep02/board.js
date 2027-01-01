const DEF=`<defs>${[4,9,18,34].map((b,i)=>`<filter id=b${i+1} x=-30% y=-30% width=160% height=160%><feGaussianBlur stdDeviation=${b} /></filter>`).join('')}
<radialGradient id=vg cy=.45 r=.8><stop offset=.55 stop-color="#101a30" stop-opacity=0 /><stop offset=1 stop-color="#101a30" stop-opacity=.55 /></radialGradient>
<linearGradient id=wall x2=1 y2=1><stop stop-color="#C6E0D4"/><stop offset=1 stop-color="#7FB0A0"/></linearGradient>
<linearGradient id=beam x2=.7 y2=1><stop stop-color="#FFF3C4" stop-opacity=.75 /><stop offset=1 stop-color="#FFF3C4" stop-opacity=0 /></linearGradient>
<linearGradient id=wood x2=0 y2=1><stop stop-color="#DFA673"/><stop offset=1 stop-color="#9A5F38"/></linearGradient>
<radialGradient id=glow><stop stop-color="#fff" stop-opacity=.95 /><stop offset=1 stop-color="#fff" stop-opacity=0 /></radialGradient>
<radialGradient id=gg><stop stop-color="#8CFFC0" stop-opacity=.8 /><stop offset=1 stop-color="#8CFFC0" stop-opacity=0 /></radialGradient>
<radialGradient id=fire><stop stop-color="#FFD25A" stop-opacity=.9 /><stop offset=1 stop-color="#EF5B3F" stop-opacity=0 /></radialGradient>
<linearGradient id=night x2=0 y2=1><stop stop-color="#1B2547"/><stop offset=1 stop-color="#33406E"/></linearGradient></defs>`;
const B=(n,c,e='')=>`<g filter="url(#b${n})" ${e}>${c}</g>`,R2=(x,y,w,h,f,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" ${e} />`;
const VG=`<rect width=1080 height=1920 fill="url(#vg)"/>`;
const rnd=(()=>{let s=7;return()=>(s=(s*16807)%2147483647)/2147483647})();
const plant=(x,y,s)=>g(x,y,s,0,`<g ${S}>${[-60,-35,-10,15,40,62].map((a,i)=>`<path transform="rotate(${a})" d="M0 0 C-34 -60 -30 -150 0 -${190+i%2*40} C30 -150 34 -60 0 0Z" fill="${i%2?'#5E9C7E':'#4A8468'}"/>`).join('')}<path d="M-60 -6H60L44 110H-44Z" fill="${C}"/></g>`);
const envl=(x,y,s,r,t='ใบลาออก')=>g(x,y,s,r,`<rect x=-150 y=-95 width=300 height=190 rx=10 fill="#fff" ${S}/><path d="M-150 -90 L0 20 L150 -90" fill="#F1EBDD" ${S}/><text y=72 font-size=46 text-anchor=middle fill="${R}">${t}</text>`);
const mug=(x,y,s,t='สู้ๆ')=>g(x,y,s,0,`<g ${S}><path d="M65 -40Q120 -40 120 0Q120 42 65 42" fill=none /><path d="M-65 -70H65V50Q65 78 38 78H-38Q-65 78 -65 50Z" fill="${C}"/></g><path d="M-52 -60 V48 Q-50 66 -34 66" stroke="#fff" stroke-width=10 fill=none /><text y=22 font-size=36 text-anchor=middle fill="${R}">${t}</text>`);
// deep office
function deep(){let o=R2(0,0,1080,1920,'url(#wall)');
 o+=`<path d="M0 0H1080L800 330H280Z" fill="#E6F0E6"/>`+[0,1,2].map(i=>`<path d="M${430-i*36} ${290-i*105} H${650+i*36} L${664+i*42} ${250-i*110} H${416-i*42}Z" fill="#fff"/>`).join('');
 o+=`<path d="M0 0L280 330V1130L0 1500Z" fill="#9CC9BA"/>`+[0,1].map(i=>`<path d="M${30+i*130} ${330+i*70} L${135+i*110} ${385+i*62} V${890-i*20} L${30+i*130} ${930-i*40}Z" fill="#F4FBEF" stroke="${N}" stroke-width=7 /><path d="M${50+i*130} ${650} l70 -30 v240 l-70 20z" fill="#8FBFC2"/>`).join('');
 o+=R2(280,330,520,800,'#B4D8CA')+`<path d="M800 330L1080 0V1500L800 1130Z" fill="#7CAE9E"/><path d="M280 1130H800L1080 1500V1920H0V1500Z" fill="#6D9A8E"/>`;
 o+=R2(330,480,190,190,C,`stroke="${N}" stroke-width=6`)+[0,1,2,3,4,5].map(i=>R2(350+i%3*52,505+Math.floor(i/3)*70,40,48,[Y,R,MT][i%3])).join('')+R2(600,560,150,570,'#5B7F86',`stroke="${N}" stroke-width=6`)+R2(618,590,114,200,'#D8EEF0');
 // far coworkers
 for(const [x,c,h] of [[380,'#6E86B8','#5A3B2E'],[530,'#C97B63','#25304A']])o+=`<path d="M${x-55} 1060 q0 -90 55 -90 q55 0 55 90z" fill="${c}" stroke="${N}" stroke-width=6 /><circle cx=${x} cy=925 r=42 fill="${SK}" stroke="${N}" stroke-width=6 /><path d="M${x-44} 925 q0 -52 44 -52 q44 0 44 52 q-44 -26 -88 0z" fill="${h}"/>`+R2(x-60,1000,120,80,'#DCE3EA',`stroke="${N}" stroke-width=6`);
 o+=R2(290,1060,320,30,'#C98B5B',`stroke="${N}" stroke-width=6`);
 o+=[[860,470,90],[960,420,90]].map(([x,y])=>`<path d="M${x} ${y} l80 -50 v26 l-80 46z" fill="${C}"/>`).join('')+plant(905,1210,1.1);
 return o}
const beam=`<path d="M0 260 L170 330 L820 1920 H0Z" fill="url(#beam)" opacity=.6 />`;
const dust=n=>[...Array(n)].map(()=>`<circle cx="${rnd()*1080}" cy="${rnd()*1500}" r="${3+rnd()*6}" fill="#fff" opacity="${.2+rnd()*.5}"/>`).join('');
const bokeh=(n,cs)=>[...Array(n)].map((_,i)=>`<circle cx="${rnd()*1080}" cy="${rnd()*1300}" r="${30+rnd()*70}" fill="${cs[i%cs.length]}" opacity="${.18+rnd()*.3}"/>`).join('');
const shade=`<path d="M640 1120 C850 1180 890 1300 890 1600 H740 C760 1400 740 1240 640 1120Z" fill="${YD}" opacity=.75 /><path d="M300 1330 q20 120 -10 260 M770 1360 q-16 110 0 230" stroke="${YD}" stroke-width=9 fill=none stroke-linecap=round /><path d="M465 1010H615V1050Q540 1090 465 1040Z" fill="#C98B6A" opacity=.6 />`;
const bust=(p={},hx=540,hy=812,r=0)=>`<g>${torso}${shade}</g>`+head(hx,hy,1.12,r,p);
const chair=`<rect x=290 y=960 width=500 height=640 rx=80 fill="${HL}" ${S}/><path d="M330 1010 q-6 200 0 400" stroke="#5C6D93" stroke-width=12 fill=none />`;
const desk=y=>R2(0,y,1080,1920-y,'url(#wood)')+`<path d="M0 ${y}H1080M0 ${y+36}H1080" ${S}/><path d="M60 ${y+90}q300 -20 600 6 M300 ${y+160}q300 24 700 0" stroke="#8A5230" stroke-width=6 fill=none opacity=.5 />`;
const hand=(x,y,s,r)=>g(x,y,s,r,`${[-36,-12,12,36].map(a=>limb(`M${a} -20 L${a*1.15} -78`,22,SK)).join('')}<rect x=-54 y=-44 width=108 height=100 rx=38 fill="${SK}" ${S}/>`);
const bossHead=(x,y,s,mad=0,r=0)=>g(x,y,s,r,`<path d="M-170 -30 C-180 -230 180 -230 170 -30 C185 120 120 220 0 224 C-120 220 -185 120 -170 -30Z" fill="#EDB98C" ${S}/><path d="M-172 40 C-215 -60 -170 -140 -150 -130 C-150 -80 -160 -20 -156 50Z M172 40 C215 -60 170 -140 150 -130 C150 -80 160 -20 156 50Z" fill="#6B6F7D" ${S}/><path d="M-60 -196 q30 -40 60 -4 M-10 -198 q34 -36 60 4" fill=none ${S} stroke-width=7 /><path d="M-60 -150 q50 -24 100 -10" stroke="#fff" stroke-width=14 fill=none opacity=.6 stroke-linecap=round />
 <ellipse cx=-66 cy=10 rx=32 ry=24 fill="#fff" ${S} stroke-width=7 /><ellipse cx=66 cy=10 rx=32 ry=24 fill="#fff" ${S} stroke-width=7 /><circle cx=-62 cy=14 r=13 fill="${N}"/><circle cx=62 cy=14 r=13 fill="${N}"/>
 <path d="M-112 ${-50-10*mad} L-30 ${-34+18*mad} M112 ${-50-10*mad} L30 ${-34+18*mad}" stroke="#4A4E5C" stroke-width=26 stroke-linecap=round /><path d="M-20 60 q20 22 40 0" fill=none ${S}/><path d="M-70 104 q70 -44 140 0 q-70 14 -140 0z" fill="#6B6F7D" ${S}/><path d="M-36 146 q36 ${mad?-20:24} 72 0" fill=none ${S}/>`);
const cap=(t,y=1690,f=C,o=N,z=78)=>T(540,y,z,t,f,o,26);
const flame=(x,y,s,d=0)=>g(x,y,s,0,`<path d="M-110 0 C-150 -130 -60 -170 -80 -290 C-10 -250 0 -200 10 -170 C30 -240 20 -330 60 -390 C70 -270 160 -200 120 0Z" fill="${R}" stroke="#A8321F" stroke-width=8 /><path d="M-66 0 C-90 -90 -30 -110 -36 -180 C10 -140 20 -110 26 -100 C40 -140 40 -190 60 -220 C66 -140 104 -100 76 0Z" fill="${Y}"/><path d="M-30 0 C-40 -46 0 -60 6 -100 C30 -60 48 -40 36 0Z" fill="${C}"/>`);
const bill=(x,y,s,r,t)=>g(x,y,s,r,`<g ${S}><path d="M-100 -20 C-190 -130 -260 -110 -290 -70 C-250 -70 -250 -50 -270 -30 C-220 -34 -220 -10 -234 8 C-180 0 -150 20 -100 30Z" fill="#fff"/><path d="M100 -20 C190 -130 260 -110 290 -70 C250 -70 250 -50 270 -30 C220 -34 220 -10 234 8 C180 0 150 20 100 30Z" fill="#fff"/><rect x=-130 y=-62 width=260 height=124 rx=10 fill="#8CC9A1"/></g><rect x=-114 y=-46 width=228 height=92 rx=6 fill=none stroke="#4A8468" stroke-width=5 /><text y=18 font-size=50 text-anchor=middle fill="${N}">${t}</text>`);
const P=[
()=>{ // 1 hook low front, slam envelope
 return B(3,deep())+B(2,beam)+dust(18)+chair+bust({o:.55,w:.9,lid:.36,ba:0},540,790,-2)+desk(1500)
 +limb('M230 1360 Q80 1500 250 1600 L372 1610',104,Y)+limb('M850 1360 Q1000 1500 830 1600 L710 1610',104,Y)+`<circle cx=232 cy=1365 r=55 fill="${Y}"/><circle cx=848 cy=1365 r=55 fill="${Y}"/>`
 +`<ellipse cx=540 cy=1690 rx=330 ry=46 fill="#5E3519" opacity=.45 />`+envl(540,1600,1.35,-3)+hand(330,1590,.95,70)+hand(752,1590,.95,-70)
 +[[330,1450,-40],[750,1450,40]].map(([x,y,r])=>g(x,y,1,r,`<path d="M0 0V-70" stroke="${C}" stroke-width=14 stroke-linecap=round />`)).join('')
 +B(3,mug(80,1800,2.6)+g(1010,1800,1.5,-12,`<rect x=-160 y=-200 width=320 height=500 fill="#fff"/><path d="M-110 -120h200M-110 -60h200" stroke="${MD}" stroke-width=20 />`))+VG+cap('ทำไมคุณควรลาออก',300,Y,N,92)+cap('นี่คือเหตุผลว่า',190,C,N,70)},
()=>{ // 2 OTS boss
 return B(3,deep())+B(2,beam)+g(110,130,.88,0,chair+bust({o:0,w:.8,lid:.42,lx:12,ly:-6},540,800,3)+limb('M230 1360 Q150 1500 300 1580 L480 1590',104,Y)+limb('M850 1360 Q930 1500 780 1580 L600 1590',104,Y)+`<circle cx=232 cy=1365 r=55 fill="${Y}"/><circle cx=848 cy=1365 r=55 fill="${Y}"/>`+hand(540,1580,.9,0))+g(0,60,1,0,desk(1500))
 +g(880,1560,1,5,`<rect x=-130 y=-120 width=260 height=230 rx=12 fill="${Y}" ${S}/><rect x=-104 y=-94 width=208 height=178 fill="#fff"/>`+[[-55,'#6B6F7D'],[5,N],[60,R]].map(([x,c],i)=>`<circle cx=${x} cy=${-20+i*8} r=28 fill="${SK}" stroke="${c}" stroke-width=9 /><path d="M${x-32} 84 q0 -54 32 -54 q32 0 32 54z" fill="${c}"/>`).join(''))+[[930,1330,1],[850,1230,.7],[985,1190,.55]].map(([x,y,s])=>g(x,y,s,8,`<path d="M0 40 C-90 -20 -50 -80 0 -36 C50 -80 90 -20 0 40Z" fill="${R}" ${S}/>`)).join('')
 +B(3,`<path d="M-120 1920 C-120 1400 -40 1220 170 1180 C420 1200 520 1420 540 1920Z" fill="#3C4A73"/><path d="M60 1210 Q170 1260 280 1200 L260 1130 H80Z" fill="#fff"/><path d="M10 1010 C0 760 330 740 340 1000 C340 1130 280 1190 180 1190 C80 1190 14 1130 10 1010Z" fill="#EDB98C"/><path d="M6 1000 C0 900 40 850 60 860 C50 960 80 1090 270 1100 C310 1050 296 930 300 870 C350 900 360 1010 330 1090 C280 1180 70 1180 6 1000Z" fill="#6B6F7D"/>`)
 +g(430,470,1,0,`<path d="M-330 -150 H330 Q370 -150 370 -110 V70 Q370 110 330 110 H-90 L-190 230 L-180 110 H-330 Q-370 110 -370 70 V-110 Q-370 -150 -330 -150Z" fill="#fff" ${S}/><text y=-40 font-size=66 text-anchor=middle fill="${N}">เราอยู่กันแบบ</text><text y=56 font-size=88 text-anchor=middle fill="${R}">ครอบครัว</text>`)+VG},
()=>{ // 3 top down bed
 let o=R2(0,0,1080,1920,'#2A3358')+[...Array(9)].map((_,i)=>`<path d="M0 ${i*220}H1080" stroke="#222A4A" stroke-width=10 />`).join('')+B(2,g(975,360,1.1,0,`<rect x=-150 y=-150 width=300 height=360 fill="#6E4A3A"/><circle r=74 fill="${Y}" opacity=.35 /><circle cx=-20 cy=120 r=48 fill="${C}" opacity=.5 />`));
 o+=`<rect x=90 y=120 width=760 height=1900 rx=50 fill="#4C5A8C" ${S}/><rect x=150 y=230 width=640 height=470 rx=90 fill="#C9D3EE" ${S}/><path d="M200 300q60 40 40 110 M740 300q-50 50 -30 120 M220 640q50 -20 90 10" stroke="#9FADD6" stroke-width=9 fill=none stroke-linecap=round />`;
 o+=head(470,520,1.12,-6,{o:0,w:.6,lid:.0,ly:6,lx:20});
 o+=`<path d="M90 830 Q300 760 470 820 Q660 770 850 830 V1920 H90Z" fill="#5E6FA8" ${S}/><path d="M90 830 Q300 760 470 820 Q660 770 850 830 V950 Q660 890 470 940 Q300 880 90 950Z" fill="#DCE4F8" ${S}/>`+[...Array(12)].map((_,i)=>`<g transform="translate(${190+i%3*270} ${1090+Math.floor(i/3)*220}) rotate(${i*37})"><path d="M0 -34 L10 -10 L34 -10 L14 6 L22 32 L0 16 L-22 32 L-14 6 L-34 -10 L-10 -10Z" fill="${Y}" opacity=.7 /></g>`).join('')+`<path d="M300 1000q40 300 -20 700M640 980q-30 300 40 800" stroke="#465590" stroke-width=12 fill=none />`;
 o+=limb('M640 1010 Q760 900 742 780',84,'#7F8FC6');
 o+=`<rect width=1080 height=1920 fill="#0D1433" opacity=.28 />`+`<circle cx=700 cy=620 r=620 fill="url(#glow)" opacity=.42 />`;
 o+=g(735,650,1,14,`<rect x=-85 y=-150 width=170 height=300 rx=26 fill="${N}" ${S}/><rect x=-70 y=-132 width=140 height=264 rx=14 fill="#EAF6FF"/>`)+hand(742,770,.8,0);
 o+=g(560,1130,1,-3,`<rect x=-400 y=-120 width=800 height=240 rx=44 fill="#fff" ${S}/><circle cx=-310 cy=0 r=54 fill="#6B6F7D"/><text x=-230 y=-34 font-size=42 fill="#8790A5">หัวหน้า · 02:00 น.</text><text x=-230 y=52 font-size=74 fill="${N}">น้องนิ่ง ตื่นยัง 🙂</text>`);
 return o+VG+cap('ทวงงานตอนตีสอง',1700,R,C)},
()=>{ // 4 office fire wide
 let o=B(2,deep())+R2(0,0,1080,1920,'#EF5B3F','opacity=.36')+B(3,flame(130,1200,2)+flame(900,1180,2.2)+flame(520,1050,1.5))+`<circle cx=540 cy=1000 r=900 fill="url(#fire)" opacity=.55 />`+B(4,`<ellipse cx=300 cy=120 rx=500 ry=170 fill="#3B3442"/><ellipse cx=860 cy=80 rx=460 ry=190 fill="#4A3F4C"/>`,'opacity=.85');
 o+=flame(170,1480,1.2)+flame(930,1500,1.35);
 o+=g(178,310,.67,0,chair+bust({o:0,w:.9,lid:.45},540,812,0)+limb('M230 1360 Q170 1540 330 1600 L440 1590',104,Y)+limb('M850 1360 Q960 1420 800 1290 L712 1180',104,Y)+mug(650,1130,1.25,'ชิล')+hand(730,1160,.85,-50)+hand(450,1590,.85,60));
 o+=`<path d="M100 1370H980L1040 1440H40Z" fill="url(#wood)" ${S}/>`+R2(80,1440,60,400,'#8A5230',S)+R2(940,1440,60,400,'#8A5230',S)+R2(140,1440,800,190,'#A86B42',S)+R2(250,1240,190,130,'#DCE3EA',S)+`<path d="M740 1370 l10 -90 h130 l10 90z" fill="#fff" ${S}/>`+flame(815,1300,.42)+envl(560,1395,.34,0,'');
 o+=B(3,flame(-10,2010,2.2)+flame(1080,2020,2.4))+[...Array(26)].map(()=>`<circle cx="${rnd()*1080}" cy="${rnd()*1500}" r="${4+rnd()*8}" fill="${rnd()>.5?Y:'#FFB27A'}"/>`).join('')+VG;
 return o+cap('แค่ไฟไหม้ทุกวัน',1760,R,C)},
()=>{ // 5 CU salary in
 let o=R2(0,0,1080,1920,'#3E7C6B')+B(4,bokeh(24,[Y,'#8CFFC0','#fff']))+g(-216,-250,1.4,0,bust({o:.5,w:1.25,lid:.05,bl:-12,br:-12,ly:12},540,840,3));
 o+=`<circle cx=540 cy=1300 r=780 fill="url(#gg)" opacity=.6 />`+[[150,520,1],[940,480,1.3],[900,900,.8],[120,980,.9],[250,330,.7]].map(([x,y,s])=>g(x,y,s,0,`<path d="M0 -70 Q8 -8 70 0 Q8 8 0 70 Q-8 8 -70 0 Q-8 -8 0 -70Z" fill="#fff"/>`)).join('');
 o+=B(1,`<rect x=330 y=1290 width=420 height=800 rx=60 fill="${N}" ${S}/><rect x=380 y=1340 width=120 height=120 rx=34 fill="${HL}"/><circle cx=440 cy=1400 r=32 fill="#111a30"/>`+limb('M250 1700 L345 1640',74,SK)+limb('M250 1820 L345 1770',74,SK)+limb('M840 1700 L735 1620',74,SK));
 return o+VG+g(540,260,1,-2,`<rect x=-440 y=-105 width=880 height=210 rx=44 fill="#fff" ${S}/><circle cx=-340 r=58 fill="#3FA66B"/><text x=-340 y=24 font-size=66 text-anchor=middle fill="#fff">฿</text><text x=-260 y=-20 font-size=44 fill="#8790A5">เงินเดือนเข้าแล้วจ้า</text><text x=-260 y=62 font-size=72 fill="#3FA66B">+18,000.00</text>`)},
()=>{ // 6 money fly
 let o='<g style="filter:grayscale(.92)">'+R2(0,0,1080,1920,'#A9DDF0')+B(3,`<ellipse cx=250 cy=330 rx=300 ry=90 fill="#fff"/><ellipse cx=830 cy=620 rx=320 ry=100 fill="#fff"/><path d="M0 1000V780H130V640H280V1000ZM760 1000V560H920V730H1080V1000Z" fill="#7FB6C6"/>`);
 o+=`<path fill-rule=evenodd d="M0 0H1080V1920H0Z M150 130 V1180 H930 V130Z" fill="url(#wall)"/><rect x=150 y=130 width=780 height=1050 fill=none ${S} stroke-width=22 /><rect x=110 y=1180 width=860 height=44 fill="${C}" ${S}/><path d="M150 140 L-40 60 V1300 L150 1180Z M930 140 L1120 60 V1300 L930 1180Z" fill="#DDF3F5" opacity=.75 ${S}/>`;
 
 o+=g(-40,570,1,-4,bust({o:.9,w:.9,lid:0,bl:-16,br:-16,ly:-14,lx:10},540,812,-6)+limb('M850 1360 Q960 1200 900 1000',104,Y)+hand(895,920,1.1,8)+limb('M240 1360 Q120 1240 150 1060',104,Y)+hand(150,980,1.1,-10));
 return o+'</g>'+bill(600,430,.6,-12,'ค่าห้อง')+bill(420,660,.8,10,'ค่ารถ')+bill(800,800,1,-8,'ค่าบัตร')+B(2,bill(190,240,1.6,14,'ค่ากาแฟ'))+VG+cap('อ้าว... ออกแล้วค่ะ',1770,R,C,92)},
()=>{ // 7 hero corridor
 let o=R2(0,0,1080,1920,'#1F2A47');
 o+=`<path d="M0 0L430 760V1080L0 1700Z" fill="#2F3E66"/><path d="M1080 0L650 760V1080L1080 1700Z" fill="#26335A"/><path d="M0 0H1080L650 760H430Z" fill="#1A2340"/><path d="M430 1080H650L1080 1700V1920H0V1700Z" fill="#46547F"/>`+[0,1,2].map(i=>{const a=[0,.45,.72][i],b=a+.17,X=q=>430*q,Yt=q=>250+570*q*.95,Yb=q=>1600-520*q;return`<path d="M${X(a)} ${Yt(a)}L${X(b)} ${Yt(b)}V${Yb(b)}L${X(a)} ${Yb(a)}Z M${1080-X(a)} ${Yt(a)}L${1080-X(b)} ${Yt(b)}V${Yb(b)}L${1080-X(a)} ${Yb(a)}Z" fill="#5B6FA6" stroke="#141c36" stroke-width=7 />`}).join('');
 o=B(1,o)+B(4,`<circle cx=540 cy=880 r=330 fill="#FFE9A8"/>`)+`<path d="M540 880 L-200 1920H1280Z" fill="#FFE9A8" opacity=.22 />`+[...Array(9)].map((_,i)=>{const a=-2.9+i*.33;return`<path d="M540 880 L${540+1500*Math.cos(a)} ${880+1500*Math.sin(a)} L${540+1500*Math.cos(a+.1)} ${880+1500*Math.sin(a+.1)}Z" fill="#FFE9A8" opacity=.14 />`}).join('');
 o+=`<path d="M430 1290 L380 1650 L500 1660 L545 1290Z" fill="${HL}" ${S}/><path d="M535 1290 L600 1760 L770 1740 L650 1290Z" fill="${HL}" ${S}/><path d="M370 1640 h136 l6 60 h-150z" fill="${R}" ${S}/><path d="M580 1740 h200 q50 120 -10 150 h-190 q-50 -50 0 -150z" fill="${R}" ${S}/><path d="M590 1850h180" stroke="#fff" stroke-width=16 />`;
 o+=`<path d="M410 900 C250 1000 180 1220 120 1420 L330 1370 L420 1330 H660 L770 1370 L980 1400 C900 1220 830 1000 670 900Z" fill="${YD}" ${S}/>`+`<path d="M400 900 Q540 960 680 900 L690 1330 H390Z" fill="${Y}" ${S}/><path d="M480 910 L520 1330 H560 L600 910 Q540 940 480 910Z" fill="${C}" ${S}/><path d="M486 910L540 1130L594 910" stroke="${R}" stroke-width=11 fill=none /><rect x=506 y=1120 width=70 height=92 rx=9 fill="#fff" ${S}/>`;
 o+=limb('M410 960 Q300 1080 320 1240',84,Y)+`<circle cx=322 cy=1262 r=46 fill="${SK}" ${S}/>`+limb('M670 960 Q800 1040 770 1180',84,Y)+envl(800,1240,.75,-14)+hand(770,1215,.75,-20)+head(540,700,.92,0,{o:0,w:.8,lid:.42,ba:1});
 o+=`<path d="M-70 -4 L30 -4 L10 40 L-60 40Z M50 -4 H150 L140 40 H70Z" transform="translate(500 716)" fill="#111a30"/><path d="M440 712H640" stroke="#111a30" stroke-width=14 /><path d="M452 722l24 0M572 722l24 0" stroke="#fff" stroke-width=7 />`;
 return o+B(3,`<path d="M-60 1920V1500Q60 1420 150 1560V1920Z" fill="#141c36"/>`)+dust(20)+VG+cap('พอกันทีค่ะ!',250,Y,N,110)},
()=>{ // 8 eyes split
 return `<clipPath id=ta><path d="M0 0H1080V860L0 1010Z"/></clipPath><clipPath id=tb><path d="M0 1010L1080 860V1920H0Z"/></clipPath><g clip-path="url(#ta)">${R2(0,0,1080,1100,Y)}${[...Array(20)].map((_,i)=>`<path d="M0 ${i*56}h${200+rnd()*200}M1080 ${20+i*56}h-${200+rnd()*200}" stroke="${YD}" stroke-width=12 />`).join('')}${head(540,470,3.1,-3,{o:0,lid:.4,ba:1})}<path d="M230 440 l90 -70 M690 440 l90 -70" stroke="#fff" stroke-width=26 stroke-linecap=round opacity=.9 /></g>
 <g clip-path="url(#tb)">${R2(0,800,1080,1200,'#3C4A73')}${[...Array(20)].map((_,i)=>`<path d="M0 ${860+i*56}h${200+rnd()*200}M1080 ${880+i*56}h-${200+rnd()*200}" stroke="#2A3558" stroke-width=12 />`).join('')}${bossHead(540,1370,2.6,1,3)}</g><path d="M0 1010L1080 860" stroke="#fff" stroke-width=26 /><path d="M0 1010L1080 860" stroke="${R}" stroke-width=10 />`
 +g(540,935,1,-8,`<path d="${[...Array(24)].map((_,i)=>{const r=i%2?200:130,a=i/24*6.283;return(i?'L':'M')+r*Math.cos(a)*1.3+' '+r*Math.sin(a)}).join('')}Z" fill="${R}" ${S}/><text y=34 font-size=104 text-anchor=middle fill="#fff">VS</text>`)+VG+cap('แล้วบอกไปเลยว่า...',1840)},
()=>{ // 9 high angle tiny
 let o=R2(0,0,1080,1920,'#51618F');for(let i=-9;i<10;i++)o+=`<path d="M${540+i*70} 0 L${540+i*230} 1920" stroke="#455480" stroke-width=8 />`;for(let j=0;j<11;j++)o+=`<path d="M0 ${j*j*17}H1080" stroke="#455480" stroke-width=8 />`;
 o=B(1,o)+B(2,g(140,330,.8,0,plant(0,0,1.2))+`<rect x=800 y=0 width=280 height=360 fill="#6E4A3A"/><rect x=830 y=30 width=220 height=60 fill="${C}"/><rect x=830 y=130 width=220 height=60 fill="${Y}"/><rect x=830 y=230 width=220 height=60 fill="${R}"/>`);
 o+=`<path d="M540 -300 L180 960 H900Z" fill="#FFF3C4" opacity=.2 /><ellipse cx=540 cy=905 rx=330 ry=110 fill="#FFF3C4" opacity=.4 /><ellipse cx=540 cy=912 rx=110 ry=30 fill="${N}" opacity=.4 />`;
 o+=g(540,600,.62,0,limb('M-34 330 V470',50,HL)+limb('M34 330 V460',50,HL)+`<path d="M-66 500q0 -34 34 -34q30 0 30 34z M4 490q0 -34 34 -34q30 0 30 34z" fill="${R}" ${S}/><path d="M-116 370 C-124 210 -100 170 -46 160 H46 C100 170 124 210 116 370Z" fill="${Y}" ${S}/>`+head(0,0,.95,0,{o:.2,w:.7,lid:0,ly:-12,bl:-12,br:-12})+limb('M-88 220 Q-110 300 -20 306',50,Y)+limb('M88 220 Q110 300 20 306',50,Y)+`<circle cy=304 r=34 fill="${SK}" ${S}/>`)+envl(700,890,.32,20,'');
 o+=g(878,470,.9,4,`<path d="M-170 -75H170Q200 -75 200 -45V45Q200 75 170 75H-90L-160 130L-140 75H-170Q-200 75 -200 45V-45Q-200 -75 -170 -75Z" fill="#fff" ${S}/><text y=20 font-size=54 text-anchor=middle fill="${N}">รับทราบค่ะ</text>`);
 o+=B(2,`<path d="M0 1500 Q540 1390 1080 1500 V1920H0Z" fill="url(#wood)"/><path d="M130 1920 C130 1500 260 1330 540 1310 C820 1330 950 1500 950 1920Z" fill="#2C3860"/><path d="M340 1300 C320 1010 760 1010 740 1300 C740 1420 660 1480 540 1480 C420 1480 340 1420 340 1300Z" fill="#EDB98C"/><path d="M336 1290 C330 1190 360 1130 390 1140 C370 1290 440 1390 540 1390 C640 1390 710 1290 690 1140 C720 1130 750 1190 744 1290 C740 1420 660 1484 540 1484 C420 1484 340 1420 336 1290Z" fill="#6B6F7D"/>`);
 return o+VG+cap('เดี๋ยวแก้ให้ค่ะ',1760,R,C)},
()=>{ // 10 inside drawer
 let o=B(3,R2(0,0,1080,1920,'#CFE6DA')+`<path d="M330 0H750L700 260H380Z" fill="#fff"/>`+bokeh(8,['#fff',Y]));
 o+=g(-54,-160,1.1,0,bust({o:0,w:.9,lid:.5,ly:14},540,800,0))+limb('M950 1500 Q960 1200 800 1130',120,Y)+hand(745,1100,1.2,200)+envl(660,1220,1,8,'v.47');
 o+=`<path fill-rule=evenodd d="M0 0H1080V1920H0Z M120 150 L70 1500 H1010 L960 150Z" fill="#6B4027"/><path d="M120 150H960L1010 1500H70Z" fill=none stroke="#3E2314" stroke-width=16 /><path d="M0 0L120 150M1080 0L960 150" stroke="#3E2314" stroke-width=12 />`+B(2,R2(130,150,820,60,'#3E2314','opacity=.5'));
 const L=['v.46','v.45','final','final2','จริงละนะ','v.12','v.31','พอที','v.38','จริงๆ','v.7','สุดท้าย'];
 [...L.keys()].reverse().forEach(i=>{const t=L[i];o+=envl(150+i%4*260+(i>7?40:0),1430+Math.floor(i/4)*150,.95,(i*53)%40-20,t)});
 return o+B(3,envl(60,1890,1.9,14,'')+envl(1030,1880,1.9,-16,''))+`<rect width=1080 height=1920 fill="url(#vg)"/>`+VG+cap('พรุ่งนี้นะคะ',300,Y,N,100)}];
function panel(i){const e=document.getElementById('s');e.innerHTML=DEF+P[i]()}
