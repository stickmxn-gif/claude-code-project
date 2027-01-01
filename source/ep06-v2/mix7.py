# EP.6 sound: one mood per shot + effects locked to the acting beats. Voice goes in later through v/*.wav
import sys,json,subprocess,glob;sys.path[:0]=['../e3','../e4','../e5']
import numpy as np,music as M
from music import *
from music4 import dread,chase,frozen,busy,tender
import music5 as Q
SR=48000;D=json.load(open('t6.json'));N=D['c'][-1];END=2.2;T=N/30+END;c=[x/30 for x in D['c']];sp=D['sp'];L=[n/30 for n in D['n']];r=np.random.default_rng(6)
def load(p):return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
db=lambda x:10**(x/20)
def rms(x):
    q=x[:max(1,len(x)//960)*960];q=np.pad(q,(0,-len(q)%960)).reshape(-1,960);e=(q**2).mean(1);return max(e[e>=e.max()*.01].mean()**.5,1e-6)
t_=lambda d:np.arange(int(d*SR))/SR
def nb(d,f0,f1,bw=.5):   # swept band noise
    t=t_(d);x=r.normal(size=len(t));p=2*np.pi*np.cumsum(np.geomspace(f0,f1,len(t)))/SR;l=M.lp(x,200+f0*bw*.3);return l*np.sin(p)
def swish(d=.28,a=500,b=3000):t=t_(d);return nb(d,a,b)*np.sin(np.pi*t/d)**2
def boom(d=1.6,f=40):t=t_(d);x=np.sin(2*np.pi*(f*t+5*(1-np.exp(-t*16))))*np.exp(-t*2.6);x[:len(x)//20]+=.25*r.normal(size=len(x)//20)*np.exp(-t[:len(x)//20]*60);return x
def sting(ms=(50,56,62,68),d=1.2):t=t_(d);y=sum(np.sign(np.sin(2*np.pi*440*2**((m-69)/12)*t))*.3+np.sin(2*np.pi*440*2**((m-69)/12)*t) for m in ms);return M.lp(y,2600)*np.exp(-t*2.8)*np.minimum(1,t/.006)
def thud(f=70,d=.35):t=t_(d);return np.sin(2*np.pi*(f*t+2.5*(1-np.exp(-t*35))))*np.exp(-t*13)+.3*r.normal(size=len(t))*np.exp(-t*90)
def boing(d=.5,f=190):t=t_(d);return np.sin(2*np.pi*np.cumsum(f*(1+.55*np.sin(2*np.pi*13*t)*np.exp(-t*4))*(1+t))/SR)*np.exp(-t*6)
def tick(f=1900):t=t_(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*90)
def bell(ms,g=.07,d=1.4):
    y=np.zeros(int((d+g*len(ms))*SR))
    for i,m in enumerate(ms):
        t=t_(d);f=440*2**((m-69)/12);x=(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6))*np.exp(-t*4);k=int(i*g*SR);y[k:k+len(x)]+=x
    return y
def wah(ms=(58,57,56,54),g=.33):
    y=np.zeros(int(2.2*SR))
    for i,m in enumerate(ms):
        d=.3 if i<3 else 1.1;t=t_(d);f=440*2**((m-69)/12)*(1+.02*np.sin(2*np.pi*6*t)*(i==3));p=2*np.pi*np.cumsum(f*np.ones(len(t)))/SR;x=sum(np.sin(k*p)/k for k in range(1,9))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.06)*(.55+.45*np.sin(2*np.pi*3*t)**2);k=int(i*g*SR);x=M.lp(x,1500);y[k:k+len(x)]+=x
    return y
def squeak(d=1.1):t=t_(d);f=900-350*t/d+40*np.sin(2*np.pi*21*t);p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.5*np.sin(2*p))*(.6+.4*np.sin(2*np.pi*17*t))*np.sin(np.pi*t/d)**.5
def typing(d,rate=17):
    y=np.zeros(int((d+.1)*SR));t=0
    while t<d:x=(tick(r.uniform(1400,2600))*.5+.8*r.normal(size=int(.05*SR))*np.exp(-t_(.05)*140))*r.uniform(.4,1);k=int(t*SR);y[k:k+len(x)]+=x;t+=r.uniform(.6,1.4)/rate
    return y
def steps(d,rate,f=95):
    y=np.zeros(int((d+.4)*SR));t=0
    while t<d:x=thud(f*r.uniform(.9,1.1),.2);k=int(t*SR);y[k:k+len(x)]+=x;t+=1/rate
    return y
def ghost(d=1.3):t=t_(d);f=520*(1+.9*t/d)*(1+.03*np.sin(2*np.pi*6*t));return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)
def ring(d=1.6):t=t_(d);return np.sin(2*np.pi*3900*t)*np.exp(-t*1.6)*np.minimum(1,t/.05)
def rewind(d=.4):t=t_(d);return nb(d,3500,500)*(.5+.5*np.sign(np.sin(2*np.pi*28*t)))
# ---- music
mus=np.zeros(int((T+3)*SR));W=lambda i,t:float(np.interp(t,[q[1] for q in D['W'][i]],[q[0] for q in D['W'][i]]))+max(0,t-D['W'][i][-1][1])*3;S=W
def hit_then(fn,at,ms=(33,40,45)):
    def f(k,TT):
        class K:
            def add(s,t,x,g=1.):
                if t<at:k.add(t,x[:max(1,int((at-t)*SR))],g)
        fn(K(),TT);k.add(at,strings(list(ms),max(.3,TT-at),.006),.6)
    return f
def count(k,TT):
    for i in range(13):k.add(S(1,.25+i*.165),pluck(57+i,.25,.7),.7);k.add(S(1,.25+i*.165),kick(.15),.35)
    a=S(1,2.4);k.add(a,strings([33,39,45,51],TT-a+.2,.02),.9)
def sleuth(k,TT):
    b=.17
    for i in range(int(TT/b)):
        if i%2==0:k.add(i*b,tuba([38,41,44,43][i//2%4],.14),.55)
        if i%4==2:k.add(i*b,noise(.05,6000,80),.14)
        if i%8 in(0,3,5):k.add(i*b,pluck([62,65,68,67,62][i//8%5],.3,.6),.5)
def silent(k,TT):k.add(0,strings([33,45],TT,.01),.25)
def dream(k,TT):
    b=.2;ch=[(60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79)]
    for i in range(int(TT/b)):
        m=ch[i//6%4];k.add(i*b,piano(m[i%4]+12,1.2),.5)
        if i%6==0:k.add(i*b,strings(m,b*6.3),.45)
def rage(k,TT):
    a=S(19,1.15)
    for i in range(int(a/.12)):k.add(i*.12,kick(.14,60),.6);k.add(i*.12,tuba(33+(i//4),.1),.6)
    b=S(19,2.85)
    k.add(a+.25,strings([33,39],max(.3,b-a-.2),.02),.6)
    for i,m in enumerate([67,66,65]):k.add(b+.1+i*.22,pluck(m,.35,.6),.6)
def holy(k,TT):
    a=S(21,.4);k.add(0,strings([45,52],a,.01),.25)
    for i,ch in enumerate([(60,64,67,72),(65,69,72,77),(60,67,72,76)]):
        x=a+i*1.05
        if x<TT:k.add(x,strings(ch,1.2,.007),.8);[k.add(x,organ(m,1.05),.2) for m in ch[:3]]
def last(k,TT):
    a=S(22,.85);dreamK=dream
    hit_then(dream,a,(33,))(k,TT)
F=[hit_then(M.march,S(0,1.15),(40,46)),count,dread,Q.bossa,sleuth,hit_then(M.villain,S(5,2.25),(45,)),sleuth,dread,hit_then(Q.cheery(9),S(8,1.15),(40,45)),hit_then(M.beach(9) if 0 else tender,S(9,2.85),(45,52)),Q.slowmo,hit_then(silent,S(11,.45),(33,34)),chase,dread,Q.slowmo,hit_then(silent,S(15,.42),(33,39)),dream,Q.bossa,hit_then(busy,S(18,1.9),(45,52,57)),rage,Q.icy,holy,last]
G=[-25,-25,-25,-27,-26,-26,-26,-25,-26,-26,-26,-29,-25.5,-25,-27,-30,-25,-27,-26,-25,-28,-23.5,-26]
for i in range(23):
    z=M.section(L[i],F[i]);z*=db(G[i])/rms(z);k=int(c[i]*SR);mus[k:k+len(z)]+=z
mus=M.reverb(mus)[:int(T*SR)];z=np.zeros(int(T*SR))
K={}
for d in('..','../e3','../e4','../e5'):
    for p in glob.glob(d+'/fx/*.mp3'):K[p.split('/')[-1][:-4]]=p
def add(x,i,t,lv,end=None,fo=.08):   # t in acting seconds of shot i (1-based)
    if isinstance(x,str):x=load(K[x]);q=np.where(np.abs(x)>np.abs(x).max()*.08)[0];x=x[max(0,q[0]-300):]
    i-=1
    if W(i,t)>=L[i]-.05:return
    a=c[i]+W(i,t);x=x*db(lv)/rms(x)
    if end is not None:x=x[:max(10,int((c[i]+min(W(i,end),L[i]+.1)-a)*SR))]
    x=x.copy();m=min(len(x),int(fo*SR));x[-m:]*=np.linspace(1,0,m);k=max(0,int(a*SR));x=x[:len(z)-k];z[k:k+len(x)]+=x
A=add
A('shutter',1,1.0,-16);A('crowdsigh',1,1.25,-20,9)
for i in range(13):A('pop',2,.25+i*.165,-21+i*.25)
A(sting(),2,2.33,-15);A(boom(),2,2.33,-17)
A('door',3,.05,-19,1.1);A(boom(1,55),3,.3,-16);A('click',3,1.0,-20);A(swish(),3,1.5,-24);A('bonk',3,2.47,-24,2.9);A(swish(.35),3,2.4,-20);A('teeth',3,2.9,-26,4.3)
for k in range(5):A('click',4,.1+k*.25,-25)
A(boing(),4,1.45,-20);A('click',4,1.58,-18);A(bell([84,91]),4,2.3,-22)
A('mop',5,0,-22,1.5);A(sting((45,46,51),.9),5,2.0,-18);A(boom(1.1),5,2.0,-20)
A(swish(.5,300,1500),6,.5,-20);A('creak',6,.6,-25);A(boing(.4,240),6,2.25,-22);A('crickets',6,2.5,-27,9)
A(steps(1.0,9,150),7,.05,-25);A(thud(90),7,1.25,-15);A(bell([79,84,88]),7,1.75,-20);A(swish(),7,2.15,-22);A('sparkle',7,2.25,-27,9)
for k in range(6):A(thud(60+k*4,.3),8,.5+k*.25,-21)
A(steps(1.7,2.6,120),8,.05,-27);A(sting((57,63,69),.7),8,1.9,-16);A('teeth',8,2.6,-24,9)
A(swish(.5,1500,500),9,.05,-24);A(swish(.3,500,1500),9,.85,-24);A('bonk',9,1.15,-14,1.7);A(bell([96,93,96,93],.1,.5),9,1.25,-26)
for k in range(3):A(boing(.3,260),9,2.25+k*.24,-25)
A(squeak(),9,3.1,-23)
A('clap',10,.05,-25,1.2);A('scream',10,0,-34,2.1);A('popper',10,1.35,-26,2.1);A(wah(),10,2.1,-24);A('whoosh',10,2.82,-28)
A('scratch',11,.45,-27,3.0);A('heart',11,1.0,-20,3.05);A(thud(70),11,3.05,-18);A(sting((57,58),.6),11,3.1,-20)
A(sting((45,51,57,63),1.1),12,.45,-13.5);A(boom(),12,.45,-15);A(ring(),12,.7,-31);A(ghost(),12,1.55,-27);A('wind',12,1.5,-30,9)
A('whistle',13,.05,-24,.3);A(thud(80),13,.3,-17)
for k in range(1,7):A(tick(900+90*k),13,.75+k*.3,-17);A('pat',13,.77+k*.3,-22,1.0+k*.3)
for k in range(8):A(swish(.14,700,2400),14,.33+k*.12,-25)
A(boom(.8,55),14,1.95,-15);A(boom(1.1,48),14,2.5,-13.5)
A('heart',15,0,-18,2.9);A('slurp' if 0 else 'drip',15,.45,-25);A(sting((69,70),.5),15,2.9,-24)
A(swish(.3,400,3000),16,.2,-18);A(sting((38,44,50,56,62),1.5),16,.42,-13);A(boom(1.8,36),16,.42,-13.5);A('bonk',16,.95,-25);A('crickets',16,2.0,-28,9)
A(rewind(.45),17,0,-20);A(steps(1.1,5,170),17,.1,-29);A(boing(.55,170),17,1.45,-21);A('sparkle',17,1.6,-27,2.6)
for k,x in enumerate(np.cumsum(np.linspace(.3,.1,22))):A(tick(2300 if k%2 else 1700),18,x,-23)
for k in range(4):A(thud(85),18,.55+k*.55,-21)
A('purr',18,1.55,-29,2.3);A(thud(65,.45),18,2.42,-15);A('pen' if 0 else 'scratch',18,3.15,-28,9)
A(typing(1.85),19,0,-19);A('ding',19,1.95,-19);A(wah(),19,3.0,-24);A(typing(.5,12),19,4.0,-22,9)
A(steps(.75,5,60),20,.03,-15);A(swish(.3),20,.85,-19);A(boom(1.5,46),20,1.1,-11.5);A(thud(110),20,1.1,-13);A('rattle',20,1.2,-22,2.0);A(boing(.5,160),20,2.85,-22)
A(swish(1.0,350,500),21,.4,-22);A(boing(.35,250),21,1.55,-25);A('crash',21,2.55,-19,3.3,.4);A(ghost(),21,3.1,-27)
A('door',22,.25,-19,1.0);A(bell([72,76,79,84,88,91],.06),22,.4,-18);A('clap' if 0 else 'sparkle',22,.6,-27,2);A(boing(.4,220),22,2.0,-21);A(bell([84,88]),22,3.15,-23)
A(swish(.3,400,1400),23,.4,-22);A('stamp',23,.83,-13);A(boom(1.2,50),23,.85,-15);A(bell([88],.1,.8),23,1.55,-25);A('hum',23,2.3,-33,9);A('sigh',23,4.1,-20)
e=N/30;x=boom(1.6,38);x*=db(-14)/rms(x);k=int(e*SR);z[k:k+len(x)]+=x[:len(z)-k]
vo=np.load('voice.npy');vo=np.pad(vo,(0,max(0,len(z)-len(vo))))[:len(z)]
n=960;ve=np.sqrt(np.pad(vo,(0,-len(vo)%n)).reshape(-1,n)**2).max(1);ve=np.array([ve[max(0,k-6):k+9].max() for k in range(len(ve))]);ve=np.convolve(ve,np.ones(7)/7,'same');q=np.clip(ve/.07,0,1)
E=lambda d:np.interp(np.arange(len(z)),np.arange(len(q))*n+n/2,1-d*q)
mus*=db(-.5)*E(.45);z*=db(-1)*E(.5);y=vo*db(3.5)+mus+z
p=np.abs(y);n=240;p=np.pad(p,(0,-len(p)%n)).reshape(-1,n).max(1);g=np.minimum(1,.8/np.maximum(p,1e-6));g=np.minimum.reduce([np.roll(g,k) for k in range(-4,5)]);g=np.convolve(np.pad(g,4,mode='edge'),np.ones(9)/9,'valid');y=np.clip(y*np.interp(np.arange(len(y)),np.arange(len(g))*n+n/2,g),-.84,.84)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","mix7.wav"],input=y.astype(np.float32).tobytes(),check=True)
b=int(.5*SR);print(len(y)/SR,[round(20*np.log10(max(1e-6,(y[int(a*SR):int((a+l)*SR)]**2).mean()**.5)),1) for a,l in zip(c,L)])
