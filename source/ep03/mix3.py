import subprocess,json,sys;sys.path.insert(0,'e3')
import numpy as np, music as M
SR=48000;PICK=json.load(open('e3/pick.json'))
def load(p):
    b=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout;return np.frombuffer(b,np.float32).copy()
db=lambda x:10**(x/20)
def rms(x):
    q=x[:len(x)//960*960].reshape(-1,960);e=(q**2).mean(1);e=e[e>e.max()*.01];return e.mean()**.5
KEEP=.13  # longest pause left inside a line
def tighten(x):
    h=480;q=x[:len(x)//h*h].reshape(-1,h);e=np.sqrt((q**2).mean(1));loud=e>max(.004,e.max()*.035);ix=np.where(loud)[0];a,b=max(0,ix[0]-3),min(len(e),ix[-1]+7)
    keep=[];run=[]
    for k in range(a,b):
        if loud[k]:
            if len(run)*h/SR>KEEP:
                n=int(KEEP*SR/h);run=run[:n//2+1]+run[-(n//2+1):]
            keep+=run+[k];run=[]
        else:run.append(k)
    keep+=run
    out=[];segs=[];s=keep[0];p=s
    for k in keep[1:]+[None]:
        if k!=p+1 if k is not None else True:
            segs.append((s,p+1));s=k
        p=k if k is not None else p
    mp=[];pos=0
    for s,e2 in segs:
        z=x[s*h:e2*h].copy();n=min(200,len(z)//2);z[:n]*=np.linspace(0,1,n);z[-n:]*=np.linspace(1,0,n);mp.append((s*h/SR,e2*h/SR,pos/SR));out.append(z);pos+=len(z)
    def tm(t):
        for s,e2,q in mp:
            if t<s:return q
            if t<=e2:return q+t-s
        return pos/SR
    return np.concatenate(out),tm
tgt=[-18.5,-18.5,-18.5,-17.5,-20,-18,-19,-18,-20,-19]
pre=[.08,.08,.06,.30,.12,.08,.62,.12,.18,.10]; tail=[.12,.22,.12,.18,.30,.22,.28,.42,.42,2.55]
s=[];L=[];TM=[];cut=[];pos=0
for i in range(10):
    x,tm=tighten(load(f"e3/v/{i}_{PICK[i]}.mp3"));x*=db(tgt[i])/rms(x);cut.append(pos);a=pos+pre[i];s.append((a,a+len(x)/SR));L.append(x);TM.append(tm);pos=s[i][1]+tail[i]
cut[0]=0;T=pos;y=np.zeros(int(T*SR)+10)
for (a,b),x in zip(s,L):k=int(a*SR);y[k:k+len(x)]+=x[:len(y)-k]
al=[json.load(open(f"e3/v/{i}_{PICK[i]}.json"))["alignment"] for i in range(10)]
ct=lambda i,c:s[i][0]+TM[i](al[i]["character_start_times_seconds"][c])
PH=[["สามสัญญาณ","ว่าหัวหน้าแม่ง","ไว้ใจมึงมาก"],["ข้อแรก","วันอาทิตย์","แม่งก็ยังทัก"],["คิดถึงกู","ขนาดนั้นเลย?"],["ข้อสอง","งานคนอื่น","ก็โยนมาให้มึง"],["เออ","กูเก่งไง"],["ข้อสาม","มันบอก","ทำเหมือนเป็น"],["ได้","กูจัดให้"],["กูไล่แม่งออกเลย"],["พี่","หนูลาออกนะ"],["น้องคะ","เราอยู่กัน"]]
SHOW={"สามสัญญาณ":"3 สัญญาณ","เออ":"เออ...","ได้":"ได้...","พี่":"พี่...","น้องคะ":"น้องคะ...","มันบอก":"มันบอก..."}
cap=[]
for i,ps in enumerate(PH):
    tx="".join(al[i]["characters"]);st=[ct(i,tx.index(p))-.03 for p in ps];st[0]=s[i][0]-.03;st.append(s[i][1]+.15)
    for j,p in enumerate(ps):cap.append(dict(i=i,j=j,a=round(float(st[j]),3),b=round(float(st[j+1]),3),x=SHOW.get(p,p),h=j==len(ps)-1))
C=lambda i,j:[c for c in cap if c['i']==i and c['j']==j][0]['a']
N=int(T*30);env=[];wid=[];pe=0;pw=1
for k in range(N):
    t=k/30;v=0;W=1
    for i,(a,b) in enumerate(s):
        if a<=t<b:
            r=float(np.sqrt((y[int(t*SR):int((t+1.4/30)*SR)]**2).mean()+1e-12));v=min(1,r/(db(tgt[i])*1.5));v=0 if v<.08 else v**.7;c=' '
            for q in range(len(al[i]["characters"])):
                if ct(i,q)<=t:c=al[i]["characters"][q]
            if c in 'โออูุวู':W=.62
            elif c in 'ีิึืเแ':W=1.2
            if c in 'มบพปผภ':v*=.25
            elif c in 'ีิูุึื':v*=.65
    pe=pe*.35+v*.65;pw=pw*.5+W*.5;env.append(round(pe if pe>.06 else 0,3));wid.append(round(pw,3))
hit=s[9][1]+.75
json.dump(dict(s=[[float(a),float(b)] for a,b in s],cut=[float(c) for c in cut],T=T,N=N,env=env,wid=wid,cap=cap,hit=hit),open('d3.json','w'),ensure_ascii=False)
# music, one mood per shot
mus=np.zeros(len(y)+SR*3);D=[(cut[i+1] if i<9 else hit)-cut[i] for i in range(10)];boss=C(1,2)-cut[1]
F=[M.march,M.beach(boss),M.sly,M.climb,M.drained,M.corporate,M.villain,M.sorrow,M.tense(s[8][1]-cut[8]),M.family(D[9])]
G=[-27,-27,-28,-27,-28,-28,-25,-27,-31,-26]
for i in range(10):
    z=M.section(D[i],F[i]);z*=db(G[i])/rms(z);k=int(cut[i]*SR);mus[k:k+len(z)]+=z
mus=M.reverb(mus);t=np.arange(int(1.6*SR))/SR;b=(np.sin(2*np.pi*(38*t+4*(1-np.exp(-t*14))))*np.exp(-t*2.6)+M.organ(38,1.6)*.25*np.exp(-t*2))*.55;k=int(hit*SR);mus[k:k+len(b)]+=b[:len(mus)-k]
mus=mus[:len(y)]
# duck under the voice
n=960;ve=np.sqrt(np.pad(y,(0,-len(y)%n)).reshape(-1,n)**2).max(1);ve=np.convolve(ve,np.ones(9)/9,'same');du=1-.42*np.clip(ve/.12,0,1);mus*=np.interp(np.arange(len(y)),np.arange(len(du))*n+n/2,du)
z=y+mus
def add(k,at,lv,end=None,fo=.12):
    x=load(f"e3/fx/{k}.mp3");q=np.where(np.abs(x)>np.abs(x).max()*.08)[0];x=x[max(0,q[0]-300):];x*=db(lv)/rms(x)
    if end:x=x[:int((end-at)*SR)]
    m=min(len(x),int(fo*SR));x[-m:]*=np.linspace(1,0,m);i=max(0,int(at*SR));x=x[:len(z)-i];z[i:i+len(x)]+=x
c=cut;S=lambda i:s[i][0];E=lambda i:s[i][1]
add('fanfare',0,-29,c[1],.2);add('clap',C(0,2)+.2,-31,c[1])
add('waves',c[1],-33,c[3]);add('splash',C(1,2)-.05,-23,c[2]+.3,.3);add('drip',E(2)-.02,-22)
add('folders',c[3],-28,c[4]);add('crash',c[4]-.08,-24,c[4]+.8,.4);add('whistle',E(4)-.05,-28,c[5]+.1)
for d in(0,.36):add('pat',C(5,2)+d,-24)
add('sparkle',E(5)-.05,-25);add('creak',c[6],-25,c[6]+.75);add('purr',C(6,1)+.25,-29,c[7])
add('thunder',c[7],-22,c[8],.4);add('rain',c[7],-30,c[8]);add('clock',c[8],-31,c[9]);add('poof',C(9,1)-.05,-24);add('stamp',hit+.55,-17)
G=1.62;z=z*G
p=np.abs(z);n=240;p=np.pad(p,(0,-len(p)%n)).reshape(-1,n).max(1);g=np.minimum(1,.84/np.maximum(p,1e-6));g=np.minimum.reduce([np.roll(g,k) for k in range(-4,5)]);g=np.convolve(np.pad(g,4,mode='edge'),np.ones(9)/9,'valid')
z=np.clip(z*np.interp(np.arange(len(z)),np.arange(len(g))*n+n/2,g),-.87,.87)
for nme,q in(('mix3.wav',z),('bgm3.wav',mus*2.5)):subprocess.run(["ffmpeg","-nostdin" if 0 else "-hide_banner","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-",nme],input=q.astype(np.float32).tobytes(),check=True)
print('T',round(T,2),'cuts',[round(x,2) for x in c]);print([(round(a,2),round(b,2)) for a,b in s]);print([(q['a'],q['x']) for q in cap])
