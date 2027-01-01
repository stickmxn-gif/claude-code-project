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

T2=json.load(open('../e8/T2.json'))
def B(x,i,t,lv,d=None,fo=.08):
    if isinstance(x,str):x=load(K[x]);q=np.where(np.abs(x)>np.abs(x).max()*.08)[0];x=x[max(0,q[0]-300):]
    a=T2[i]+t;x=x*db(lv)/rms(x)
    if d:x=x[:int(d*SR)]
    x=x.copy();m=min(len(x),int(fo*SR));x[-m:]*=np.linspace(1,0,m);k=max(0,int(a*SR));x=x[:len(z)-k];z[k:k+len(x)]+=x
B('crickets',0,0,-27,1.4);B(ghost(.7),0,.5,-31)
for a in(.1,.48,.8):B(swish(.16,1500,4200),1,a,-28)
B(tick(1500),1,1.2,-16);B(bell([91,96],.07,.6),1,1.22,-21);B('purr',1,1.25,-29,.5)
B(alarm(.72),2,0,-20);B(swish(.2),2,.55,-22);B(thud(75),2,.72,-11);B('slam',2,.72,-19,.5)
B(boing(.5,200),3,.06,-17);B(swish(.25),3,.05,-22);B(sting((60,61),.5),3,.4,-20);B(tick(900),3,.95,-24);B(tick(900),3,1.13,-24)
for k in range(5):B(tick(1000+130*k),4,.08+k*.34,-17)
for k,a in enumerate((.2,.42,.58,.74)):B(tick(1300-80*k),5,a,-19)
B(sting((45,51,57),.9),5,.64,-16);B(boom(),5,.64,-17)
B(squeak(.5),6,.08,-31);B('teeth',6,.3,-27,.8)
for k in range(3):B(bell([76+3*k],.1,.3),6,.3+k*.18,-25)
B(steps(.72,5,130),7,.02,-25);B(swish(.25),7,.75,-24)
for k in range(6):B(tick(700),7,.1+k*.26,-27)
B(swish(.3),8,0,-19);B(sting((50,56),.6),8,.05,-16);B(boom(1.1),8,.05,-17);B(swish(.18),8,.3,-23);B(swish(.18),8,.9,-23);B('teeth',8,1.3,-28,.6)
B(typing(.95),9,0,-20)
B(typing(.33,24),10,0,-22);B(tick(420),10,.5,-15);B(tick(700),10,.83,-19);B(thud(80),10,1.2,-14);B(bell([79,76],.1,.6),10,1.2,-22)
B(wah(),11,.0,-23,1.3);B('pat',11,.4,-24,.4)
B('popper',12,.05,-27,1.0);B('clap',12,0,-31,1.9);B(swish(.4,400,1500),12,.55,-22);B('whoosh',12,1.28,-18,.7)
B('crickets',13,.5,-26,1.8);B(swish(.2),13,.83,-27);B(swish(.2),13,1.28,-27);B(boing(.3,260),13,1.5,-24)
B(steps(1.15,3.4,120),14,.05,-25);B('wings',14,.1,-30,1.1)
B(drain(1.1),15,.15,-15);B(swish(.2),15,.18,-26);B(sting((57,60,63),.5),15,.74,-19);B('wind',15,.9,-27,.7)
B(tick(600),16,.52,-20);B(swish(.3,2200,500),16,.55,-24);B(thud(140,.2),16,.87,-17)
B(tick(1700),17,.55,-18);B(tick(1400),17,1.0,-18);B('rattle',17,1.02,-27,.7);B(boing(.35,240),17,1.02,-23)
for k,(a,f) in enumerate([(.05,390),(.45,330),(.85,440),(1.15,300)]):B(honk(.3+.15*(k%2),f),18,a,-22)
B('rumble',19,0,-25,1.28);B(thud(60,.4),19,.55,-12);B('rattle',19,.55,-25,.5);B(bell([84,88,91,96],.07),19,.6,-23)
for k in range(3):B(swish(.25,500,1600),20,.05+k*.3,-27)
B(swish(.22),20,.68,-22);B('pat',20,.92,-20,.3);B('sparkle',20,1.0,-24,1.4)
B(steps(.5,7,150),21,.02,-23);B('rattle',21,.05,-27,.5);B(thud(110,.2),21,.62,-15);B(bell([88],.1,.3),21,.64,-25)
B(steps(1.05,4.2,150),22,.02,-24);B('rumble',22,1.22,-22,.5);B(sting((45,51,57),.8),22,1.3,-17);B(boom(),22,1.3,-16)
for k in range(8):B(thud(130+6*k,.16),23,k*.1,-20+k*.5-4);B(tick(2300),23,k*.1,-27)
B(ghost(1.4),24,.2,-30);B('sparkle',24,.8,-28,.9)
for k in range(4):B(thud(90,.2),25,.15+k*.35,-23)
B(mumble(1.3),25,.05,-25)
B(boing(.35,260),26,.02,-22);B('sigh',26,1.75,-22,.5)
B(swish(.3),27,.02,-20);B(thud(85),27,.34,-13);B('rattle',27,.34,-24,.3);B(swish(.5,300,1400),27,.55,-24)
B(sting((45,52,57,64),1.2),28,.03,-15);B(boom(1.6),28,.03,-15);B('wind',28,.1,-25,1.2)
B(swish(.3),29,0,-19)
for k in range(4):B(swish(.16,500,1500),29,.3+k*.07,-25)
B('bonk',29,.62,-18,.4);B(thud(100,.2),29,.62,-16);B('crickets',29,.75,-27,.4)
B(swish(.18),30,.12,-21);B(thud(55,.5),30,.3,-11);B(boom(1,50),30,.3,-17);B('slam',30,.3,-20,.5)
for k in range(3):B(swish(.22,1500,4200),30,.87+k*.28,-19)
B(bell([88,93]),30,1.95,-21)
B(tick(500),31,.87,-25);B(swish(.18),31,1.07,-26);B(bell([93,100],.05,.7),31,1.95,-22)
B(swish(.24,1500,4200),32,0,-19);B(tick(500),32,.56,-13);B('stamp',32,.56,-17,.5);B(swish(.28,2500,5000),32,.58,-24)
B(sting((38,44,50,56),1.4),33,.0,-18);B(boom(1.8,36),33,.0,-18);B('heart',33,.25,-23,1.75)
B(rewind(.4),34,0,-18);B('shutter',34,.56,-18,.35);B('shutter',34,.99,-18,.4)
B(woof(),35,.3,-21);B(tick(1600),35,1.08,-16);B(bell([84,88,91],.06,.4),35,1.12,-24)
B(paper(1.5),36,.1,-17);B('whoosh',36,.1,-23,.9)
B(swish(.3),37,0,-21)
for k in range(4):B(tick(1900),37,.5+k*.08,-22)
B(tick(1800),37,.84,-11);B(boom(1.2,48),37,.84,-13);B(bell([96],.1,.9),37,.86,-20);B(swish(.35,300,1300),37,1.5,-20);B(sting((38,44,50),.6),37,1.86,-21)
B(swish(.2),38,.68,-25);B(bell([79,84]),38,1.85,-24)
B(boing(.6,230),39,.86,-13);B(bell([84,88,91]),39,.9,-20);B('crickets',39,1.1,-27,1.4);B(tick(600),39,1.76,-24);B(boing(.25,330),39,2.1,-24)
B(steps(1.5,2.04,85),40,.1,-22);B('sigh',40,.4,-25,1.2)
B(boing(.3,300),41,.25,-20);B(drain(1.5),41,.9,-15)
for a in(.15,.3,.45):B(mumble(.1),42,a,-16)
B(swish(.25),42,.18,-23);B(bell([88,84],.16,1.1),42,.28,-15);B(tick(900),42,1.3,-20);B(boom(1.5,38),42,2.36,-15);B(sting((45,51),.5),42,2.36,-20)
B(boing(.25,220),43,.72,-20);B(boing(.25,180),43,1.08,-20);B(woof(),43,1.36,-18)
e_=N/30;B(swish(.25),44,.05,-22);B(thud(80,.25),44,.45,-15);B(boing(.3,210),44,1.25,-20)
e=N/30;x=boom(1.6,38);x*=db(-14)/rms(x);k=int(e*SR);z[k:k+len(x)]+=x[:len(z)-k]
vo=np.load('voice.npy');vo=np.pad(vo,(0,max(0,len(z)-len(vo))))[:len(z)]
n=960;ve=np.sqrt(np.pad(vo,(0,-len(vo)%n)).reshape(-1,n)**2).max(1);ve=np.array([ve[max(0,k-6):k+9].max() for k in range(len(ve))]);ve=np.convolve(ve,np.ones(7)/7,'same');q=np.clip(ve/.07,0,1)
E=lambda d:np.interp(np.arange(len(z)),np.arange(len(q))*n+n/2,1-d*q)
mus*=db(-.5)*E(.45);z*=db(-1)*E(.5);y=vo*db(3.5)+mus+z
p=np.abs(y);n=240;p=np.pad(p,(0,-len(p)%n)).reshape(-1,n).max(1);g=np.minimum(1,.8/np.maximum(p,1e-6));g=np.minimum.reduce([np.roll(g,k) for k in range(-4,5)]);g=np.convolve(np.pad(g,4,mode='edge'),np.ones(9)/9,'valid');y=np.clip(y*np.interp(np.arange(len(y)),np.arange(len(g))*n+n/2,g),-.84,.84)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","../e8/mix2.wav"],input=y.astype(np.float32).tobytes(),check=True)
b=int(.5*SR);print(len(y)/SR,[round(20*np.log10(max(1e-6,(y[int(a*SR):int((a+l)*SR)]**2).mean()**.5)),1) for a,l in zip(c,L)])
