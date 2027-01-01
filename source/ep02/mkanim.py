s=open('board.js').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
s=s.replace("const cap=(","const cap0=(").replace("const P=[","const cap=()=>'';\nlet K=0,TT=0,DU=1,S0=[],MO=0,MW=1,BK=0;const M=p=>({...p,o:MO,w:(p.w||1)*MW,lid:BK?1:p.lid,sway:Math.sin(TT*2.4)*5}),Q=p=>({...p,lid:BK?1:p.lid,sway:Math.sin(TT*2)*4}),sn=(f,a,p=0)=>Math.sin(TT*f+p)*a,ram=(a,d)=>ease((K-a)/d),lp=(a,b,u)=>a+(b-a)*u;\nconst P=[",1)
s=s.replace("const rnd=(()=>{let s=7;return()=>(s=(s*16807)%2147483647)/2147483647})();","let RS=7;const rnd=()=>(RS=(RS*16807)%2147483647)/2147483647;")
s=s.replace("x=-30% y=-30% width=160% height=160%",'filterUnits="userSpaceOnUse" x="-120" y="-120" width="1320" height="2160"')
# dust drift
r('cx="${rnd()*1080}" cy="${rnd()*1500}" r="${3+rnd()*6}"','cx="${rnd()*1080+sn(.6,24,rnd()*6)}" cy="${(rnd()*1500-TT*18+3000)%1500}" r="${3+rnd()*6}"')
# P0
r("return B(3,deep())+B(2,beam)+dust(18)+chair+bust({o:.55,w:.9,lid:.36,ba:0},540,790,-2)+desk(1500)\n +limb('M230","const e=cl(K/.1)**2,up=-420*(1-e);return B(3,deep())+B(2,beam)+dust(18)+chair+bust(M({w:.9,lid:.36}),540+sn(1.3,5),790-MO*9,sn(1.3,2))+desk(1500)+`<ellipse cx=540 cy=1690 rx=330 ry=46 fill=\"#5E3519\" opacity=\"${.45*e}\"/>`+`<g transform=\"translate(0 ${up})\">`\n +limb('M230")
r("+`<ellipse cx=540 cy=1690 rx=330 ry=46 fill=\"#5E3519\" opacity=.45 />`+envl","+envl")
r("+hand(752,1590,.95,-70)\n +[[330","+hand(752,1590,.95,-70)+'</g>'\n +(K<.1||K>.4?[]:[[330")
r("stroke-linecap=round />`)).join('')\n +B(3,mug","stroke-linecap=round />`)).join(''))\n +B(3,`<g transform=\"translate(${-K*14} ${K<.1||K>.5?0:Math.sin(K*60)*14*(.5-K)*2})\">`+mug")
r("stroke-width=20 />`))+VG+cap('ทำไม","stroke-width=20 />`)+'</g>')+VG+cap('ทำไม")
# P1
r("return B(3,deep())+B(2,beam)+g(110,130,.88,0,chair+bust({o:0,w:.8,lid:.42,lx:12,ly:-6},540,800,3)","const bt=S0.bub-S0.t0,lk=ram(bt+1.1,.25);return g(-K*8,0,1.04,0,B(3,deep())+B(2,beam))+g(110+K*5,130,.88,0,chair+bust(Q({o:0,w:.8,lid:lp(.42,.5,lk),lx:lp(-14,0,lk),ly:lp(-8,0,lk)}),540,800+sn(2,3),lp(3,0,lk))")
r(".map(([x,y,s])=>g(x,y,s,8,`<path d=\"M0 40",".map(([x,y,s],i)=>{const u=((K*.55+i*.33)%1);return g(x+Math.sin(u*7+i)*16,1440-u*420,s*(K<bt?0:1)*Math.sin(u*3.14),8,`<path d=\"M0 40")
r("fill=\"${R}\" ${S}/>`)).join('')\n +B(3,`<path d=\"M-120 1920","fill=\"${R}\" ${S}/>`)}).join('')\n +B(3,`<g transform=\"translate(${-K*22} ${sn(3,5)})\"><path d=\"M-120 1920")
r("1180 70 1180 6 1000Z\" fill=\"#6B6F7D\"/>`)","1180 70 1180 6 1000Z\" fill=\"#6B6F7D\"/></g>`)")
r("+g(430,470,1,0,`<path","+g(430,470,back((K-bt)/.25)*(K>bt?1:0),0,`<path")
# P2
r("lid:.0,ly:6,lx:20}","lid:K<.45?1:lp(.75,0,ram(.45,.12)),ly:6,lx:20+sn(5,2)}")
r("fill=\"url(#glow)\" opacity=.42 />`;","fill=\"url(#glow)\" opacity=\"${K<.3?.1:.42+(Math.floor(K*9)%3?0:.06)}\"/>`;")
r("o+=g(560,1130,1,-3,`<rect","[['น้องนิ่ง ตื่นยัง 🙂',.35],['งานด่วนนิดนึง',S0.nt-S0.t0+.1],['เห็นอ่านแล้ว 👀',S0.nt-S0.t0+.5]].forEach(([m,a],i)=>{if(K>a)o+=g(560+i*8,1080+i*215,back((K-a)/.2)*.92,[-3,2,-2][i],`<rect")
r("น้องนิ่ง ตื่นยัง 🙂</text>`);","${m}</text>`)});")
# P3
r("B(3,flame(130,1200,2)+flame(900,1180,2.2)+flame(520,1050,1.5))","B(3,fl(130,1200,2,1)+fl(900,1180,2.2,2)+fl(520,1050,1.5,3))")
r("o+=flame(170,1480,1.2)+flame(930,1500,1.35);","const sip=ram(S0.e-S0.t0-.15,.28),mx=lp(790,652,sip),my=lp(1340,1118,sip);o+=fl(170,1480,1.2,4)+fl(930,1500,1.35,5);")
r("bust({o:0,w:.9,lid:.45},540,812,0)+limb('M230 1360 Q170 1540","bust(sip>.5?Q({o:0,w:.9,lid:.8}):M({w:.9,lid:.45}),540,812-MO*7,sip*-3)+limb('M230 1360 Q170 1540")
r("limb('M850 1360 Q960 1420 800 1290 L712 1180',104,Y)+mug(650,1130,1.25,'ชิล')+hand(730,1160,.85,-50)","limb(`M850 1360 Q${960} ${1440} ${mx+150} ${my+170} L${mx+62} ${my+50}`,104,Y)+mug(mx,my,1.25,'ชิล')+hand(mx+80,my+30,.85,-50)")
r("+flame(815,1300,.42)+","+fl(815,1300,.42,6)+")
r("B(3,flame(-10,2010,2.2)+flame(1080,2020,2.4))","B(3,fl(-10,2010,2.2,7)+fl(1080,2020,2.4,8))")
r("[...Array(26)].map(()=>`<circle cx=\"${rnd()*1080}\" cy=\"${rnd()*1500}\"","[...Array(26)].map(()=>`<circle cx=\"${rnd()*1080+sn(2,20,rnd()*6)}\" cy=\"${((rnd()*1700-TT*(120+rnd()*160))%1700+1700)%1700}\"")
s=s.replace("const bill=","const fl=(x,y,s,p)=>`<g transform=\"translate(${x} ${y}) skewX(${Math.sin(TT*5+p*2)*5}) scale(${1+.05*Math.sin(TT*9+p)} ${1+.13*Math.sin(TT*7.3+p*1.7)})\">${flame(0,0,s)}</g>`;\nconst bill=",1)
# P4
r("bust({o:.5,w:1.25,lid:.05,bl:-12,br:-12,ly:12},540,840,3)","bust(M({w:1.25,lid:.05,bl:-12+sn(9,4),br:-12+sn(9,4),ly:12}),540,840-MO*12-Math.abs(sn(6,9)),sn(3,3))")
r("fill=\"url(#gg)\" opacity=.6 />`","fill=\"url(#gg)\" opacity=\"${.5+sn(6,.12)}\"/>`+(K>S0.e-S0.t0-.25?`<g opacity=\"${.42*ram(S0.e-S0.t0-.25,.2)}\">`+[...Array(12)].map((_,i)=>{const a=i*.5236+TT*.3;return`<path d=\"M540 700L${540+1500*Math.cos(a)} ${700+1500*Math.sin(a)}L${540+1500*Math.cos(a+.2)} ${700+1500*Math.sin(a+.2)}Z\" fill=\"#FFF3C4\"/>`}).join('')+'</g>':'')")
r(".map(([x,y,s])=>g(x,y,s,0,`<path d=\"M0 -70",".map(([x,y,s],i)=>g(x,y,s*(.55+.55*Math.abs(Math.sin(TT*3+i*1.3))),0,`<path d=\"M0 -70")
r("g(540,260,1,-2,","g(540,lp(-150,260,back((K-.55)/.3)),1,-2+(K<1.2?sn(40,1):0),")
# P5
s=s.replace("const bill=(x,y,s,r,t)=>g(x,y,s,r,`<g ${S}><path","const bill=(x,y,s,r,t)=>g(x,y,s,r,`<g ${S}><g transform=\"translate(0 -10) scale(1 ${.45+.75*Math.sin(TT*22+x*.001+s*9)})\"><path",1)
r("20 100 30Z\" fill=\"#fff\"/><rect x=-130","20 100 30Z\" fill=\"#fff\"/></g><rect x=-130")
r("grayscale(.92)\">'","grayscale(${.95*ram(.25,.35)})\">'")
s=s.replace("let o='<g style=\"filter:grayscale(${.95*ram(.25,.35)})\">'","let o=`<g style=\"filter:grayscale(${.95*ram(.25,.35)})\">`")
r("bust({o:.9,w:.9,lid:0,bl:-16,br:-16,ly:-14,lx:10},540,812,-6)","bust(M({w:.9,lid:0,bl:-16,br:-16,ly:-14,lx:10}),540,812-MO*6,-6)")
r("Q960 1200 900 1000',104,Y)+hand(895,920,1.1,8)","Q960 1200 900 1000',104,Y)+hand(895+sn(12,14),920,1.1,8+sn(12,12))")
r("+hand(150,980,1.1,-10)","+hand(150+sn(12,14,1),980,1.1,-10+sn(12,12,1))")
r("bill(600,430,.6,-12,'ค่าห้อง')+bill(420,660,.8,10,'ค่ารถ')+bill(800,800,1,-8,'ค่าบัตร')+B(2,bill(190,240,1.6,14,'ค่ากาแฟ'))","bill(600+K*30,600-K*130,.6,-12,'ค่าห้อง')+bill(400-K*20,860-K*170,.8,10,'ค่ารถ')+bill(800+K*25,1040-K*190,1,-8,'ค่าบัตร')+B(2,bill(200-K*30,560-K*280,1.6,14,'ค่ากาแฟ'))+(K>1?g(540,1500,back((K-1)/.22),-2,`<rect x=-330 y=-75 width=660 height=150 rx=36 fill=\"#fff\" ${S}/><text y=20 font-size=58 text-anchor=middle fill=\"${R}\">คงเหลือ ฿12.50</text>`):'')")
# P6
i=s.index("o+=`<path d=\"M430 1290 L380");j=s.index("return o+B(3,`<path d=\"M-60 1920V1500")
s=s[:i]+'''const st=K*6.2,bob=-Math.abs(Math.sin(st))*16,G=lp(.8,1.06,K/DU);
 const lg=(sd,q)=>{const f=(q+1)/2,x=540+sd*(70+50*f),y=lp(1600,1770,f),w=lp(.8,1.3,f);return`<path d="M${540+sd*6} 1290 L${x-42*w} ${y} H${x+42*w} L${540+sd*112} 1290Z" fill="${HL}" ${S}/>`+g(x,y,w,0,`<path d="M-62 -6 h124 q34 80 -6 100 h-112 q-40 -20 -6 -100z" fill="${R}" ${S}/><path d="M-52 74h104" stroke="#fff" stroke-width=12 />`)},q=Math.sin(st);
 let c=q>0?lg(-1,-q)+lg(1,q):lg(1,q)+lg(-1,-q);const w=sn(5,30),w2=sn(5,30,1);
 c+=`<g transform="translate(0 ${bob})"><path d="M410 900 C250 1000 ${180+w} 1220 ${110+w} ${1420+w2} L330 1370 L420 1330 H660 L770 1370 L${985+w2} ${1400+w} C${900+w2} 1220 830 1000 670 900Z" fill="${YD}" ${S}/><path d="M400 900 Q540 960 680 900 L690 1330 H390Z" fill="${Y}" ${S}/><path d="M480 910 L520 1330 H560 L600 910 Q540 940 480 910Z" fill="${C}" ${S}/>`+g(540,910,1,sn(6.2,5),`<path d="M-54 0L0 220L54 0" stroke="${R}" stroke-width=11 fill=none /><rect x=-34 y=210 width=70 height=92 rx=9 fill="#fff" ${S}/>`);
 const sw=q*34;c+=limb(`M410 960 Q300 1080 320 ${1240-sw}`,84,Y)+`<circle cx=322 cy="${1262-sw}" r=46 fill="${SK}" ${S}/>`+limb(`M670 960 Q800 1040 770 ${1180+sw}`,84,Y)+envl(800,1240+sw,.75,-14)+hand(770,1215+sw,.75,-20)+head(540,700,.92,sn(6.2,2),M({w:.85,lid:.42,ba:1}));
 const gy=lp(-520,0,cl((K-.95)/.28));c+=`<g transform="translate(0 ${gy})"><path d="M-70 -4 L30 -4 L10 40 L-60 40Z M50 -4 H150 L140 40 H70Z" transform="translate(500 716)" fill="#111a30"/><path d="M440 712H640" stroke="#111a30" stroke-width=14 /><path d="M452 722l24 0M572 722l24 0" stroke="#fff" stroke-width=7 /></g></g>`;
 o+=g(540*(1-G),1150*(1-G),G,0,c);
 '''+s[j:]
r("const a=-2.9+i*.33;","const a=-3.1+i*.33+TT*.05;")
r("Q60 1420 150 1560V1920Z\" fill=\"#141c36\"/>`","Q60 1420 150 1560V1920Z\" fill=\"#141c36\" transform=\"translate(${-K*50} ${K*30})\"/>`")
# P7
r("return `<clipPath id=ta>","const sl=1-ease(K/.2),zz=1+K*.035,hb=1+.07*Math.max(0,Math.sin(K*7))*(TT<S0.e+.1?1:0);RS=7;return R2(0,0,1080,1920,N)+`<clipPath id=ta>")
r("<g clip-path=\"url(#ta)\">","<g transform=\"translate(${-1080*sl} 0)\"><g clip-path=\"url(#ta)\">")
r("head(540,470,3.1,-3,{o:0,lid:.4,ba:1})","head(540+(K<DU-1?sn(30,2):0),470,3.1*zz,-3,{o:0,lid:lp(.36,.5,ram(1.2,.6)),ba:1})")
r("stroke-linecap=round opacity=.9 /></g>\n","stroke-linecap=round opacity=.9 /></g></g>\n")
r("<g clip-path=\"url(#tb)\">","<g transform=\"translate(${1080*sl} 0)\"><g clip-path=\"url(#tb)\">")
r("${bossHead(540,1370,2.6,1,3)}</g>","${bossHead(540,1370,2.6*zz,1+.35*ram(1.2,.6),3)}</g></g>")
r("+g(540,935,1,-8,","+g(540,935,back((K-.25)/.25)*(K>.25?1:0)*hb,-8,")
# P8
r("o+=g(540,600,.62,0,limb","const de=S0.e-S0.t0,sh=lp(.86,.46,ram(de,.6))*(1+(K>de&&K<de+.7?sn(38,.05):0)),ef=cl((K-.25)/.45)**2;o+=g(540,910-500*sh,sh,0,limb")
r("head(0,0,.95,0,{o:.2,w:.7,lid:0,ly:-12,bl:-12,br:-12})","head(0,-MO*5,.95,0,M({w:.7,lid:0,ly:-12,bl:-12,br:-12}))")
r("envl(700,890,.32,20,'')","envl(lp(610,730,ef),lp(730,900,ef),.32,lp(-20,200,ef),'')")
r("o+=g(800,560,1,4,`" if "g(800,560,1,4,`" in s else "o+=g(878,470,.9,4,`","if(K<de+.1)o+=g(868,430,.9*back((K-.15)/.2)*(K>.15?1:0),4,`")
r("o+=B(2,`<path d=\"M0 1500 Q540","o+=B(2,`<g transform=\"translate(0 ${sn(1.6,5)})\"><path d=\"M0 1500 Q540")
r("336 1290Z\" fill=\"#6B6F7D\"/>`)","336 1290Z\" fill=\"#6B6F7D\"/></g>`)")
# P9
r("let o=B(3,R2(0,0,1080,1920,'#CFE6DA')","const p2=S0.p2-S0.t0,dr=cl((K-p2+.25)/.35)**2,lk=ram(p2+.2,.2),end=S0.e-S0.t0,cl2=cl((K-end-.02)/.12);if(cl2>=1)return R2(0,0,1080,1920,'#1A1210')+(K>end+.75?envl(540,860,back((K-end-.75)/.25)*1.5,-4,'v.48')+T(540,1160,84,'เร็วๆ นี้',C,N,20):'');let o=B(3,R2(0,0,1080,1920,'#CFE6DA')")
r("bust({o:0,w:.9,lid:.5,ly:14},540,800,0)","bust(M({w:.9,lid:lp(.52,.36,lk),ly:lp(14,0,lk)}),540,800+12*ram(.05,.5)-MO*6,sn(1.2,1.5))")
r("limb('M950 1500 Q960 1200 800 1130',120,Y)+hand(745,1100,1.2,200)+envl(660,1220,1,8,'v.47')","limb(`M950 1500 Q${960+dr*60} 1200 ${800+dr*140} ${1130+dr*180}`,120,Y)+hand(745+dr*150,1100+dr*190,1.2,200)+envl(660,lp(1220,1430,dr),1,8+dr*-14,'v.47')")
r("return o+B(3,envl(60,1890,1.9,14,'')+envl(1030,1880,1.9,-16,''))+`<rect width=1080 height=1920 fill=\"url(#vg)\"/>`+VG","return o+B(3,envl(60,1890,1.9,14,'')+envl(1030,1880,1.9,-16,''))+VG+R2(0,-1920+1920*cl2,1080,1920,'#1A1210')")
s=s[:s.index("function panel(")]+'''
function init(){const s=D2.s,ct=[0];for(let i=1;i<10;i++)ct.push(s[i][0]-(i==8?.12:.1));ct.push(D2.N/30+1);window.CT=ct}
const Z=[[1.05,1.1],[1.03,1.07],[1.03,1.16],[1.5,1.04],[1.02,1.12],[1.1,1.03],[1.02,1.05],[1,1],[1.02,1.02],[1.04,1.08]];
function render2(t){const s=D2.s,f=Math.min(D2.N-1,Math.floor(t*30+.001));let i=0;while(t>=CT[i+1])i++;
 K=t-CT[i];TT=t;DU=CT[i+1]-CT[i];MO=D2.env[f];MW=D2.wid[f];BK=((t+.7)%2.9)<.13;RS=7;
 const cp=D2.cap.filter(c=>c.i==i);S0={t0:CT[i],e:s[i][1]};if(i==1)S0.bub=cp[2].a;if(i==2)S0.nt=s[2][1]-.7;if(i==9)S0.p2=cp[1].a;
 let o=P[i]();const u=ease(K/Math.min(DU,i==3?3.2:9)),z=lp(Z[i][0],Z[i][1],u);let sx=0,sy=0;
 if(i==0&&K>.1&&K<.5){const a=(.5-K)*70;sx=Math.sin(K*75)*a*.5;sy=Math.cos(K*62)*a}
 const cy=[900,820,800,1150,900,900,1000,935,900,950][i];
 o=g(540*(1-z)+sx,cy*(1-z)+sy,z,0,o);
 if(i==0){const b=x=>.85+.15*back(x);o+=g(540,250,b((K-.1)/.25)*(K>.1?1:0),0,T(0,-60,70,'นี่คือเหตุผลว่า')+T(0,55,96,'ทำไมคุณควรลาออก',Y,N,26))}
 const y=[0,1690,1770,1700,1720,1740,280,1790,1680,300][i];
 for(const c of cp)if(t>=c.a&&t<c.b&&!(i==8&&!c.h)&&!(i==9&&t>s[9][1]+.02)){o+=g(540,y,.9+.1*back((t-c.a)/.16),0,T(0,0,i==6?104:i==8?64:84,c.x,c.h?R:C,c.h?C:N,26))}
 document.getElementById('s').innerHTML=DEF+o}
'''
h=open('scene.html').read();b=open('board.html').read()
base=b[:b.index("const DEF=`")]
open('anim.html','w').write(base+s+'</script>')
h=open('anim.html').read()
def q(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a); h=h.replace(a,b)
q('<path d="M${540+sd*6} 1290 L${x-42*w} ${y} H${x+42*w} L${540+sd*112} 1290Z"','<path d="M${sd>0?546:428} 1290 L${x-42*w} ${y} H${x+42*w} L${sd>0?652:534} 1290Z"')
i=h.index("+(K>S0.e-S0.t0-.25?`<g opacity");j=h.index(":'')",i)+4
ray=h[i:j];h=h[:i]+h[j:]
q("bokeh(24,[Y,'#8CFFC0','#fff']))+g(","bokeh(24,[Y,'#8CFFC0','#fff']))"+ray+"+g(")
q("1080+i*215","985+i*190")
q("g(540,1500,back((K-1)","g(540,1600,back((K-1)")
q("[0,1690,1770,1700,1720,1740,280,1790,1680,300]","[0,1800,1730,1700,1720,1800,280,1790,1680,300]")
q("&&!(i==8&&!c.h)","&&!(i==8&&!c.h)&&!(i==1&&c.h)")
open('anim.html','w').write(h)
