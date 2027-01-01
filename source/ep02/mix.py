import subprocess,json,wave
import numpy as np
SR=48000
def load(f,extra=""):
    b=subprocess.run(["ffmpeg","-v","error","-i",f,"-af",extra+"aresample=48000","-ac","1","-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(b,np.float32).copy()
db=lambda x:10**(x/20)
def rms(x):
    f=x[:len(x)//960*960].reshape(-1,960);e=(f**2).mean(1);e=e[e>e.max()*.01];return e.mean()**.5
def trim(x):
    i=np.where(np.abs(x)>.012)[0];return x[max(0,i[0]-1400):i[-1]+3500]
tgt=[-18,-18,-21,-18.5,-16.5,-21,-15.5,-19,-21,-19]
gap=[.35,.35,.45,.4,.45,.5,.3,1.0,.95,1.3]
def voice(t):
    out=[];st=[];pos=0.15
    for i in range(10):
        x=trim(load(f"v2/{i}_{t}.mp3","atempo=1.07,"));x*=db(tgt[i])/rms(x)
        x[-1500:]*=np.linspace(1,0,1500);st.append((pos,pos+len(x)/SR));out.append((pos,x));pos+=len(x)/SR+gap[i]
    y=np.zeros(int(pos*SR)+SR//2,np.float32)
    for p,x in out:
        k=int(p*SR);y[k:k+len(x)]+=x
    return y,st
def lim(y):
    p=np.abs(y);n=240;p=np.pad(p,(0,-len(p)%n)).reshape(-1,n).max(1)
    g=np.minimum(1,.84/np.maximum(p,1e-6));g=np.minimum.reduce([np.roll(g,k) for k in range(-4,5)]);g=np.convolve(np.pad(g,4,mode='edge'),np.ones(9)/9,'valid')
    return np.clip(y*np.interp(np.arange(len(y)),np.arange(len(g))*n+n/2,g),-.87,.87)
def save(f,y):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-b:a","192k",f],input=lim(y*1.68).astype(np.float32).tobytes(),check=True)
for t,n in((0,"A"),(2,"B")):
    y,s=voice(t);print(n,[(round(a,2),round(b,2)) for a,b in s],round(len(y)/SR,2))
    if n=="A":json.dump(s,open("times.json","w"))
    z=y.copy()
    def add(k,at,lv,end=None,fo=.15):
        x=load(f"fx/{k}.mp3");x=x*(db(lv)/rms(x))
        if end: x=x[:int((end-at)*SR)]
        m=min(len(x),int(fo*SR));x[-m:]*=np.linspace(1,0,m);i=max(0,int(at*SR));x=x[:len(z)-i];z[i:i+len(x)]+=x
    S=lambda i:s[i][0]; E=lambda i:s[i][1]
    add("slam",0,-20,E(0)+.2);add("piano",S(1),-29,E(1)+.12,.05);add("scratch",E(1)+.08,-22,S(2)+.25);add("notif",E(2)-.7,-27,S(3))
    add("fire",S(3)-.15,-31,E(3)+.35);add("slurp",E(3)+.02,-24,S(4)+.6);add("cash",E(4)-.25,-24,S(5)-.03)
    add("wings",S(5)+.1,-28);add("violin",S(5)+.2,-29,S(6)-.05);add("drums",S(6),-26,E(6)+.25,.3);add("heart",S(7),-26,E(7)+.12,.05)
    add("deflate",E(8)+.0,-27,E(8)+.7);add("cricket",E(8)+.1,-31,S(9)+.4);add("drawer",E(9)+.12,-19);add("trom",E(9)+.35,-25)
    save(f"/home/user/ep02-voice-{n}.mp3",z)
