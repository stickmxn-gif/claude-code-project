import json,wave,array,math
w=wave.open('voice.wav');a=array.array('h',w.readframes(w.getnframes()));sr=48000;N=int(18.9*30)
rms=[]
for i in range(N):
    s=a[int(i/30*sr):int((i+1.4)/30*sr)]
    rms.append(math.sqrt(sum(x*x for x in s)/len(s)) if len(s) else 0)
p=sorted(rms)[int(N*.92)]
al=json.load(open('jessica.json'))["alignment"]
def ch(t):
    for c,s,e in zip(al["characters"],al["character_start_times_seconds"],al["character_end_times_seconds"]):
        if s<=t*1.1<e:return c
    return ' '
env=[];wid=[];pe=0;pw=1
for i,r in enumerate(rms):
    v=min(1,r/p); v=0 if v<.07 else v**.7
    c=ch(i/30)
    W=1
    if c in 'โออูุวู':W=.62
    elif c in 'ีิึืเแ':W=1.2
    if c in 'มบพปผภ':v*=.25
    elif c in 'าแะั':v=min(1,v*1.15)
    elif c in 'ีิูุึื':v*=.6
    pe=pe*.35+v*.65;pw=pw*.5+W*.5
    env.append(round(pe if pe>.06 else 0,3));wid.append(round(pw,3))
t=dict(k=3.6,n1=3.96,c1=6.02,e1=7.5,n2=7.71,f2=8.6,c2=10.02,e2=11.45,n3=11.53,c3=13.0,e3=16.2,out=16.3,pro=17.0)
cap=[(3.92,4.45,'ข้อแรก',1),(4.45,6.02,'คุณตอบว่า “รับทราบค่ะ”',0),(6.02,7.5,'ทั้งที่ยังไม่ได้อ่าน',1),
(7.62,8.5,'ข้อที่สอง',1),(8.5,10.02,'คุณทำหน้าเครียดใส่จอ',0),(10.02,11.45,'ทั้งที่จอว่างเปล่า',1),
(11.6,12.9,'และข้อที่สาม',1),(12.9,14.5,'คุณเดินถือเอกสารไปมา',0),(14.5,16.0,'ทั้งที่ไม่มีที่ไป',1),
(16.3,16.98,'เนี่ยแหละค่ะ',0),(16.98,18.9,'มืออาชีพ',1)]
json.dump(dict(t=t,env=env,wid=wid,cap=[dict(a=a,b=b,x=x,h=h,z=120 if x=='มืออาชีพ' else 80) for a,b,x,h in cap]),open('data.json','w'),ensure_ascii=False)
