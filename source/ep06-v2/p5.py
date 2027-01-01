from ed import ed
import re
ed('site/shots.js',[("at(pc(2.6,5.6)),at(pc(-2.6,5.2))","pc(3.2,5.6),pc(-3,5.2)"),
("{bg:Y,fg:R,size:.75}),0,1.25,Z+.2","{bg:Y,fg:R,size:.75}),-.85,1.7,Z+.2"),
("[-.15,1.9,1.0],50,0],[.68,","[-.15,1.9,1.0],50,0],[.54,[4.0,3.0,-.7],[0,1.9,.6],50,.02,0,'lin'],[.68,"),
("[4.15,9,'steam',.45,-.1,.36]","[4.15,9,'steam',.8,-.25,.36]")])
K=[.3,.84,.9,.84,.84,.84,.84,.84,.34,.34,.6,.24,.5,.5,.84,.5,.84,.5,.25,.33,.45,.95,.42]
s=open('r.cjs').read();s=re.sub(r'KEY=\[.*?\]','KEY='+str(K),s);open('r.cjs','w').write(s)
src=open('site/shots.js').read();D=[float(x) for x in re.findall(r"face:'[^']*',d:([\d.]+)",src)];print(len(D),sum(D))
h=open('site/index.html').read();h=re.sub(r'ประมาณ \d+ วินาที',f'ประมาณ {round(sum(D))} วินาที',h);open('site/index.html','w').write(h)
