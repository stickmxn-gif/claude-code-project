import re
css=re.search(r"css='''(.*?)'''",open('../sheet.py').read(),re.S).group(1).replace('url(fnt','url(../fnt')+'.st{display:flex;gap:16px;align-items:center;margin-top:18px}.st img{width:112px;height:199px;border:3px solid #25304A;border-radius:10px}.st i{font-style:normal;color:#EF5B3F;font-size:32px}.st div{font-size:23px;line-height:1.45;flex:1}.q{font-size:38px;margin:10px 0 2px}.e{margin-bottom:10px}dl{gap:6px 18px;font-size:25px}'
s=open('site/shots.js').read();D=[[re.search(k+r":'(.*?)'",x).group(1) for k in('q','voice',r'cam',r'sfx',r',pose',r'face')]+[float(re.search(r",d:([\d.]+)",x).group(1))] for x in re.split(r"\n\{(?=q:)",s)[1:]]
assert len(D)==23;t=0
for p in range(4):
    b='';R=range(p*6,min(23,p*6+6))
    for i in R:
        q,v,c,x,po,f,d=D[i];b+=f'<div class=r><img src="t{i}_key.png"><div class=d><div class=t><b>{i+1}</b><span>{t:.1f}–{t+d:.1f} วิ</span></div><div class=q>{q if q[0]==chr(34) else "“"+q+"”"}</div><div class=e>เสียง: {v}</div><dl><dt>กล้อง</dt><dd>{c}</dd><dt>ท่าทาง</dt><dd>{po}</dd><dt>สีหน้า</dt><dd>{f}</dd><dt>SFX</dt><dd>{x}</dd></dl><div class=st><img src="t{i}_0.05.png"><i>→</i><img src="t{i}_0.45.png"><i>→</i><img src="t{i}_0.95.png"></div></div></div>';t+=d
    open(f'h{p}.html','w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><header><h1>EP.6 คนที่สิบสาม</h1><p>สตอรี่บอร์ด 3D แผ่น {p+1}/4 · ช็อต {p*6+1}–{R[-1]+1} · 9:16 · เลนส์กว้าง กล้องเคลื่อนตลอด</p></header>{b}')
print(round(t,1))
