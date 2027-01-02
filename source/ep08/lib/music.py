# original score, synthesised from scratch with numpy
import numpy as np
SR=48000;rng=np.random.default_rng(3)
f=lambda m:440*2**((m-69)/12)
def env(n,a,r):
    e=np.ones(n);A=min(n,int(a*SR));e[:A]=np.linspace(0,1,A);Rr=min(n,int(r*SR));e[-Rr:]*=np.linspace(1,0,Rr)**1.5;return e
def lp(x,fc):
    X=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(w/fc)**4)**.5,len(x))
def pluck(m,d=.5,b=.5):   # Karplus-like via decaying partials
    t=np.arange(int(d*SR))/SR;F=f(m);x=sum(np.sin(2*np.pi*F*k*(1+.0003*k*k)*t)*np.exp(-t*(4+3*k))*b**(k-1)/k**.3 for k in range(1,8) if F*k<15000);return x*env(len(t),.002,.03)
def piano(m,d=1.6,det=0):
    t=np.arange(int(d*SR))/SR;F=f(m+det);x=sum(np.sin(2*np.pi*F*k*(1+.0002*k*k)*t+k)*np.exp(-t*(1.3+.9*k))/k**1.5 for k in range(1,9) if F*k<15000);return x*env(len(t),.004,.15)
def organ(m,d):
    t=np.arange(int(d*SR))/SR;F=f(m);tr=1+.12*np.sin(2*np.pi*6.2*t);return sum(a*np.sin(2*np.pi*F*k*t) for k,a in((.5,.5),(1,1),(2,.6),(3,.35),(4,.3),(6,.15)))*tr*env(len(t),.03,.12)/2
def tuba(m,d=.28):
    t=np.arange(int(d*SR))/SR;F=f(m)*(1-.03*np.exp(-t*30));x=sum(np.sin(2*np.pi*F*k*t)/k**1.2 for k in range(1,7));return np.tanh(x)*env(len(t),.015,.08)
def strings(ms,d,vib=.004):
    n=int(d*SR);t=np.arange(n)/SR;x=np.zeros(n)
    for m in ms:
        for dt in(-.07,.0,.08):
            p=np.cumsum(f(m+dt)*(1+vib*np.sin(2*np.pi*5.3*t+dt*20)))/SR;x+=2*(p%1)-1
    return lp(x,1500)*env(n,.25,.35)/len(ms)/2
def noise(d,lo=6000,dec=40):
    t=np.arange(int(d*SR))/SR;x=rng.normal(size=len(t));return (x-lp(x,lo))*np.exp(-t*dec)
def kick(d=.35,F=52):
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(F*t+3*(1-np.exp(-t*28))))*np.exp(-t*9)
class Tr:
    def __init__(s,T):s.y=np.zeros(int((T+4)*SR))
    def add(s,at,x,g=1.):
        i=int(at*SR)
        if i<0 or i>=len(s.y):return
        x=x[:len(s.y)-i];s.y[i:i+len(x)]+=x*g
def section(T,fn,fade=.06):
    k=Tr(T);fn(k,T);y=k.y[:int((T+.0)*SR)].copy();n=int(fade*SR);y[-n:]*=np.linspace(1,0,n);return y
# ---- moods
def march(k,T):      # pompous, slightly off
    b=60/116;i=0
    mel=[72,72,74,76,72,76,79,78.6,77,74,71,74,72,67,71.6,72]
    while i*b/2<T:
        t=i*b/2
        if i%2==0:k.add(t,tuba([36,43,38,43][i//2%4]),.5)
        else:
            for m in(60,64,67):k.add(t,pluck(m,.25),.22)
            k.add(t,noise(.06),.05)
        k.add(t,pluck(mel[i%16],.4,.6),.5);i+=1
def beach(rise):
    def fn(k,T):     # lazy ukulele, then low danger pulses
        b=60/100;ch=[(60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79)];i=0
        while i*b/2<rise-.05:
            for j,m in enumerate(ch[i//4%4]):k.add(i*b/2+j*.012,pluck(m,.5,.45),.26 if i%4!=2 else .14)
            k.add(i*b/2,noise(.05,7000,60),.05);i+=1
        t=max(0,rise-.55);g=.22
        while t<rise:k.add(t,strings([33,39],.14),1.1);t+=g;g*=.82
        t=rise+.1;i=0
        while t<T:k.add(t,tuba([41,40][i%2],.2),.5);t+=.3;i+=1
    return fn
def sly(k,T):
    for i,m in enumerate([57,60,59,56,57]):k.add(i*.3,pluck(m,.35,.6),.6)
def climb(k,T):      # accelerating climb into thin space air
    t=0;i=0;g=.21
    while t<T*.72:
        m=48+i;k.add(t,pluck(m,.3,.6),.5);k.add(t,pluck(m+7,.3,.6),.3);k.add(t,kick(.2),.3);t+=g;g=max(.075,g*.94);i=(i+1)%36
    k.add(T*.72,strings([72,79,86],max(.6,T*.35)),.5)
def drained(k,T):
    for i,m in enumerate([64,63,62,61,60]):k.add(i*.26,piano(m,1.2,-.25*i*.3),.5)
def corporate(k,T):  # smiling stock-music parody
    b=60/124;ch=[(60,64,67),(67,71,74),(69,72,76),(65,69,72)];i=0
    while i*b/2<T:
        t=i*b/2;c=ch[i//4%4]
        k.add(t,pluck(c[i%3]+12,.4,.4),.42);
        if i%2==0:k.add(t,kick(),.5)
        if i%4==2:
            for d in(0,.012,.022):k.add(t+d,noise(.12,1800,35),.13)
        if i%4==0:k.add(t,strings(c,b*2),.32);k.add(t,tuba(c[0]-24,.3),.3)
        i+=1
def villain(k,T):
    ch=[(50,57,62,65),(46,53,62,65),(45,52,61,64)];d=max(.7,T/3)
    for i in range(int(T/d)+1):
        for m in ch[i%3]:k.add(i*d,organ(m,d*1.02),.2)
        k.add(i*d,tuba(ch[i%3][0]-12,.6),.5);k.add(i*d,kick(.5,40),.6)
def sorrow(k,T):
    ch=[(57,60,64),(53,57,60),(52,56,59)];d=T/3
    for i in range(3):k.add(i*d,strings(ch[i],d*1.15),.55)
    for i,m in enumerate([76,74,72,71,72,69]):k.add(i*T/6,strings([m],T/5,.009),.6)
def tense(stop):
    def fn(k,T):
        k.add(0,strings([38,45,46],stop),.45)
        t=.0
        while t<stop-.1:k.add(t,pluck(81,.12,.3),.13);t+=.42
    return fn
def family(hit):
    def fn(k,T):     # sugary piano that slowly goes out of tune
        b=.27;ch=[(48,60,64,67,72),(47,59,62,67,71),(45,57,60,64,69),(41,57,60,65,69)];i=0
        while i*b<hit-.05:
            c=ch[i//4%4];det=-.9*max(0,i*b/hit-.55)
            if i%4==0:k.add(i*b,piano(c[0],1.6,det),.55);k.add(i*b,strings(c[1:4],b*4.2),.22)
            k.add(i*b,piano(c[1+[0,2,3,2][i%4]]+12,1.2,det),.4);i+=1
    return fn
def reverb(y,wet=.16):
    n=int(1.1*SR);h=rng.normal(size=n)*np.exp(-np.arange(n)/SR*5);h=lp(h,4500);h/=np.sqrt((h**2).sum());N=len(y)+n
    return y+wet*np.fft.irfft(np.fft.rfft(y,N)*np.fft.rfft(h,N),N)[:len(y)]
