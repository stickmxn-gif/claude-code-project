import json,html
M=json.load(open('meta.json'));D=json.load(open('../e7/t6.json'));c=D['c']
T=[round(c[m['i']]/30+m['t'],2) for m in M]+[round(c[-1]/30,2)];json.dump(T,open('T.json','w'))
css='''@font-face{font-family:M;font-weight:600;src:url(mitr-thai-600-normal.woff2);unicode-range:U+0E00-0E7F}@font-face{font-family:M;font-weight:600;src:url(mitr-latin-600-normal.woff2)}*{box-sizing:border-box}body{margin:0;width:1500px;background:#F1E4CB;color:#45210F;font:600 17px/1.5 M;padding:44px 40px}h1{font-size:46px;margin:0;line-height:1.2}.s{font-size:20px;color:#8A5636;margin:4px 0 26px}.g{display:grid;grid-template-columns:repeat(5,1fr);gap:26px 20px}.c img{width:100%;display:block;border-radius:10px}.h{display:flex;justify-content:space-between;align-items:baseline;margin:8px 0 2px}.n{font-size:25px;color:#C0392B}.t{color:#8A5636}.q{font-size:18px;line-height:1.35;margin-bottom:5px}.a{font-size:16px;color:#5E3A26}.a b{color:#2B7C3A}'''
W=15
for p in range(3):
    o=f'<meta charset=utf-8><style>{css}</style><h1>EP.7 วันพุธหายไป</h1><div class=s>สตอรี่บอร์ด 2D · คัต {p*W+1}–{min(len(M),p*W+W)} จาก {len(M)} · ความยาวเรื่อง {T[-1]:.0f} วินาที</div><div class=g>'
    for k in range(p*W,min(len(M),p*W+W)):
        m=M[k];e=html.escape;o+=f'<div class=c><img src="o/n{k}.jpg"><div class=h><span class=n>{k+1}</span><span class=t>{T[k]:.1f}–{T[k+1]:.1f} วิ</span></div><div class=q>{e(m["cap"])}</div><div class=a><b>กล้อง</b> {e(m["cam"])}</div><div class=a><b>ท่าทาง</b> {e(m["act"])}</div></div>'
    open(f'h{p}.html','w').write(o+'</div>')
