import re
s=open('e3/scenes.js').read();rig=open('e3/rig.js').read();an=open('anim.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# elbow/knee passes through depth when the bend side changes, bones never stretch in plane
a="e:[a[0]+l1*Math.cos(A+dir*B),a[1]+l1*Math.sin(A+dir*B)]"
assert a in rig
rig=rig.replace(a,"e:[a[0]+l1*(Math.cos(A)*Math.cos(B)-dir*Math.sin(A)*Math.sin(B)),a[1]+l1*(Math.sin(A)*Math.cos(B)+dir*Math.cos(A)*Math.sin(B))]")
rig=rig.replace("thumb:limb(","three:[[-24,-98,-34],[-2,-110,-4],[20,-102,30]].map(([x,y,t])=>limb(`M${x} -38 L${t} ${y}`,15,SK)).join('')+`<rect x=-34 y=-58 width=68 height=62 rx=24 fill=\"${SK}\" ${S} stroke-width=7 /><path d=\"M-24 -50h48v24h-48z\" fill=\"${SK}\"/>`+limb('M-30 -14 L12 -30',15,SK),\n thumb:limb(",1)
# 0
R("const f=F(0);","const f=A3(0);")
R("""o+=`<path d="M-66 -196""","""o+=`<path d="M-66 -196""",0) if 0 else None
R("rotate(${rnd()*180} ${rnd()*1080} 900)","translate(0 ${(TT*170+i*97)%1900-900}) rotate(${rnd()*180+TT*50} ${rnd()*1080} 900)")
R("+VG+T(540,235,70,'3 สัญญาณ',C,N,24)+T(540,350,92,'หัวหน้าไว้ใจมึงมาก',Y,N,28)","+VG+pop(.05,540,235,T(0,0,84,'3 สัญญาณ',C,N,24))+pop(cp(0,1),540,350,T(0,0,92,'หัวหน้าไว้ใจมึงมาก',Y,N,28))")
# 1
R("""const bs=fig('boss',{""","""const bt=cp(1,2),up=back((K-bt)/.32)*(K>bt?1:0),bs=fig('boss',{lean:sn(3,3),tilt:sn(4,4),""")
R(",noleg:1},EX.brag);\n o+=at(700,1000,.86,`<path d=\"M-46 -590",",noleg:1},EX.brag);\n o+=K<bt?g(lp(1250,700,ease(K/bt)),1010+sn(7,8),1.15,0,`<path d=\"M-60 20 Q0 -110 74 -116 Q36 -30 70 20Z\" fill=\"#6B7C93\" ${S}/><path d=\"M-110 24q30 -20 60 0t60 0t60 0t60 0\" stroke=\"#fff\" stroke-width=14 fill=none stroke-linecap=round />`):at(700,1000+760*(1-up),.86,`<path d=\"M-46 -590")
R(""" o+=`<path d="M430 1040 Q470""",""" o+=`<path d="M380 1050H1040V1300H380Z" fill="#3FA9C6"/>`;const sp=K<bt?0:lp(1.25,1,cl((K-bt)/.5));if(sp)o+=g(705,1080,sp,0,g(-705,-1080,1,0,`<path d="M430 1040 Q470""")
R("""stroke="#fff" stroke-width=12 />`;
 o+=[[380,960]""","""stroke="#fff" stroke-width=12 />`));
 if(K>bt)o+=[[380,960]""")
R("cx=${x} cy=${y} r=14 fill=\"#fff\"","cx=${x+(x-700)*(K-bt)*.5} cy=${y-420*(K-bt)+900*(K-bt)**2} r=14 fill=\"#fff\"")
R("const f=F(1);","const f=A3(1);")
R("g(108,-240,1,0,`<path d=\"M-58","g(f.J[8][0]-20,f.J[8][1]-12,1,0,`<path d=\"M-58")
R("+f.aR);\n return o+B(3,g(60,40,1,0,","+f.aR);\n return o+B(3,g(60,40,1,sn(1.3,3),")
# 2
R("headX('ning',{...EX.sarcastic},-.5,0)","headX('ning',A3(2).e,-.5*ram(.45,.3),MO*.5)")
R("o+=g(540,930,2.75,-8,","o+=g(540,930+sn(2,6),2.75,lp(0,-9,ram(.45,.3)),")
R("d(330,1215,1.2)+d(760,1090,.9)+d(250,1520,1.5)+d(700,300,.8)","d(330,1215+700*Math.max(0,K-s2)**2*6,1.2)+d(760,1090+K*30,.9)+d(250,1500+K*40,1.5)")
s=re.sub(r"\+VG\+T\(540,1740,88,'คิดถึงกูขนาดนั้นเลย\?'.*?\)\},","+VG},",s,1)
R("const d=(x,y,s)=>g(","const s2=D3.s[2][1]-D3.cut[2]-.15,d=(x,y,s)=>g(")
# 3
R("o+=folder(560+Math.sin(i*.55)*34*s+(985-y)*.03,y,430*s","const q=K-(-.1+i*.085);if(q>0)o+=folder(560+Math.sin(i*.55+sn(3,.12))*34*s+(985-y)*.03+sn(5,i*.35),y+sag-900*(1-cl(q/.14)),430*s")
R("let y=985,s=1;","const f=A3(3),sag=(f.J[1][1]+280)*.86+230*ease(1-cl((K-.75)/.4))*0;let y=985,s=1;")
R(" const f=F(3);o+=at(540,1500,.86"," o+=at(540+sn(38,ram(.9,.4)*3),1500-3,.86")
R("o+=[[250","o+=[[250",0) if 0 else None
# 4
R("const f=F(4);o+=at(640,1290,1.35,f.aR)","const f=A3(4),ar=back((K-cp(4,1)+.25)/.35)*(K>cp(4,1)-.25?1:0);o+=at(640,1290+520*(1-ar),1.35,f.aR)")
R("headX('ning',EX.dead,0,.5)","headX('ning',f.e,sn(1.5,.15),.4+MO*.4)")
R("[[150,560,-20],[930,470,24]].map(([x,y,r])=>g(x,y,1,r,","[[130,360,-20],[470,330,24]].map(([x,y,r])=>g(x+sn(2.4,40,r),y+K*190,1,r+sn(2.4,16,r+1),")
# 5
R("const n=F(5),b=fig('boss',{lean:7,tilt:6,turn:.5,hL:[-190,20],HL:'fist',wL:40,hR:[250,-180],HR:'relax',eR:1,wR:55},EX.brag);","const n=A3(5),b=A3(5,'boss');")
R("g(420,1075,.55,0,","g(420,1075,.8*pk(K-(D3.s[5][1]-D3.cut[5]-.05),.45),K*60,")
R("o+=[[575,1200,-50],[610,1160,-20]]","if(pk(K-cp(5,2),.2)||pk(K-cp(5,2)-.36,.2))o+=[[575,1200,-50],[610,1160,-20]]")
bub=" o+=g(520,430,1,0,`<path d=\"M-440"
assert s.count(bub)==2
p1=s.index(bub);s=s[:p1]+s[p1:].replace(bub," if(K>cp(5,2)-.05)o+=g(520,430,pb(5,2),0,`<path d=\"M-440",1)
s=s.replace(bub," if(K>cp(9,1)-.05)o+=g(520,430,pb(9,1),0,`<path d=\"M-440",1)
# 7 villain (index 6): chair spins round
R("o+=`<path d=\"M190 1560 V620","const tn=ease(K/.62),fr=tn>.5,cw=Math.max(.06,Math.abs(Math.cos(Math.PI*tn)));let W='';W+=`<path d=\"M190 1560 V620")
R("const f=F(6);o+=at(540,1500,1.42,f.body);","const f=A3(6);if(fr)W+=at(540,1500,1.42,f.body);o+=`<g transform=\"translate(${540*(1-cw)} 0) scale(${cw} 1)\">${W}</g>`;")
R("""rx=8 fill="${Y}" ${S}/><text y=16""","""rx=8 fill="${Y}" ${S}/><text y=16""")
R("+at(540,1500,1.42,f.aR);\n o+=`<path d=\"M0 1920 L540","+(cw>.95&&fr?at(540,1500,1.42,f.aR):'');\n o+=`<path d=\"M0 1920 L540")
R("M112 40 q80 -10 60 -90","M112 40 q80 -10 ${60+sn(3,22)} -90",2)
# 7 rain
R("fig('ning',{hR:[190,-440],HR:'open',eR:-1,noleg:1},EX.brag).body","fig('ning',{hR:[215+sn(11,34),-400],HR:'open',eR:1,wR:sn(11,22),tilt:sn(5.5,5),noleg:1},{...EX.brag,...(MO>.07?{m:'talk',mo:MO,mw:MW}:{})}).body")
R("const f=F(7);o+=at(540,1270,1.12,f.legs","const f=A3(7),sb=Math.abs(sn(8,7));o+=at(540,1270,1.12,f.legs")
R("+g(545,1200,1.12,4,","+g(545,1200-sb,1.12,4+sn(8,1.5),")
R("const x=rnd()*1150,y=rnd()*1850,l=50+rnd()*60;","const l=50+rnd()*60,q0=rnd()*2100,y=(q0+TT*2600)%2100-150,x=rnd()*1250-y*.0-(y*.25)+200;")
R("const x=rnd()*1100,y=rnd()*1700;return`<path d=\"M${x} ${y}l-50 200\"","const y=(rnd()*2200+TT*3600)%2200-200,x=rnd()*1300-y*.25+150;return`<path d=\"M${x} ${y}l-50 200\"")
R("[[260,1690],[830,1700],[420,1800],[700,1790]].map(","[[260,1690],[830,1700],[420,1800],[700,1790]].filter((_,i)=>(Math.floor(TT*9)+i)%3).map(")
R("opacity=\".5\"/>`}).join(''))+VG},\n()=>{ // 9 ots","opacity=\".5\"/>`}).join(''))+VG+(K<.07||K>.13&&K<.22?R2(0,0,1080,1920,'#fff','opacity=\".8\"'):'')},\n()=>{ // 9 ots")
# 8 nong
R("const f=F(8);","const f=A3(8),ew=[(f.J[5][0]+f.J[8][0])/2,(f.J[5][1]+f.J[8][1])/2];")
R("envl(572,1105,.8,-3,'v.1')","envl(570+ew[0]*1.02,1210+ew[1]*1.02-22,.8,-3+sn(46,1.5),'v.1')")
R("o+=[[400,1060],[744,1060]]","if(K>.5)o+=[[400+sn(46,4),1060],[744+sn(46,4),1060]]")
# 9
R("const n=F(9),k=fig('nong',{lean:6,tilt:8,turn:-.4,shL:20,shR:20,hL:[-60,20],HL:'fist',hR:[84,18],HR:'fist',fL:[-40,372],fR:[40,372]},EX.scared);","const n=A3(9),k=A3(9,'nong'),pf=K-cp(9,1);")
R("+at(345,1500","+at(345,1500",0) if 0 else None
R("+at(300,1500,1.28,n.aR);\n o+=[[110","+at(300,1500,1.28,n.aR);\n if(pf>-.09&&pf<.5){const u=cl((pf+.09)/.55),q=Math.sin(Math.PI*Math.min(1,u*1.15+.12));o+=g(330,1010,1.5,0,[...Array(9)].map((_,i)=>`<circle cx=${Math.cos(i*.7)*150*(.5+u)} cy=${Math.sin(i*.7)*150*(.5+u)} r=${Math.max(0,115*q)} fill=\"${i%2?'#fff':C}\" ${S} stroke-width=6 />`).join('')+`<circle r=${Math.max(0,170*q)} fill=\"#fff\"/>`)}\n if(pf>.3)o+=[[110")
R("g(x,y,s,8,`<path d=\"M0 40 C-90","g(x+sn(2,14,x),y-(pf-.3)*46,s*back((pf-.3)/.3),8,`<path d=\"M0 40 C-90")
s=s[:s.index("const CAPS=")]
s+=r'''
let D3;const cp=(i,j)=>D3.cap.find(c=>c.i==i&&c.j==j).a-D3.cut[i],pk=(x,d)=>x<0||x>d?0:Math.sin(Math.PI*x/d),pb=(i,j)=>.7+.3*back((K-cp(i,j)+.05)/.25),pop=(t,x,y,c)=>K<t?'':g(x,y,.75+.25*back((K-t)/.22),0,c);
const DP={lean:0,tilt:0,turn:0,nod:0,shL:0,shR:0,hL:[-150,10],hR:[150,10],eL:1,eR:-1,fL:[-62,372],fR:[62,372],kL:1,kR:-1,wL:0,wR:0,lan:0,hair:0,flL:1,flR:1,HL:'relax',HR:'relax'},DE={lu:.36,ll:0,la:0,ps:1,px:0,py:0,bi:0,bo:0,arch:0,bl:0,br:0,blush:.28,glint:0};
// anticipation (dip back) -> action with overshoot -> settle
const tw=x=>x<=0?0:x<.1?-.07*Math.sin(Math.PI/2*x/.1):-.07+1.07*back((x-.1)/.36);
const LAG={shL:.05,shR:.05,lean:.04,tilt:.02,turn:.05,hL:-.03,hR:-.03,wL:-.08,wR:-.08}; // body leads, wrist trails
function poseAt(ks,k){let p={...DP,...ks[0][1]};for(const[t,q]of ks.slice(1)){if(k<t-.06)break;const n={...DP,...ks[0][1],...q},o={};for(const c in n){const u=tw(k-t+(LAG[c]||0)),x=p[c],y=n[c];o[c]=typeof y=='number'&&!['flL','flR','noleg'].includes(c)?lp(x??0,y,u):Array.isArray(y)?y.map((v,i)=>lp(x[i],v,u)):u>=.5?y:x;if(o[c]===undefined)delete o[c]}o.eL=cl(o.eL,-1,1);o.eR=cl(o.eR,-1,1);o.kL=cl(o.kL,-1,1);o.kR=cl(o.kR,-1,1);p=o}return p}
function exprAt(ks,k){let e={...DE,...ks[0][2]};for(const[t,,q]of ks.slice(1)){if(k<t)break;const n={...DE,...q},u=ease((k-t)/.16),o={};for(const c of new Set([...Object.keys(e),...Object.keys(n)]))o[c]=typeof n[c]=='number'&&c in DE?lp(e[c],n[c],u):u>=.5?n[c]:e[c];if(q.eye!=e.eye&&u<.9&&u>.2&&!q.eye)o.eye='shut';e=o}return e}
const B9=ACT[9].b,TRK={
 0:()=>[[0,{hL:[-150,20],hR:[150,20]},EX.neutral],[.02,{hR:[232,-320],HR:'three',eR:1,wR:6,tilt:-4,shR:8},{...EX.neutral,arch:8,lu:.3}],[cp(0,2)-.12,ACT[0].b,EX.smug]],
 1:()=>[[0,ACT[1].a,ACT[1].ea],[cp(1,2)+.08,ACT[1].b,ACT[1].eb]],
 2:()=>[[0,{},EX.neutral],[.4,{},EX.sarcastic]],
 3:()=>[[0,{...ACT[3].b,fL:[-62,268],fR:[62,268],hL:[-150,-440],hR:[165,-436],lean:0,nod:0},EX.shock],[.55,{...ACT[3].b,fL:[-100,268],fR:[100,268]},EX.shock],[1.25,ACT[3].b,EX.strain]],
 4:()=>[[0,{hR:[176,-400],HR:'fist'},{...EX.strain,sweat:0}],[.55,{hR:[176,-400],HR:'open'},EX.dead],[cp(4,1)+.3,ACT[4].b,EX.dead]],
 5:()=>[[0,{hL:[-120,20],hR:[120,20]},EX.neutral],[cp(5,2)+.02,{...ACT[5].b},{...EX.annoyed,vein:0}],[cp(5,2)+.8,{...ACT[5].b,tilt:9},EX.annoyed]],
 '5boss':()=>[[0,{hL:[-190,20],hR:[190,10],HL:'fist',HR:'relax'},{...EX.brag,m:'smile'}],[cp(5,2)-.42,{lean:7,tilt:6,turn:.5,hL:[-190,20],HL:'fist',wL:40,hR:[250,-180],HR:'relax',eR:1,wR:55},EX.brag]],
 6:()=>[[0,{...ACT[6].b,tilt:0,nod:0},{...EX.villain,glint:1}],[cp(6,1)-.05,ACT[6].b,EX.villain]],
 7:()=>[[0,{...ACT[7].b,shL:0,shR:0,tilt:0,lean:0,nod:0},EX.shock],[.42,ACT[7].b,EX.cry]],
 8:()=>[[0,{...ACT[8].b,hL:[-92,-20],hR:[92,-20],shL:6,shR:6,tilt:0},{...EX.scared,wet:0,sweat:0}],[.3,ACT[8].b,EX.scared]],
 9:()=>[[0,{hL:[-150,0],hR:[150,0]},EX.neutral],[.25,B9,{...EX.neutral,m:'smile'}],[cp(9,1)+.02,{...B9,tilt:12},ACT[9].eb]],
 '9nong':()=>[[0,{lean:0,tilt:3,shL:8,shR:8,hL:[-60,20],HL:'fist',hR:[84,18],HR:'fist',fL:[-40,372],fR:[40,372]},{...EX.scared,wet:0,sweat:1}],[.42,{lean:6,tilt:8,turn:-.4,shL:20,shR:20,hL:[-60,20],HL:'fist',hR:[84,18],HR:'fist',fL:[-40,372],fR:[40,372]},EX.scared]]};
function A3(i,who){const ch=who||ACT[i].ch,ks=TRK[i+(who||'')](),p=poseAt(ks,K),q=poseAt(ks,K-.11),q2=poseAt(ks,K-.2),e=exprAt(ks,K);
 const br=sn(2.6,1,who?1.3:0);p.shL+=br*3;p.shR+=br*3;p.lean+=sn(1.7,.7,who?2:0);
 const main=i==5?(who=='boss'?K>cp(5,2)-.1:!who&&K<cp(5,2)-.1):i==7?0:!who;
 if(main){p.tilt+=sn(3.1,1.6)+MO*2.2;p.nod+=MO*.45}
 p.hair+=cl((q.tilt+q.lean*.6-p.tilt-p.lean*.6)*2.2,-22,22)+sn(2.6,2);p.lan+=cl((q2.lean-p.lean)*5+(q.hR[0]-p.hR[0])*.05,-26,26)+sn(2.2,2);
 if(i==5||i==9){const h=i==5?[cp(5,2),cp(5,2)+.36]:[.62];const d=h.reduce((s,t)=>s+pk(K-t+.1,.2),0);if((i==5&&who)||(i==9&&!who))p.hR=[p.hR[0],p.hR[1]-60*h.reduce((s,t)=>s+pk(K-t+.22,.22),0)];else{p.shL-=24*h.reduce((s,t)=>s+pk(K-t,.22),0);p.tilt+=3*h.reduce((s,t)=>s+pk(K-t-.04,.24),0)}}
 if(i==6&&K>1)p.hR=[p.hR[0]+sn(3.4,26),p.hR[1]+sn(6.8,5)];
 if(i==7){p.shL+=Math.abs(sn(8,9));p.shR+=Math.abs(sn(8,9));p.nod+=sn(8,.3)}
 if(i==8||(i==9&&who)){const j=sn(46,2.6);p.hL=[p.hL[0]+j,p.hL[1]];p.hR=[p.hR[0]+j,p.hR[1]];p.tilt+=sn(40,.5)}
 if(i==3){const j=sn(38,ram(1.1,.4)*4);p.hL=[p.hL[0]+j,p.hL[1]];p.hR=[p.hR[0]+j,p.hR[1]]}
 if(main&&MO>.07){e.m='talk';e.mo=MO;e.mw=MW}
 if(BK&&!e.eye&&!(e.ps<.6))e.eye='shut';
 return{...fig(ch,p,e),e}}
const ZM=[[1.03,1.11],[1.05,1.05],[1.04,1.16],[1.75,1.03],[1.04,1.04],[1.04,1.04],[1.03,1.12],[1.42,1.03],[1.03,1.13],[1.04,1.04]],CY=[1000,960,930,1560,1150,1100,1000,1250,1000,1100],PX={5:[14,-14],9:[14,-14]},CPY=[0,1790,1740,1790,300,1700,250,220,260,1700];
function endcard(h){const st=h-.55;let o=R2(0,0,1080,1920,'#10131f');const sh=st>0&&st<.18?Math.sin(st*90)*14*(1-st/.18):0;o+=g(540+sh,840,1.9*(.85+.15*back((h-.12)/.25)),-4,h>.12?envl(0,0,1,0,'ลาออก v.1'):'');
 if(st>=0)o+=g(540+sh,860,lp(2.1,1,cl(st/.07)),-14,`<rect x=-330 y=-100 width=660 height=190 rx=22 fill="#10131f" fill-opacity=".72" stroke="${R}" stroke-width=18 /><text y=38 font-size=118 text-anchor=middle fill="${R}">ไม่อนุมัติ</text>`);
 if(st>.3)o+=g(540,1330,.85+.15*back((st-.3)/.25),0,T(0,0,84,'ลาออกพรุ่งนี้',Y,N,20));return o}
function render3(t){const f=Math.min(D3.N-1,Math.floor(t*30+.001)),ct=D3.cut;let i=9;while(t<ct[i])i--;K=t-ct[i];TT=t;DU=(ct[i+1]??D3.hit)-ct[i];MO=D3.env[f]||0;MW=D3.wid[f]||1;BK=((t+.7)%2.7)<.12;UID=0;RS=7+i;let o;
 if(t>=D3.hit)o=endcard(t-D3.hit);else{o=SC[i]();const u=ease(K/(i==3?DU*.85:i==7?.95:DU)),z=lp(...ZM[i],u);let sx=PX[i]?lp(...PX[i],u):0,sy=0;const sk=i==4?K-.02:i==1?K-cp(1,2):i==7?K:9;if(sk>0&&sk<.3){const a=(.3-sk)*70;sx+=Math.sin(sk*75)*a*.5;sy=Math.cos(sk*62)*a;o=R2(-60,-60,1200,2040,N)+o}
 const zz=Math.max(z,sk>0&&sk<.3?1.04:0);o=g(540*(1-zz)+sx,CY[i]*(1-zz)+sy,zz,0,o);
 for(const c of D3.cap)if(c.i==i&&i&&t>=c.a&&t<c.b&&!(i==5&&c.j==2)&&!(i==9&&c.j==1)){const L=c.x.length>13?84:100;o+=g(540,CPY[i],.88+.12*back((t-c.a)/.16),0,T(0,0,L,c.x,c.h?(i==7?R:Y):C,i==7&&c.h?C:N,28))}}
 document.getElementById('s').innerHTML=DEF+o}
'''
an=an[:an.rindex('</script>')]
open('ep3a.html','w').write(an+rig+s+'</script>');open('e3/chk.js','w').write((an+rig+s).split('<script>',1)[1] if '<script>' in an else '')
r=open('r2.js').read().replace("d2.json","d3.json").replace("f2","f3").replace("anim.html","ep3a.html").replace("window.D2=JSON.parse(d);init()","D3=JSON.parse(d);").replace("render2","render3").replace("`q$","`e3/q$")
open('e3/../r3.js','w').write(r)
