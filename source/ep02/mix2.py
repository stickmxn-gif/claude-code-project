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
gap=[.35,.35,.45,1.05,.7,.55,.3,1.0,1.0,2.0]
OFF={}
def voice(t):
    out=[];st=[];pos=0.15
    for i in range(10):
        x=load(f"v2/{i}_{t}.mp3","atempo=1.07,");OFF[i]=max(0,np.where(np.abs(x)>.012)[0][0]-1400)/SR;x=trim(x);x*=db(tgt[i])/rms(x)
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
for t,n in((0,"A"),):
    y,s=voice(t);print(n,[(round(a,2),round(b,2)) for a,b in s],round(len(y)/SR,2))
    env=[];wid=[];caps=[]
    N=int(len(y)/SR*30);R=[float(np.sqrt((y[int(k/30*SR):int((k+1.4)/30*SR)]**2).mean()+1e-12)) for k in range(N)]
    al=[json.load(open(f"v2/{i}_{t}.json"))["alignment"] for i in range(10)]
    T=lambda i,c:s[i][0]+al[i]["character_start_times_seconds"][c]/1.07-OFF[i]
    pe=0;pw=1
    for k in range(N):
        tt=k/30;v=0;W=1
        for i,(a,b) in enumerate(s):
            if a<=tt<b:
                v=min(1,R[k]/(db(tgt[i])*1.5));v=0 if v<.08 else v**.7
                c=' '
                for q in range(len(al[i]["characters"])):
                    if T(i,q)<=tt:c=al[i]["characters"][q]
                if c in 'โออูุวู':W=.62
                elif c in 'ีิึืเแ':W=1.2
                if c in 'มบพปผภ':v*=.25
                elif c in 'ีิูุึื':v*=.65
        pe=pe*.35+v*.65;pw=pw*.5+W*.5;env.append(round(pe if pe>.06 else 0,3));wid.append(round(pw,3))
    PH=[[],["ข้อแรก","หัวหน้าบอกว่า","เราอยู่กันแบบ|ครอบครัว"],["ค่ะ|...","ครอบครัว","ทวงงานตอนตีสอง"],["ข้อสอง","งานไม่หนักเลยค่ะ","แค่ไฟไหม้ทุกวัน"],["ข้อสาม","เงินเดือนเข้าแล้วค่ะ!"],["อ้าว|...","ออกแล้วค่ะ"],["พอกันทีค่ะ!","ลุกขึ้น!","เดินไปหาหัวหน้า!"],["มองตาเขา|...","แล้วบอกไปเลยว่า|..."],["รับทราบค่ะ|...","เดี๋ยวแก้ให้ค่ะ"],["ลาออกพรุ่งนี้นะคะ|...","วันนี้ผ่อนรถก่อน"]]
    for i,ps in enumerate(PH):
        tx="".join(al[i]["characters"]);st=[max(s[i][0]-.05,T(i,tx.index(p.split("|")[0]))-.04) for p in ps]+[s[i][1]+.25]
        for j,p in enumerate(ps): caps.append(dict(i=i,a=round(st[j],3),b=round(st[j+1],3),x=p.replace("|",""),h=j==len(ps)-1))
    json.dump(dict(s=s,env=env,wid=wid,cap=caps,N=N),open("d2.json","w"),ensure_ascii=False)
    print([(c["a"],c["x"]) for c in caps])
    if n=="A":pass
    z=y.copy()
    def add(k,at,lv,end=None,fo=.15):
        x=load(f"fx/{k}.mp3");q=np.where(np.abs(x)>np.abs(x).max()*.08)[0];x=x[max(0,q[0]-400):];x=x*(db(lv)/rms(x))
        if end: x=x[:int((end-at)*SR)]
        m=min(len(x),int(fo*SR));x[-m:]*=np.linspace(1,0,m);i=max(0,int(at*SR));x=x[:len(z)-i];z[i:i+len(x)]+=x
    S=lambda i:s[i][0]; E=lambda i:s[i][1]
    add("slam",0,-20,E(0)+.2);add("piano",S(1),-29,E(1)+.12,.05);add("scratch",E(1)+.08,-22,S(2)+.25);add("notif",E(2)-.7,-27,S(3))
    add("fire",S(3)-.15,-31,E(3)+.35);add("slurp",E(3)+.02,-24,S(4)+.05);add("cash",E(4)-.25,-24,S(5)-.03,.05)
    add("wings",S(5)+.1,-28);add("violin",S(5)+.2,-29,S(6)-.05);add("drums",S(6),-26,E(6)+.25,.3);add("heart",S(7),-26,E(7)+.12,.05)
    add("deflate",E(8)+.0,-27,E(8)+.7);add("cricket",E(8)+.1,-31,S(9)+.4);add("drawer",E(9)+.12,-19);add("trom",E(9)+.35,-25)
    save(f"mixA.mp3",z)
