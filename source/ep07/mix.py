# EP.6 sound: one mood per shot + effects locked to the acting beats. Voice goes in later through v/*.wav
import sys,json,subprocess,glob;sys.path[:0]=['../e3','../e4','../e5']
import numpy as np,music as M
from music import *
from music4 import dread,chase,frozen,busy,tender
import music5 as Q
SR=48000;D=json.load(open('t6.json'));N=D['c'][-1];END=2.2;T=N/30+END;c=[x/30 for x in D['c']];L=[n/30 for n in D['n']];r=np.random.default_rng(6)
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
def holy(k,TT):
    a=.15;k.add(0,strings([45,52],a,.01),.25)
    for i,ch in enumerate([(60,64,67,72),(65,69,72,77),(60,67,72,76)]):
        x=a+i*1.05
        if x<TT:k.add(x,strings(ch,1.2,.007),.8);[k.add(x,organ(m,1.05),.2) for m in ch[:3]]
H=hit_then
def bark(d=.16,f=420):t=t_(d);p=2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/d)))/SR;return (sum(np.sin(k*p)/k for k in range(1,7))+.5*r.normal(size=len(t)))*np.sin(np.pi*t/d)**.6
def woof():
    y=np.zeros(int(.6*SR))
    for a in(0,.24):x=bark();k=int(a*SR);y[k:k+len(x)]+=x
    return M.lp(y,1800)
def honk(d=.5,f=390):t=t_(d);return M.lp(np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.26*t)),2200)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)
def drain(d=1.6):t=t_(d);return nb(d,2600,180)*np.sin(np.pi*t/d)**.7+.5*np.sin(2*np.pi*np.cumsum(700*np.exp(-t*1.6))/SR)*np.sin(np.pi*t/d)
def alarm(d=.7):t=t_(d);return (np.sin(2*np.pi*2100*t)+np.sin(2*np.pi*2650*t))*(np.sin(2*np.pi*22*t)>0)
def paper(d=1.3):
    y=np.zeros(int((d+.3)*SR))
    for k in np.linspace(0,d,34):x=swish(.11,1800,5200)*r.uniform(.4,1);q=int(k*SR);y[q:q+len(x)]+=x
    return y
def mumble(d=1.0):t=t_(d);return M.lp(np.sign(np.sin(2*np.pi*np.cumsum(120+25*np.sin(2*np.pi*3.1*t))/SR))*(.5+.5*np.sin(2*np.pi*5.3*t)),420)
F=[H(dream,S(0,1.9),(38,45)),H(Q.cheery(9),S(1,1.95),(40,46)),H(sleuth,S(2,1.77),(34,40,46)),H(Q.bossa,S(3,1.1),(41,47)),H(sleuth,S(4,2.28),(45,52)),H(Q.cheery(9),S(5,2.1),(44,50)),H(tender,S(6,1.75),(33,39,45)),busy,H(sleuth,S(8,1.7),(57,64,69)),H(sleuth,S(9,2.42),(33,40,45)),holy,sleuth,H(chase,S(12,2.35),(33,)),Q.bossa,H(Q.slowmo,S(14,1.9),(33,39,45)),dream,H(chase,S(16,1.97),(45,52,57)),H(M.villain,S(17,1.2),(45,)),H(silent,S(18,.9),(40,)),H(tender,S(19,2.1),(33,39,45)),H(dread,S(20,1.92),(33,39))]
G=[-26,-26,-26,-26,-26,-26,-25,-27,-26,-25,-23.5,-27,-25,-27,-25,-26,-25,-26,-32,-25,-26]
for i in range(21):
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
A('crickets',1,0,-27,1.3);A(tick(1500),1,1.35,-17);A(bell([91],.1,.5),1,1.37,-22);A(boing(.4,210),1,1.85,-22);A(thud(60,.4),1,2.05,-17);A('purr',1,2.2,-28,9)
A(alarm(),2,0,-20);A(boing(.5,200),2,.75,-17);A(swish(.25),2,1.35,-24);A(swish(.25),2,1.7,-24);A(sting((60,61),.5),2,1.95,-21)
for k in range(4):A(tick(1000+130*k),3,.82+k*.32,-16)
A(sting((45,51,57),.9),3,1.79,-16);A(boom(),3,1.79,-17);A(swish(.35),3,2.15,-22);A('teeth',3,2.9,-26,9)
for k in range(9):A(tick(700),4,.05+k*.12,-23)
A(sting((50,56),.6),4,1.1,-16);A(boom(1.1),4,1.1,-17);A(swish(),4,1.15,-22);A('teeth',4,2.1,-27,9)
A(typing(.95),5,0,-20);A(thud(80),5,1.18,-15);A(wah(),5,2.28,-22);A('sigh',5,3.0,-24)
for k in range(4):A(thud(110,.2),6,.1+k*.26,-27)
A('popper',6,.15,-27,1.0);A(swish(.3,400,1500),6,1.1,-22);A('whoosh',6,1.5,-18,2.1);A('crickets',6,2.3,-25,9)
A(steps(1.0,3,120),7,.05,-25);A(swish(),7,1.3,-26);A(drain(1.7),7,1.75,-16);A('wind',7,2.3,-27,9)
for k,(a,f) in enumerate([(0,390),(.55,330),(1.2,440),(1.9,390),(2.3,300),(3.0,420)]):A(honk(.32+.2*(k%2),f),8,a,-25)
A('teeth' if 0 else 'rattle',8,1.5,-30,2.4);A('sigh',8,2.95,-22)
A('jet' if 0 else 'rumble',9,0,-26,1.4);A(thud(60,.4),9,.55,-15);A(bell([84,88,91,96],.09),9,.6,-23);A(swish(),9,1.75,-20);A('clap' if 0 else 'pat',9,2.05,-21,2.3);A('sparkle',9,2.35,-24,9)
A(steps(.95,5,150),10,0,-24);A('rattle',10,.3,-24,1.3);A(steps(.55,5,150),10,1.38,-24);A(boing(.4,230),10,2.44,-20);A(sting((45,51,57),.8),10,2.5,-18);A(boom(),10,2.5,-18)
A(swish(1.0,300,1200),11,.1,-23);A(boom(1.6,40),11,2.1,-17);A('sparkle',11,2.2,-28,9)
for k in range(5):A(thud(90,.2),12,.25+k*.24,-23)
A(mumble(1.1),12,.3,-26);A('bonk',12,1.5,-21,1.9);A(boing(.35,260),12,1.6,-23);A('sigh',12,2.7,-23)
A(swish(.3),13,.15,-20);A(thud(85),13,.46,-16);A(sting((45,52,57,64),1.2),13,.97,-15);A(boom(1.6),13,.97,-15)
for k in range(4):A(swish(.2,500,1500),13,1.5+k*.12,-26)
A('wings',13,1.9,-25,9)
A(thud(55,.5),14,.38,-13);A(boom(1,50),14,.38,-17)
for k in range(3):A(swish(.22,1500,4200),14,1.0+k*.28,-19)
A(bell([88,93]),14,2.02,-20)
A(swish(.5,300,1800),15,.5,-22);A('stamp',15,1.22,-18);A(sting((38,44,50,56),1.4),15,1.32,-19);A(boom(1.8,36),15,1.32,-19);A('heart',15,2.0,-25,9)
A(rewind(.5),16,0,-18);A('shutter',16,1.4,-18,1.9);A('shutter',16,2.1,-18,2.6);A(woof(),16,2.35,-21)
A(paper(1.4),17,.2,-17);A(swish(.3,400,3200),17,1.62,-19);A(tick(1800),17,1.97,-12);A(boom(1.2,48),17,1.97,-14);A(bell([96],.1,.9),17,2.05,-20)
A(thud(70,.4),18,.36,-12);A('slam',18,.34,-16,.9);A(bell([79,84]),18,1.45,-25)
A(swish(.3),19,.72,-21);A(boing(.6,230),19,.9,-14);A(bell([84,88,91]),19,.95,-21);A('crickets',19,1.5,-26,9);A(woof(),19,2.6,-27)
A(steps(1.9,1.9,85),20,.05,-23);A('sigh',20,.5,-25);A(boing(.3,300),20,1.97,-24);A(drain(1.9),20,2.2,-16)
A(swish(.3,400,1400),21,.35,-23);A(bell([88,84],.16,1.1),21,.45,-15);A(boom(1.5,38),21,1.94,-17);A(woof(),21,3.1,-17)
e=N/30;x=boom(1.6,38);x*=db(-14)/rms(x);k=int(e*SR);z[k:k+len(x)]+=x[:len(z)-k]
vo=np.load('voice.npy');vo=np.pad(vo,(0,max(0,len(z)-len(vo))))[:len(z)]
n=960;ve=np.sqrt(np.pad(vo,(0,-len(vo)%n)).reshape(-1,n)**2).max(1);ve=np.array([ve[max(0,k-6):k+9].max() for k in range(len(ve))]);ve=np.convolve(ve,np.ones(7)/7,'same');q=np.clip(ve/.07,0,1)
E=lambda d:np.interp(np.arange(len(z)),np.arange(len(q))*n+n/2,1-d*q)
mus*=db(-.5)*E(.45);z*=db(-1)*E(.5);y=vo*db(3.5)+mus+z
p=np.abs(y);n=240;p=np.pad(p,(0,-len(p)%n)).reshape(-1,n).max(1);g=np.minimum(1,.8/np.maximum(p,1e-6));g=np.minimum.reduce([np.roll(g,k) for k in range(-4,5)]);g=np.convolve(np.pad(g,4,mode='edge'),np.ones(9)/9,'valid');y=np.clip(y*np.interp(np.arange(len(y)),np.arange(len(g))*n+n/2,g),-.84,.84)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","mix.wav"],input=y.astype(np.float32).tobytes(),check=True)
b=int(.5*SR);print(len(y)/SR,[round(20*np.log10(max(1e-6,(y[int(a*SR):int((a+l)*SR)]**2).mean()**.5)),1) for a,l in zip(c,L)])
