import json,os
from ed import ed
ed('site/stage.js',[("cam.fov=f*(1-.13*z);","cam.fov=f*(1-.13*z)*(1-.1*Math.max(0,u-1));")])
ed('v.html',[("S.draw(Math.min(1,k/D.n[i]),n/30)","S.draw(k/D.n0[i],n/30)")])
D=json.load(open('t6.json'));os.makedirs('f2',exist_ok=True)
for i in range(23):
    for k in range(D['n0'][i]):
        a=f"f/{D['c0'][i]+k:04d}.jpg";b=f"f2/{D['c'][i]+k:04d}.jpg"
        if not os.path.exists(b):os.link(a,b)
s=open('rw.cjs').read().replace("`f/${","`f2/${").replace("mkdirSync('f'","mkdirSync('f2'");open('rw.cjs','w').write(s)
s=open('mix6.py').read()
def R(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
R("mus*=db(5 if not glob.glob('v/*.wav') else 0);y=z*db(3)+mus","""vo=np.load('voice.npy');vo=np.pad(vo,(0,max(0,len(z)-len(vo))))[:len(z)]
n=960;ve=np.sqrt(np.pad(vo,(0,-len(vo)%n)).reshape(-1,n)**2).max(1);ve=np.array([ve[max(0,k-6):k+9].max() for k in range(len(ve))]);ve=np.convolve(ve,np.ones(7)/7,'same');q=np.clip(ve/.07,0,1)
E=lambda d:np.interp(np.arange(len(z)),np.arange(len(q))*n+n/2,1-d*q)
mus*=db(-.5)*E(.45);z*=db(-1)*E(.5);y=vo*db(3.5)+mus+z""")
R("L=[n/30 for n in D['n']]","L=[n/30 for n in D['n']]")
open('mix6v.py','w').write(s.replace('mix6.wav','mix6v.wav'))
s=open('caps.cjs').read();i=s.index('const P=');j=s.index('(async');s=s[:i]+"const V=JSON.parse(fs.readFileSync('vcap.json'));\n"+s[j:]
i=s.index('for(let i=0;i<23;i++)');j=s.index("await dr('ลองนับ")
s=s[:i]+"for(let k=0;k<V.length;k++){const[i,a,b,t,h]=V[k],n=`cap/v${k}.png`;await dr(t,t.length>21?84:t.length>15?98:114,h?'#F2B632':'#FFF6E3',n,28);C.push({f:n,a,b,y:1690})}\n"+s[j:]
open('capsv.cjs','w').write(s)
s=open('comp.py').read().replace("f'f/{n","f'f2/{n");open('compv.py','w').write(s)
