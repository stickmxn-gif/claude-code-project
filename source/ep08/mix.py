# EP.6 sound: one mood per shot + effects locked to the acting beats. Voice goes in later through v/*.wav
import sys,json,subprocess,glob;sys.path[:0]=['../e3','../e4','../e5']
import numpy as np,music as M
from music import *
from music4 import dread,chase,frozen,busy,tender
import music5 as Q
SR=48000;PL=json.load(open('plan.json'));T2=PL['T'];END=2.4;T=T2[-1]+END;S=PL['S'];r=np.random.default_rng(6)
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
def sleuth(k,TT):
    b=.17
    for i in range(int(TT/b)):
        if i%2==0:k.add(i*b,tuba([38,41,44,43][i//2%4],.14),.55)
        if i%4==2:k.add(i*b,noise(.05,6000,80),.14)
        if i%8 in(0,3,5):k.add(i*b,pluck([62,65,68,67,62][i//8%5],.3,.6),.5)
def bark(d=.16,f=420):t=t_(d);p=2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/d)))/SR;return (sum(np.sin(k*p)/k for k in range(1,7))+.5*r.normal(size=len(t)))*np.sin(np.pi*t/d)**.6
def woof():
    y=np.zeros(int(.6*SR))
    for a in(0,.24):x=bark();k=int(a*SR);y[k:k+len(x)]+=x
    return M.lp(y,1800)
def honk(d=.5,f=390):t=t_(d);return M.lp(np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.26*t)),2200)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)
def drain(d=1.6):t=t_(d);return nb(d,2600,180)*np.sin(np.pi*t/d)**.7+.5*np.sin(2*np.pi*np.cumsum(700*np.exp(-t*1.6))/SR)*np.sin(np.pi*t/d)
def paper(d=1.3):
    y=np.zeros(int((d+.3)*SR))
    for k in np.linspace(0,d,34):x=swish(.11,1800,5200)*r.uniform(.4,1);q=int(k*SR);y[q:q+len(x)]+=x
    return y
def mumble(d=1.0):t=t_(d);return M.lp(np.sign(np.sin(2*np.pi*np.cumsum(120+25*np.sin(2*np.pi*3.1*t))/SR))*(.5+.5*np.sin(2*np.pi*5.3*t)),420)

def meow(d=.55,f=520):
    t=t_(d);w=f*(1+.35*np.sin(np.pi*t/d)**1.2-.25*t/d)*(1+.015*np.sin(2*np.pi*7*t));p=2*np.pi*np.cumsum(w)/SR;k=np.sin(np.pi*t/d)
    return M.lp(sum(np.sin(j*p)*(1/j)*(.4+.6*k) for j in range(1,8)),2600)*np.sin(np.pi*np.minimum(1,t/d*1.05))**.6
def sob(d=1.8):
    y=np.zeros(int((d+.6)*SR))
    for a in np.arange(0,d,.3):x=meow(.28,r.uniform(430,640));k=int(a*SR);y[k:k+len(x)]+=x*r.uniform(.5,1)
    return y
def glass():
    y=np.zeros(int(1.1*SR));y[:int(.1*SR)]+=r.normal(size=int(.1*SR))*np.exp(-t_(.1)*50)[:int(.1*SR)]
    for _ in range(26):a=r.uniform(0,.45)**1.5;t=t_(.4);k=int(a*SR);y[k:k+len(t)]+=np.sin(2*np.pi*r.uniform(2400,7000)*t)*np.exp(-t*r.uniform(12,30))*r.uniform(.1,.5)
    return y
def scrape(d=.75):t=t_(d);return M.lp(r.normal(size=len(t)),900)*(.6+.4*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/d)**.4
K={}
for d in('..','../e3','../e4','../e5'):
    for p in glob.glob(d+'/fx/*.mp3'):K[p.split('/')[-1][:-4]]=p
mus=np.zeros(int((T+3)*SR));z=np.zeros(int(T*SR))
# music by story block: (from cut, offset, to cut, offset, mood, level)
for a,ao,e,eo,fn,lv in [(0,0,4,0,sleuth,-26),(4,0,5,0,busy,-26),(6,0,9,0,Q.bossa,-27),(9,0,13,0,chase,-25.5),(13,S[13][1],15,0,sleuth,-27),(15,0,16,0,dread,-25),(16,.7,17,0,lambda k,TT:k.add(0,strings([45,52,57,64],TT,.01),.5),-26),
 (17,0,20,0,Q.cheery(9),-26),(20,0,22,0,sleuth,-27),(22,0,24,.5,tender,-26),(25,0,26,0,sleuth,-28),(27,0,29,0,Q.bossa,-26),(29,.68,30,0,Q.cheery(9),-24.5),(30,0,31,0,busy,-27),(31,0,35,1.35,tender,-24.5),(37,0,38,0,Q.bossa,-27)]:
    x0=T2[a]+ao;TT=T2[e]+eo-x0;q=M.section(TT,fn);q*=db(lv)/rms(q);k=int(x0*SR);mus[k:k+len(q)]+=q
mus=M.reverb(mus)[:int(T*SR)]
def B(x,i,t,lv,d=None,fo=.08):
    if isinstance(x,str):x=load(K[x]);q=np.where(np.abs(x)>np.abs(x).max()*.08)[0];x=x[max(0,q[0]-300):]
    a=T2[i]+t;x=x*db(lv)/rms(x)
    if d:x=x[:int(d*SR)]
    x=x.copy();m=min(len(x),int(fo*SR));x[-m:]*=np.linspace(1,0,m);k=max(0,int(a*SR));x=x[:len(z)-k];z[k:k+len(x)]+=x

def bab(i,a,d,f=170,lv=-27):
    for x in np.arange(a,a+d,.13):B(mumble(.1)*1.,i,x,lv+r.uniform(-3,2))
bab(0,.1,2.4);B(tick(1500),0,1.75,-22);B(tick(1500),0,2.0,-22)
B(swish(.3),1,.2,-21);B(thud(110,.2),1,.52,-15);B(paper(.3),1,.2,-22);B(meow(),1,1.3,-25)
B(thud(85),2,S[2][1]+.04,-11);B('stamp',2,S[2][1]+.04,-17,.5);B(bell([88,91],.08,.6),2,S[2][1]+.1,-22)
B(paper(1.3),3,.1,-18);B(boing(.3,250),3,.3,-22)
for k in range(11):B(tick(1100+90*k),3,S[3][1]+k*.05,-19)
B(bell([91,96,100],.05,.8),3,S[3][1]+.55,-18);B(boom(),3,S[3][1]+.55,-16)
for k in range(8):B(boing(.14,300+25*(k%3)),4,.3+k*.17,-24)
B('crickets',5,.15,-25,2.2);B(tick(500),5,1.5,-26)
B(swish(.2),6,S[6][1]-.1,-21);B(thud(100,.2),6,S[6][1]+.03,-14);B(boing(.25,330),6,S[6][1]+.5,-24)
B(swish(.4,1200,4000),7,.55,-18);B(paper(.4),7,.5,-21)
for k in range(5):B(tick(2300),8,.32+k*.11,-22)
B(sting((45,51,57),.9),8,.95,-17);B(thud(70),8,.95,-13)
B(steps(1.3,3.8,120),9,.05,-22)
B(steps(1.3,4.1,120),10,.05,-23)
for k,a in enumerate((.15,.3,.5,.65,.8,.9,1.0,1.1)):B(bell([72+2*k],.1,.25),10,a,-24)
B(sting((50,56,62),.6),10,1.3,-16);B('teeth',10,1.4,-28,.7)
B(swish(.24,1500,4200),11,0,-19);B('pen',11,.1,-20,1.2)
B(swish(.24,1500,4200),12,0,-19);B(swish(.25),12,.25,-22);B(tick(2000),12,.5,-18);B(tick(2000),12,1.0,-20)
B(swish(.25),13,.35,-23);B('click',13,.68,-15,.3);B(thud(140,.15),13,.68,-16);B(rewind(.35),13,.8,-21)
bab(13,S[13][1],1.5,lv=-21);B(swish(.5,300,1400),14,.3,-25)
B(scrape(.3),14,1.9,-19);B(tick(600),14,2.15,-15);B(bell([84],.1,.7),14,2.35,-21)
B(swish(.3,300,1500),15,S[15][1]-.3,-23);B(boom(1.5),15,S[15][1],-13);B(sting((45,52,57,64),1.2),15,S[15][1],-14);B('wind',15,S[15][1]+.1,-26,1.3)
B('pat',16,.45,-20,.3);B(tick(800),16,.72,-16);B(scrape(.75),16,.75,-16);B('sparkle',16,1.1,-25,1.0)
B(swish(.4,400,2600),17,0,-18);B(bell([72,76,79,84],.08,1.2),17,.05,-18);B('rattle',17,.75,-22,.4);B(thud(90,.3),17,.8,-15)
B('crickets',18,.3,-27,1.6);B(boing(.3,210),18,1.4,-22)
B(tick(1900),19,.28,-19);B(bell([93],.1,.5),19,.3,-23);B(swish(.25),19,1.2,-20);B(sting((38,45,50,57),1.3),19,1.35,-14);B(boom(1.7,38),19,1.35,-13)
B('creak',20,.25,-22,.4);B(swish(.3,300,900),20,.72,-25);B('wings',20,.85,-25,.85)
B('pat',21,1.35,-16,.3);B(thud(100,.2),21,1.38,-15);B(boing(.35,220),21,1.5,-22)
B('sigh',22,.3,-23,.8);B(swish(.25),22,S[22][1]-.2,-25);B(meow(.9,420),22,S[22][1]+.1,-24)
B(rewind(.4),23,0,-20);B(scrape(1.0),23,S[23][1]-.1,-25)
B(ghost(.5)[::-1].copy(),24,0,-24);B(glass(),24,.55,-13);B(thud(90,.2),24,.55,-17);B('crickets',24,1.1,-26,1.2)
B(tick(900),25,.35,-26);B(tick(700),25,1.2,-26);B(tick(700),25,2.0,-26)
B(thud(60,.4),26,.1,-16);B('crickets',26,.5,-28,1.0)
B(sob(1.8),27,0,-20);B(sob(1.7),27,.13,-23);B(swish(.5,300,1200),27,.1,-25)
B('crowdsigh',28,.1,-25,2.0);B('bell',28,.9,-24,.8);B(meow(.4,600),28,1.4,-26)
B(swish(.2,1500,4200),29,.5,-20);B(thud(60,.5),29,.68,-10);B('slam',29,.68,-18,.5) if 'slam' in K else None;B('popper',29,1.62,-19,.9);B('clap',29,1.7,-25,1.0)
for k in range(17):B(thud(120-3*k,.15),30,.12+k*.115,-22)
B('bigsigh',30,1.6,-22,1.2)
B('rain',31,0,-25,2.6);B(steps(2.3,1.9,80),31,.1,-25)
B('creak',32,.45,-25,.4);B('wind',32,.3,-30,2.2)
for k in range(8):B(tick(520),33,.15+k*.18,-27)
B('purr',33,1.7,-25,1.8)
B('heart',34,.2,-25,1.8);B(bell([88],.1,.9),34,1.5,-26)
B(swish(.3),35,.25,-23);B(tick(2100),35,1.35,-10);B(thud(160,.12),35,1.35,-15)
for k in range(4):B(tick(1700 if k%2 else 1400),35,1.55+k*.2,-20)
for k in range(5):B(tick(1700 if k%2 else 1400),36,.15+k*.4,-24)
B(bell([91,96],.07,.9),36,.95,-17);B('crickets',36,1.4,-27,.9)
B(swish(.5,300,1400),37,.1,-25);B(paper(.25),37,1.05,-21);B(boing(.35,300),37,1.5,-20);B(sting((60,61),.5),37,1.85,-19)
e=38;B(boing(.25,220),38,.06,-20);B(boing(.25,180),38,.6,-20);B(bell([91,96],.07,.9),38,.62,-19);B(boom(1.4,38),38,.02,-17);B(meow(),38,1.3,-24)
try:vo=np.load('voice.npy')
except Exception:vo=np.zeros(len(z))
V=np.abs(vo).max()>0;vo=np.pad(vo,(0,max(0,len(z)-len(vo))))[:len(z)]
n=960;ve=np.sqrt(np.pad(vo,(0,-len(vo)%n)).reshape(-1,n)**2).max(1);ve=np.array([ve[max(0,k-6):k+9].max() for k in range(len(ve))]);ve=np.convolve(ve,np.ones(7)/7,'same');q=np.clip(ve/.07,0,1)
E=lambda d:np.interp(np.arange(len(z)),np.arange(len(q))*n+n/2,1-d*q)
mus*=db(-.5 if V else 3)*E(.45);z*=db(-1 if V else 1.5)*E(.5);y=vo*db(3.5)+mus+z
p=np.abs(y);n=240;p=np.pad(p,(0,-len(p)%n)).reshape(-1,n).max(1);g=np.minimum(1,.8/np.maximum(p,1e-6));g=np.minimum.reduce([np.roll(g,k) for k in range(-4,5)]);g=np.convolve(np.pad(g,4,mode='edge'),np.ones(9)/9,'valid');y=np.clip(y*np.interp(np.arange(len(y)),np.arange(len(g))*n+n/2,g),-.84,.84)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","mix.wav"],input=y.astype(np.float32).tobytes(),check=True)
print(len(y)/SR,[round(20*np.log10(max(1e-6,(y[int(a*SR):int(b*SR)]**2).mean()**.5)),1) for a,b in zip(T2,T2[1:])])
