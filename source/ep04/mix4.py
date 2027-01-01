import re,sys;sys.path.insert(0,'../e3')
s=open('../e3/mix3.py').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
R("sys.path.insert(0,'e3')","sys.path.insert(0,'../e3')")
s=s.replace("e3/pick.json","pick.json").replace("e3/v/","v/").replace("e3/fx/","fx/").replace("'d3.json'","'d4.json'").replace("mix3.wav","mix4.wav").replace("bgm3.wav","bgm4.wav")
i=s.index("tgt=[");j=s.index("s=[];L=[]")
s=s[:i]+"""tgt=[-18.5,-18.5,-18,-18.5,-17.5,-20,-18.5,-19.5,-19,-20]
pre=[.2,.08,.08,.1,.08,.42,.1,.2,.25,.45]; tail=[.25,.35,.4,.3,.22,.4,.35,.45,.7,3.0]
"""+s[j:]
i=s.index("PH=[");j=s.index("cap=[]")
s=s[:i]+"""PH=[["เพื่อนที่ทำงาน","แม่งแดกชานมมึง"],["มึงก็เลย","แปะชื่อไว้"],["มันก็เลย","ไปเปลี่ยนชื่อ","เป็นชื่อมึง"],["มึงก็เลย","เข้าไปนอนเฝ้า","ในตู้เย็น"],["มันก็เลย","ลากกลับบ้าน","ทั้งตู้"],["แม่มันเปิดตู้มา","เจอมึง"],["แม่มันก็เลย","นึกว่าแฟนลูก"],["มึงก็เลย","ได้แต่งงาน"],["แล้วมึงก็เพิ่งเห็น","ข้างแก้ว"],["ป้า","ก็เลย"]]
SHOW={k:k+'...' for k in['เพื่อนที่ทำงาน','มึงก็เลย','มันก็เลย','แม่มันก็เลย','แม่มันเปิดตู้มา','แล้วมึงก็เพิ่งเห็น','ป้า','ก็เลย']}
"""+s[j:]
R("hit=s[9][1]+.75","hit=s[9][1]+1.2")
i=s.index("mus=np.zeros(len(y)+SR*3)");j=s.index("mus=M.reverb(mus)")
s=s[:i]+"""mus=np.zeros(len(y)+SR*3);D=[(cut[i+1] if i<9 else hit)-cut[i] for i in range(10)]
import music4 as Q
F=[Q.robbed,Q.busy,Q.smug(C(2,1)-cut[2]),Q.frozen,Q.chase,Q.none,Q.tender,Q.bridal,Q.stop(C(8,1)-cut[8]-.1),Q.dread]
G=[-28,-27,-27,-29,-25.5,-60,-26.5,-25.5,-27,-26]
for i in range(10):
    z=M.section(D[i],F[i]);z*=db(G[i])/max(rms(z),1e-6) if F[i] is not Q.none else 0;k=int(cut[i]*SR);mus[k:k+len(z)]+=z
"""+s[j:]
i=s.index("add('fanfare'");j=s.index("G=1.62")
s=s[:i]+"""def fade(k,a,b,lv):add(k,a,lv,b,.2)
fade('slurp',0,s[0][0]+.9,-26)
fade('stick',C(1,1)-.3,c[2],-26)
add('shutter',C(2,1)+.25,-22);add('sparkle',C(2,2)+.1,-26)
fade('hum',c[3],c[4],-33);add('teeth',E(3)-.55,-28,c[4]+.05)
fade('steps',c[4],c[5],-25);fade('rattle',c[4],c[5],-29)
add('door',c[5],-26,c[5]+.8);fade('crickets',c[5]+.6,c[6],-32)
add('rice',c[6]+.35,-25);add('rice',C(6,1)-.05,-24);add('rice',E(6)-.05,-24)
fade('bell',c[7],c[8]+.2,-29);add('popper',c[7]+.12,-24)
add('scratch',C(8,1)-.35,-23)
add('power',c[9]+.05,-22);add('mop',C(9,0)+.8,-22);add('thunder',hit-.45,-19,T-.2,.8)
"""+s[j:]
exec(s)
