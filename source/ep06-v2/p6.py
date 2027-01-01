from ed import ed
import re,json
ed('site/kit.js',[("tex[n+v]||tex[n];if","tex[n+v]||tex[n]||tex[n.replace('neutral','annoyed')];if")])
src=open('site/shots.js').read();D=[float(x) for x in re.findall(r"face:'[^']*',d:([\d.]+)",src)]
sp=[1.15]*23
for i,v in {2:1.05,17:1.05,18:1.0,19:1.0,22:1.0,15:1.1,11:1.1,0:1.1}.items():sp[i]=v
n=[round(d/s*30) for d,s in zip(D,sp)];c=[sum(n[:i]) for i in range(24)];json.dump(dict(d=D,sp=sp,n=n,c=c),open('t6.json','w'));print(c[-1],c[-1]/30)
