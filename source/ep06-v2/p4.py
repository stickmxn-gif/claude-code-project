from ed import ed
import re
ed('site/shots.js',[(",at(label('ประตูอัตโนมัติ',1.6,.32,{bg:'#2F6FD0',fg:'#fff',size:.75}),0,3.8,.22)",""),("at(h,.55+.03*sn(t*9)","at(h,.3+.03*sn(t*9)"),
("export const E=[","const _=(k,a)=>a.split(' ').map(e=>k+'_'+e);\nexport const E=[..._('ning','stare scared neutral proud huh dead sigh done shock happy sleepy shout love'),..._('nong','happy smug brag proud scared creepy neutral glare annoyed shock stare'),..._('boss','happy smug brag proud scared villain annoyed shock glare stare')];\nconst E0=[")])
s=open('site/shots.js').read();i=s.index('const E0=[');j=s.index('\n',i);s=s[:i]+s[j+1:];open('site/shots.js','w').write(s)
ed('site/kit.js',[("const was=fm.map;fm.map=tex[n+v]||tex[n];","const was=fm.map;fm.map=tex[n+v]||tex[n];if(!fm.map)console.error('missing face '+n);")])
K=[.8,.97,.4,.95,.75,.95,.95,.7,.4,.9,.5,.8,.7,.9,.3,.95,.95,.5,.3,.9,.4,.95,.25]
ed('r.cjs',[("u=+a[0]","KEY="+str(K)+",u=a[0]"),("[k,u]);await","[k,u=='key'?KEY[k]:+u]);await")])
h=open('../e5/site/index.html').read()
def r(a,b):
    global h
    assert h.count(a)>=1,a;h=h.replace(a,b)
r('ถอนหายใจแล้วตัวลอย สตอรี่บอร์ด 3D','คนที่สิบสาม สตอรี่บอร์ด 3D')
r('about a world where every sigh makes you float. Fifteen toon-shaded','about an office of twelve people where everyone counts thirteen. Twenty-three wide-lens')
r('<h1>ถ้าถอนหายใจแล้วตัวลอย</h1>','<h1>คนที่สิบสาม</h1>')
r('EP.5 ช่องลาออกพรุ่งนี้ · 15 ช็อต ประมาณ 62 วินาที','EP.6 ช่องลาออกพรุ่งนี้ · 23 ช็อต ประมาณ DUR วินาที')
r('Array(15)','Array(23)');r('<div id="vig"></div><div id="alt"></div>','');r("$('alt').textContent=s.alt;",'');r('>เบลอหน้า-หลัง<','>เลนส์กว้าง<')
h=re.sub(r'#vig\{.*?#alt:empty\{display:none\}\n','',h,flags=re.S)
r('Math.min(devicePixelRatio,2)','Math.min(devicePixelRatio,1.5)');r('o.minDistance=2','o.minDistance=.6')
src=open('site/shots.js').read();D=[float(x) for x in re.findall(r"face:'[^']*',d:([\d.]+)",src)];assert len(D)==23;print(sum(D))
r('DUR',str(round(sum(D))));open('site/index.html','w').write(h)
t=open('sheet.py').read()
i=t.index('assert len(D)');t=t[:i]+'''assert len(D)==23;t=0
for p in range(4):
    b='';R=range(p*6,min(23,p*6+6))
    for i in R:
        q,v,c,x,po,f,d=D[i];b+=f'<div class=r><img src="t{i}_key.png"><div class=d><div class=t><b>{i+1}</b><span>{t:.1f}–{t+d:.1f} วิ</span></div><div class=q>{q if q[0]==chr(34) else "“"+q+"”"}</div><div class=e>เสียง: {v}</div><dl><dt>กล้อง</dt><dd>{c}</dd><dt>ท่าทาง</dt><dd>{po}</dd><dt>สีหน้า</dt><dd>{f}</dd><dt>SFX</dt><dd>{x}</dd></dl><div class=st><img src="t{i}_0.05.png"><i>→</i><img src="t{i}_0.45.png"><i>→</i><img src="t{i}_0.95.png"></div></div></div>';t+=d
    open(f'h{p}.html','w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><header><h1>EP.6 คนที่สิบสาม</h1><p>สตอรี่บอร์ด 3D แผ่น {p+1}/4 · ช็อต {p*6+1}–{R[-1]+1} · 9:16 · เลนส์กว้าง กล้องเคลื่อนตลอด</p></header>{b}')
print(round(t,1))
'''
open('sheet.py','w').write(t)
c=open('sh.cjs').read().replace('[0,1,2]','[0,1,2,3]').replace('ep05','ep06');open('sh.cjs','w').write(c)
