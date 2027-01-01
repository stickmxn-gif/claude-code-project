import json,numpy as np
v=np.load('../e7/voice.npy');n=1600;m=len(v)//n;a=np.sqrt((v[:m*n].reshape(m,n)**2).mean(1));a=np.clip(a/np.percentile(a[a>.01],85),0,1);a[a<.07]=0
json.dump([round(float(x),2) for x in a],open('amp.json','w'))
def ed(src,dst,L):
    s=open(src).read()
    for x,y in L:
        assert x in s,(src,x[:80]);s=s.replace(x,y)
    open(dst,'w').write(s)
ed('kit.js','k2.js',[("return z[0]>=z[1]?c[0]:c[1]","const w=.5+.5*Math.tanh((z[0]-z[1])/38);return{e:[0,1].map(i=>c[0].e[i]*w+c[1].e[i]*(1-w)),w:c[0].w}"),
("let U=0;","let U=0,G=0,AM=0,CZ=0,CX=0;const sn=Math.sin;"),
("if(typeof e=='string')e=EX[e];const c=LK[k];P={","if(typeof e=='string')e=EX[e];e={...e};const c=LK[k];P={"),
("wL:0,wR:0,...P};","wL:0,wR:0,...P};{const h=(P.id??0)*1.9+k.charCodeAt(0)*1.3,s=P.still?.25:1;P.len=196+3.5*s*sn(G*3.1+h);P.tilt=(P.tilt||0)+1.3*s*sn(G*1.9+h);P.sway=(P.sway||0)+4*s*sn(G*2.4+h);P.hL=[P.hL[0],P.hL[1]+3*s*sn(G*3.1+h-.6)];P.hR=[P.hR[0],P.hR[1]+3*s*sn(G*3.1+h-.9)];const b=(G*1.05+h*.41)%2.6;if(!e.nb&&b<.17&&e.lu!=null)e.lu+=(1.02-e.lu)*(1-Math.abs(b-.085)/.085)}"),
("const L=P.lean*rd,len=196,","const L=P.lean*rd,len=P.len,"),
("return{flat:","if(m=='talk'){const o=e_.mo||0;if(o<.1)return L(`M${x-20} ${y-3}Q${x} ${y+6} ${x+20} ${y-3}`);const w=20+10*o,h=6+32*o;return bx(`M${x-w} ${y-6}Q${x} ${y-12} ${x+w} ${y-6}Q${x+w} ${y+h} ${x} ${y+h}Q${x-w} ${y+h} ${x-w} ${y-6}Z`,teeth(y-30,28)+tg(y+h))}return{flat:"),
("function mouth(m,x,y){","function mouth(m,x,y,e_={}){"),
("mouth(e.m,X*.15,102)","(e.mo!=null&&e.m!='talk'?`<g transform=\"translate(0 ${102-102*(.45+.65*e.mo)}) scale(1 ${.45+.65*e.mo})\">${mouth(e.m,X*.15,102)}</g>`:mouth(e.m,X*.15,102,e))"),
("M${x-34} ${y}q9 -13 17 0t17 0t17 0t17 0","M${x-34} ${y}q9 ${13*sn(G*26)} 17 0t17 0t17 0t17 0"),
("g(x,y,z,x>0?-10:10,p('M0 -40C24","g(x,y+((G*70+x)%60+60)%60-20,z,x>0?-10:10,p('M0 -40C24"),
("g(c.gl?104:98,-112,1,8,","g(c.gl?104:98,-112,1+.18*sn(G*16),8,"),
("const EAR=(d=0)=>[-1,1].map(s=>g(s*92,-140,1,s*(18+d*88),","const EAR=(a=0,b=a,h=1)=>h<.02?'':[-1,1].map(s=>g(s*92,-132,[1,h],s*(18+(s<0?a:b)*88),"),
])
ed('sets.js','s2.js',[
("const gg=(o,a='#6FA35A',b='#8F8B84')=>o.g===0?b:a;","const mix=(a,b,k)=>{k=cl(k);if(k==0)return a;if(k==1)return b;const h=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),A=h(a),B=h(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('')};const gg=(o,a='#6FA35A',b='#8F8B84',z=0)=>mix(b,a,typeof o.g=='function'?o.g(z):o.g??1);"),
("Q${x+w-4} ${y+h*.5} ${x+w-26} ${y+h+4}H","Q${x+w-4+9*sn(G*1.6)} ${y+h*.5} ${x+w-26+15*sn(G*1.6-.7)} ${y+h+4}H"),
("Q${x+4} ${y+h*.5} ${x+26} ${y+h+4}H","Q${x+4+9*sn(G*1.5+1)} ${y+h*.5} ${x+26+15*sn(G*1.5+.3)} ${y+h+4}H"),
("[m*6,.68,.06]]","[m*6,.68,.06],[Math.floor(G*2)*6,.74,.028]]"),
("Q${a-26} -110 ${a*1.1} ${","Q${a-26} -110 ${a*1.1+8*sn(G*1.9+a)} ${"),
("g(-88,-140,1,-22,","g(-88,-140,1,-22-16*Math.max(0,sn(G*7))**4,"),("g(88,-140,1,22,","g(88,-140,1,22+16*Math.max(0,sn(G*7+.6))**4,"),
(".map((x,i)=>ln(`M${x} 560V",".map((x,i)=>`<g transform=\"rotate(${5*sn(G*2.3+i)} ${x} 560)\">`+ln(`M${x} 560V"),
("r(x-16,620,32,76,'#8C7C6A',8))).join('')","r(x-16,620,32,76,'#8C7C6A',8))+'</g>').join('')"),
("""bl(8,ln(`M${x-30} ${y-150}q-26 -50 0 -100t0 -100M${x+40} ${y-150}q-26 -50 0 -100t0 -100`,'#FFF9E8',18,'opacity=".6"'))""","bl(9,[0,1,2,3,4].map(i=>{const k=(G*.55+i/5)%1;return el(x-20+(i%2)*40+22*sn(G*2+i),y-140-k*260,24+k*44,20+k*34,'#FFF9E8',`opacity=\"${.6*(1-k)}\"`)}).join(''))"),
("y=y0+4*d*t*(1-t);","y=y0+4*d*t*(1-t)+7*sn(G*2.2+i*.7);"),("M${x-34} ${y}H${x+34}L${x} ${y+74}Z`,['#D8","M${x-34} ${y}H${x+34}L${x+9*sn(G*3+i)} ${y+74}Z`,['#D8"),
(".forEach(([x,y,c])=>s+=",".forEach(([x,y,c],i)=>{x+=12*sn(G*1.5+i*2);y+=10*sn(G*1.9+i);s+="),("el(x-22,y-30,14,22,'#fff','opacity=\".5\"'));return s};","el(x-22,y-30,14,22,'#fff','opacity=\".5\"')});return s};"),
("pj=(X,Y,Z)=>[540+X*PF/Z,HY+Y*PF/Z]","pj=(X,Y,Z)=>{Z=Math.max(.3,Z-CZ);return[540+(X-CX)*PF/Z,HY+Y*PF/Z]}"),
("map(([x,y,k])=>el(x,y,150*k","map(([x,y,k])=>{x=(x+G*16*k+300)%1700-300;return el(x,y,150*k"),("el(x+60*k,y-26*k,90*k,34*k,o.cl||'#FFF8E6')).join('')","el(x+60*k,y-26*k,90*k,34*k,o.cl||'#FFF8E6')}).join('')"),
("k=PF/z/180;","k=PF/Math.max(.3,z-CZ)/180;if(z-CZ<.5)return;"),("el(u,v,R0,R0*.86,","el(u+6*sn(G*1.7+i+j),v+3*sn(G*2.1+j),R0,R0*.86,"),("['#9A968E','#87837C','#A5A19A','#7B7770'][j])","['#9A968E','#87837C','#A5A19A','#7B7770'][j],z)"),
("return a};\nconst CAR=","return a+(o.ped||'')};\nconst CAR="),
("pj(-.5,-3.9,z1*.85)],'#FFF2C4')","pj(-.5,-3.9,z1*.85)],i>=8-(o.lamp??9)&&!(i==5&&sn(G*31)>.6)?'#FFF2C4':'#2B4434')"),
("const BOX=(x,y,s,t,rr=0)=>","const BOX=(x,y,s,t,rr=0,mo)=>"),("tx(0,(t.length>1?12:44)+i*56,t.length>1?52:84,a,'#2B5E34')).join('')","tx(0,(t.length>1?12:44)+i*56,t.length>1?52:84,a,'#2B5E34')).join('')+(mo==null?'':g(0,-86,.9,0,mouth('talk',0,0,{mo})))"),
("f('M350 1120H730V1380H350Z',d[1])+r(350,836,380,290,'#8C95A0')+[0,1,2,3,4,5].map(i=>ln(`M350 ${870+i*46}H730`,'#747D88',6)).join('')","f(`M350 ${o.door||1120}H730V1380H350Z`,d[1])+r(350,836,380,(o.door||1120)-830,'#8C95A0')+[...Array(12).keys()].filter(i=>870+i*46<(o.door||1120)).map(i=>ln(`M350 ${870+i*46}H730`,'#747D88',6)).join('')"),
("el(-8,740,46,34,'#FFE7A8')","el(-8,740,46,34,sn(G*23)>.5?'#8F8468':'#FFE7A8')"),
("lb('M300 420Q300 250 190 190',64,SK)+ln('M176 172q16 -6 24 10'","lb(`M300 420Q${300+(TH[0]-190)*.3} ${TH[1]+60} ${TH[0]} ${TH[1]}`,64,SK)+ln(`M${TH[0]-14} ${TH[1]-18}q16 -6 24 10`"),
("const PHONE=","let TH=[190,190];const PHONE="),
("pj(2.05,1.6,1),pj(-2.05,1.6,1)]","pj(2.05,1.6,CZ+.4),pj(-2.05,1.6,CZ+.4)]"),("pj(d*2.05,1.6,1),pj(d*2.25,1.55,1)","pj(d*2.05,1.6,CZ+.4),pj(d*2.25,1.55,CZ+.4)"),
("pj(9,1.7,1),pj(-9,1.7,1)","pj(9,1.7,CZ+.4),pj(-9,1.7,CZ+.4)"),("pj(9,-4,1),pj(-9,-4,1)","pj(9,-4,CZ+.4),pj(-9,-4,CZ+.4)"),
])
L=open('s2.js').read().split('\n');open('s2.js','w').write('\n'.join(x for x in L if not x.startswith('const scene=')))
