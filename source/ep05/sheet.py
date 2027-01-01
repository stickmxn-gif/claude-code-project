import re
css=re.search(r"css='''(.*?)'''",open('../sheet.py').read(),re.S).group(1).replace('url(fnt','url(../fnt')+'.st{display:flex;gap:16px;align-items:center;margin-top:18px}.st img{width:112px;height:199px;border:3px solid #25304A;border-radius:10px}.st i{font-style:normal;color:#EF5B3F;font-size:32px}.st div{font-size:23px;line-height:1.45;flex:1}.q{font-size:38px;margin:10px 0 2px}.e{margin-bottom:10px}dl{gap:6px 18px;font-size:25px}'
s=open('site/shots.js').read();D=[[re.search(k+r":'(.*?)'",x).group(1) for k in('q','voice',r'cam',r'sfx',r',pose',r'face')]+[float(re.search(r",d:([\d.]+)",x).group(1))] for x in re.split(r"\n\{(?=q:)",s)[1:]]
assert len(D)==15;t=0
for p in(0,1,2):
    b=''
    for i in range(p*5,p*5+5):
        q,v,c,x,po,f,d=D[i];b+=f'<div class=r><img src="t{i}_1.png"><div class=d><div class=t><b>{i+1}</b><span>{t:.1f}–{t+d:.1f} วิ</span></div><div class=q>{q if q[0]==chr(34) else "“"+q+"”"}</div><div class=e>เสียง: {v}</div><dl><dt>กล้อง</dt><dd>{c}</dd><dt>SFX</dt><dd>{x}</dd><dt>สีหน้า</dt><dd>{f}</dd></dl><div class=st><img src="t{i}_0.png"><i>→</i><img src="t{i}_1.png"><div>{po}</div></div></div></div>';t+=d
    open(f'h{p}.html','w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><header><h1>EP.5 ถ้าถอนหายใจแล้วตัวลอย</h1><p>สตอรี่บอร์ด 3D แผ่น {p+1}/3 · ช็อต {p*5+1}–{p*5+5} · 9:16</p></header>{b}')
print(round(t,1))
