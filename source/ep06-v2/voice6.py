import json,subprocess,numpy as np
SR=48000;D0=json.load(open('t6a.json'));sp=D0['sp'];n0=D0['n']
def load(p):return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
rms=lambda x:max(1e-6,(lambda e:e[e>=e.max()*.02].mean()**.5)((x[:len(x)//960*960].reshape(-1,960)**2).mean(1)))
KEEP=.2
# shot: [(file, level dB, [(phrase to find, caption, highlight, anchor in acting seconds)...], stop phrase)]
V=[[('0_0_6',-19,[('บริษัทมึง','บริษัทมึง...',0,None),('มีพนักงาน','มีพนักงาน',0,None),('สิบสองคน','12 คน',1,None)])],
[('1_0_4',-18.5,[('แต่นับยังไง','แต่นับยังไง',0,.05),('ก็ได้','ก็ได้ 13!',1,1.75)])],
[('2_0_4',-19,[('หัวหน้าปิดประตู','หัวหน้าปิดประตู',0,0)]),('2_1_6',-18,[('มีคนนึง','“มีคนนึงในนี้...',0,1.0),('ไม่ใช่พวกเรา','ไม่ใช่พวกเรา!”',1,None)])],
[('3_0_4',-18.5,[('ไอ้เสื้อแดง','ไอ้เสื้อแดง!',0,0),('ไม่เคยมีใคร','ไม่เคยมีใคร',0,None),('เห็นมัน','เห็นมันทำงาน!',1,None)])],
[('4_0_4',-19.5,[('ป้าแม่บ้าน','ป้าแม่บ้าน...',0,.1),('รู้ความลับ','รู้ความลับ',0,None),('ทุกคน','ทุกคน!',1,1.95)])],
[('5_0_4',-18.5,[('หัวหน้าเอง','หัวหน้าเอง...',0,0),('ก็ไม่มีใครรู้','ก็ไม่มีใครรู้',0,None),('ว่ามีหน้าที่','ว่ามีหน้าที่อะไร!',1,None)])],
[('6_0_6',-18,[('มึงเลย','มึงเลย...',0,.5),('อาสาสืบ','อาสาสืบ!',1,1.75)])],
[('7_0_8',-19.5,[('แต่ยิ่งสืบ','แต่ยิ่งสืบเท่าไหร่...',0,0),('มันก็ยิ่ง','มันก็ยิ่งแปลก!',1,1.95)])],
[('8_0_6',-18.5,[('ประตูอัตโนมัติ','ประตูอัตโนมัติ',0,.05),('ไม่เคยเปิด','ไม่เคยเปิดให้มึง!',1,1.6)])],
[('9_0_6',-18.5,[('วันเกิดมึง','วันเกิดมึง...',0,.1),('ไม่เคยมีใคร','ไม่เคยมีใครจำได้',1,1.6)])],
[('10_0_6',-18.5,[('มึงเปิด','มึงเปิดรายชื่อพนักงาน',0,.05),('ไล่จน','ไล่จนบรรทัดสุดท้าย!',1,1.6)])],
[('11_0_4',-18,[('ไม่มี','ไม่มี!',1,.5),('ชื่อมึง','ชื่อมึง...',0,1.6)])],
[('12_0_8',-18.5,[('แล้วหัวหน้า','แล้วหัวหน้าก็สั่ง',0,0)],'ทุกคน'),('12_1_6',-16.5,[('ทุกคน','“ทุกคน!',1,None),('พลิกบัตร','พลิกบัตร!”',1,None)])],
[('13_0_6',-19,[('สิบสองใบ','12 ใบ...',0,.2),('เขียนว่า','เขียนว่า',0,None),('พนักงาน','“พนักงาน”',1,2.5)])],
[('14_0_6',-19.5,[('มึงก้มลง','มึงก้มลง...',0,.1),('มองบัตร','มองบัตรตัวเอง...',1,1.9)])],
[('15_0_4',-18,[('ผู้มาติดต่อ','“ผู้มาติดต่อ”',1,.75)])],
[('16_0_4',-18.5,[('สามปีก่อน','สามปีก่อน...',0,0),('มึงมา','มึงมาสัมภาษณ์งาน!',1,1.35)])],
[('17_0_8',-19,[('แล้วเขา','แล้วเขาก็บอกมึงว่า',0,0)]),('17_1_4',-18,[('นั่งรอ','“นั่งรอตรงนี้ก่อนนะคะ!”',0,None)]),('17_2_4',-19,[('แล้วก็ลืม','แล้วก็ลืม',1,None)])],
[('18_0_6',-18.5,[('มึงก็เลย','มึงก็เลย...',0,0),('ทำงานให้','ทำงานให้เขามา 3 ปี!',0,None),('นึกว่า','นึกว่า...',0,2.7),('เงินเดือน','เงินเดือนออกช้า',1,None)])],
[('19_0_4',-17,[('มึงโกรธมาก','มึงโกรธมาก!',0,0),('จะลาออก','จะลาออกเดี๋ยวนี้!',1,.95),('แต่','แต่...',0,2.85),('ลาออกไม่ได้','ลาออกไม่ได้',1,None)])],
[('20_0_6',-18.5,[('เพราะมึง','เพราะมึง...',0,.3),('ยังไม่เคยเข้า','ยังไม่เคยเข้า',1,2.15)])],
[('21_0_4',-18,[('ขอโทษ','“ขอโทษที่ให้รอนะคะ!”',0,.45),('เชิญ','“เชิญสัมภาษณ์ค่ะ!”',1,2.05)])],
[('22_0_6',-18,[('ไม่ผ่านค่ะ','“ไม่ผ่านค่ะ!”',1,.95),('ประสบการณ์','“ประสบการณ์...',0,None),('ไม่ถึง','ไม่ถึง”',1,None)])]]
H=240
def take(f,ph,stop=None):   # cut into phrases at the quietest point before each one, trim long pauses
    x=load(f'p/{f}.mp3');al=json.load(open(f'p/{f}.json'))['alignment'];tx=''.join(al['characters']);st=al['character_start_times_seconds'];en=al['character_end_times_seconds']
    q=x[:len(x)//H*H].reshape(-1,H);e=np.sqrt((q**2).mean(1));e=np.convolve(e,np.ones(5)/5,'same');th=max(.003,e.max()*.03)
    def quiet(t):
        b=int(t*SR/H);a=max(0,b-50);a2=min(len(e),b+6);k=a+int(np.argmin(e[a:a2]+np.linspace(.15,0,a2-a)*e.max()*.1));return k
    pos=0;ix=[]
    for p,*_ in ph:k=tx.index(p,pos);ix.append(k);pos=k+len(p)
    B=[0]+[quiet(st[k]) for k in ix[1:]];endk=int((st[tx.index(stop,pos)]-.01)*SR/H) if stop else len(e);B.append(endk);out=[]
    for j in range(len(ph)):
        a,b=B[j],B[j+1];L=np.where(e[a:b]>th)[0]
        if not len(L):raise SystemExit('silent '+f+ph[j][0])
        a0,b0=a+max(0,L[0]-4),min(b,a+L[-1]+10);keep=[];run=[]
        for k in range(a0,b0):
            if e[k]>th:
                m=int(KEEP*SR/H)
                if len(run)>m:run=run[:m//2]+run[-(m//2):]
                keep+=run+[k];run=[]
            else:run.append(k)
        keep+=run;seg=[];s=p=keep[0]
        for k in keep[1:]+[None]:
            if k is None or k!=p+1:
                z=x[s*H:(p+1)*H].copy();n=min(240,len(z)//2);z[:n]*=np.linspace(0,1,n);z[-n:]*=np.linspace(1,0,n);seg.append(z);s=k
            p=k
        # where the first spoken word starts inside the phrase (breaths and laughs may come first)
        w=max(0,(st[ix[j]]*SR-a0*H)/SR);out.append((np.concatenate(seg),min(w,.9*sum(map(len,seg))/SR)))
    return out,rms(x)
S=[];cap=[];n=[]
for i,segs in enumerate(V):
    t=.05;C=[]
    for sg in segs:
        ph,r=take(sg[0],sg[2],sg[3] if len(sg)>3 else None);g=10**(sg[1]/20)/r
        for (x,w),(p,c,h,A) in zip(ph,sg[2]):
            a=t
            if A is not None:a=max(t,A/sp[i]-w)
            S.append([i,a,x*g]);C.append([i,a+min(w,.35) if 0 else a,c,h]);t=a+len(x)/SR+.05
    need=int(np.ceil((t+.1)*30));n.append(max(n0[i],need))
    for k,q in enumerate(C):cap.append([i,q[1],C[k+1][1] if k+1<len(C) else t+.25,q[2],q[3]])
c=[sum(n[:i]) for i in range(24)];json.dump(dict(d=D0['d'],sp=sp,n=n,n0=n0,c=c,c0=D0['c']),open('t6.json','w'))
y=np.zeros(int((c[-1]/30+2.4)*SR))
for i,a,x in S:k=int((c[i]/30+a)*SR);y[k:k+len(x)]+=x
np.save('voice.npy',y);json.dump([[i,c[i]+round(a*30),min(c[i+1]-1,c[i]+round(b*30)),t,h] for i,a,b,t,h in cap],open('vcap.json','w'),ensure_ascii=False)
print('total',c[-1]/30+2.2,'extra',[(i+1,a-b) for i,(a,b) in enumerate(zip(n,n0)) if a>b])
for q in cap:print(q[0]+1,round(q[1],2),round(q[2],2),q[3],end=' | ')
