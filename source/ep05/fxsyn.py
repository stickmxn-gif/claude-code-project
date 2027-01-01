# SFX made in code: breath/sigh formant synthesis, wind, heart, clicks
import sys;sys.path.insert(0,'../e3')
import numpy as np,subprocess
SR=48000;r=np.random.default_rng(5)
def sv(n,x):
    x=x/np.abs(x).max()*.8;subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-b:a","192k",f"fx/{n}.mp3"],input=x.astype(np.float32).tobytes(),check=True)
def band(x,fs):   # sum of resonances
    X=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/SR);H=sum(a/(1+((w-f)/b)**2) for f,b,a in fs);return np.fft.irfft(X*H,len(x))
T=lambda d:np.arange(int(d*SR))/SR
def sigh(d=1.5,f0=245,end=150,breath=.5,sc=1.):
    t=T(d);u=t/d;F=end+(f0-end)*np.exp(-3*u)*(1+.006*np.sin(2*np.pi*5*t));ph=2*np.pi*np.cumsum(F)/SR
    v=sum(np.sin(k*ph+k)/k**1.5 for k in range(1,22));v*=np.minimum(1,t/.09)*np.maximum(0,1-u/.8)**1.3
    h=r.normal(size=len(t));h*=np.minimum(1,t/.05)*np.maximum(0,1-u)**1.1
    a=band(v,[(720*sc,90,1),(1150*sc,110,.7),(2800*sc,200,.25)]);b=band(h,[(900*sc,350,1),(1700*sc,500,.8),(3200*sc,900,.5)])
    return a/np.abs(a).max()*(1-breath)+b/np.abs(b).max()*breath
def crowd(n,d,lo,hi,spread,wet):
    y=np.zeros(int((d+spread+2)*SR))
    for _ in range(n):
        m=r.random()<.5;f=r.uniform(105,150) if m else r.uniform(190,280)
        x=sigh(d*r.uniform(.75,1.1),f,f*r.uniform(.55,.7),r.uniform(.3,.6),.87 if m else r.uniform(.97,1.08));i=int(r.beta(2,3)*spread*SR);y[i:i+len(x)]+=x*r.uniform(.3,1)
    if wet:
        h=r.normal(size=int(1.8*SR))*np.exp(-T(1.8)*3);N=len(y)+len(h);w=np.fft.irfft(np.fft.rfft(y,N)*np.fft.rfft(h,N),N)[:len(y)];y=y/np.abs(y).max()+wet*w/np.abs(w).max()
    return y
def wind(d,f,b,lfo,up=0):
    t=T(d);x=r.normal(size=len(t));lo=band(x,[(f,b,1)]);hi=band(x,[(f*2.4,b*1.5,1)]);m=.5+.3*np.sin(2*np.pi*lfo*t)+.15*np.sin(2*np.pi*lfo*2.7*t+1)
    return lo*(1-m*.6)+hi*m*.9
sv('sigh',sigh());sv('crowdsigh',crowd(14,1.4,0,0,.5,.15));sv('bigsigh',crowd(90,2.0,0,0,.55,.8))
sv('jet',wind(6,420,260,.5)+.5*wind(6,120,60,.3));sv('wind',wind(4,380,140,.35))
t=T(6);sv('fall',(wind(6,700,420,1.1)/1.0)/np.abs(wind(6,700,420,1.1)).max()+.16*np.sin(2*np.pi*np.cumsum(350+1250*np.exp(-t*.55))/SR))
y=np.zeros(int(7*SR))
for k in range(7):
    for o,g in((0,1),(.24,.6)):
        q=T(.3);x=np.sin(2*np.pi*(46*q+2.2*(1-np.exp(-q*30))))*np.exp(-q*13)*g+.25*g*np.sin(2*np.pi*95*q)*np.exp(-q*25);i=int((k*.95+o)*SR);y[i:i+len(x)]+=x
sv('heart',y)
q=T(.25);c=r.normal(size=len(q))*np.exp(-q*260)+.9*np.sin(2*np.pi*150*q)*np.exp(-q*45);d=np.roll(c,int(.09*SR))*.45;d[:int(.09*SR)]=0;sv('click',c+d)
b=subprocess.run(["ffmpeg","-v","error","-i","fx/ding.mp3","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout;D=np.frombuffer(b,np.float32);y=np.zeros(4*SR)
for k in range(90):
    p=r.choice([.75,.84,1,1.12,1.26,1.5]);x=np.interp(np.arange(0,len(D)-1,p),np.arange(len(D)),D);i=int(2.4*(r.random()**.55)*SR);e=min(len(x),len(y)-i);y[i:i+e]+=x[:e]*r.uniform(.15,.7)
sv('dings',y)
t=T(4.5);x=r.normal(size=len(t));g=band(x,[(55,30,1),(110,50,.5)]);g/=np.abs(g).max();cr=np.zeros(len(t))
for k in range(38):
    i=int(r.random()*4*SR);z=band(r.normal(size=6000),[(r.uniform(300,1400),300,1)])*np.exp(-np.arange(6000)/700);z/=np.abs(z).max();cr[i:i+6000]+=z[:len(cr)-i]*r.uniform(.1,.5)
sv('rumble',g+cr)
t=T(.6);f=1500-700*t/.6+60*np.sin(2*np.pi*38*t);p=2*np.pi*np.cumsum(f)/SR;sv('brake',(np.sin(p)+.5*np.sin(2.02*p)+.4*np.sin(3.1*p)+.25*r.normal(size=len(t)))*np.minimum(1,t/.02)*np.exp(-t*3.2))
t=T(3);y=np.zeros(len(t))   # cheering "yay": voices rising then held
for _ in range(40):
    f=r.choice([r.uniform(150,210),r.uniform(290,430)]);F=f*(1+.35*np.minimum(1,t/.5))*(1+.012*np.sin(2*np.pi*r.uniform(4,7)*t+r.random()*6));p=2*np.pi*np.cumsum(F)/SR;v=sum(np.sin(k*p)/k**1.1 for k in range(1,14));y+=band(v,[(r.uniform(700,900),130,1),(r.uniform(1300,1700),180,.7),(2900,300,.3)])*np.minimum(1,np.maximum(0,t-r.random()*.35)/.15)*np.maximum(0,1-t/3)
sv('scream',y)
