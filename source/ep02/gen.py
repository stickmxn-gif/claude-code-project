import json,subprocess,base64,difflib,re,time
from concurrent.futures import ThreadPoolExecutor as TP
V="cgSgspJ2msm6clMCkdW9"
L=["[serious] นี่คือเหตุผล... ว่าทำไมคุณควรลาออกค่ะ",
"[sweetly] ข้อแรก หัวหน้าบอกว่า เราอยู่กันแบบครอบครัว",
"[exhausted] [whispers] ค่ะ... ครอบครัวที่ทวงงานตอนตีสอง",
"[calm] ข้อสอง งานไม่หนักเลยค่ะ... แค่ไฟไหม้ทุกวัน",
"[excited] ข้อสาม เงินเดือนเข้าแล้วค่ะ!",
"[sad] อ้าว... ออกแล้วค่ะ",
"[determined] พอกันทีค่ะ! [shouting] ลุกขึ้น! เดินไปหาหัวหน้า!",
"[dramatically] มองตาเขา... แล้วบอกไปเลยว่า...",
"[timidly] รับทราบค่ะ... เดี๋ยวแก้ให้ค่ะ",
"[sighs] ลาออกพรุ่งนี้นะคะ... [deadpan] วันนี้ผ่อนรถก่อน"]
F={"slam":("hand slamming an envelope on a wooden desk with a deep cinematic bass boom hit",1.5),"piano":("short sentimental sweet piano melody, cheesy family drama",4),"scratch":("vinyl record scratch stop, comedic",1),"notif":("rapid phone chat message notification dings, several in a row",2),"fire":("large fire crackling and roaring, distant fire alarm siren",4.5),"slurp":("one loud comedic coffee sip slurp followed by a satisfied ahh",1.8),"cash":("cash register cha-ching followed by angelic heavenly choir chord",3),"wings":("small bird wings flapping away quickly, several",2),"violin":("sad solo violin melody, comedic self pity",3.5),"drums":("epic war drums building up, heroic cinematic percussion",4.5),"heart":("slow tense heartbeat, dramatic suspense",3),"deflate":("balloon deflating, comedic squeaky, short",1.5),"cricket":("crickets chirping in an awkward silence",3),"drawer":("wooden desk drawer slammed shut",1),"trom":("sad trombone fail, wah wah wah, short comedic",2.5)}
def post(u,b,o=None):
    for k in range(5):
        r=subprocess.run(["curl","-s","-m","100",u,"-H","Content-Type: application/json","-d",json.dumps(b)],capture_output=True).stdout
        if b'"detail"' in r[:200]: err=r[:250]; time.sleep(3+3*k); continue
        return r
    print("FAIL",err);return None
def tts(a):
    i,t=a
    r=post(f"https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128",{"text":L[i],"model_id":"eleven_v3","language_code":"th","voice_settings":{"stability":[0.0,0.0,0.5][t]},"seed":100+t*7+i})
    if not r:return
    d=json.loads(r);f=f"v2/{i}_{t}";open(f+".mp3","wb").write(base64.b64decode(d.pop("audio_base64")));json.dump(d,open(f+".json","w"))
    s=subprocess.run(["curl","-s","-m","100","https://api.elevenlabs.io/v1/speech-to-text","--form-string","model_id=scribe_v1","--form-string","language_code=tha","-F",f"file=@{f}.mp3"],capture_output=True,text=True).stdout
    tx=json.loads(s).get("text","ERR "+s[:150]);n=lambda x:re.sub(r"[^\u0e00-\u0e7f]","",re.sub(r"[\[(].*?[\])]","",x))
    m=subprocess.run(["ffmpeg","-hide_banner","-i",f+".mp3","-af","silenceremove=1:0:-45dB,areverse,silenceremove=1:0:-45dB,areverse,volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    du=re.findall(r"time=\d+:\d+:([\d.]+)",m);vol=re.findall(r"mean_volume: (\S+)",m)
    return (i,t,round(difflib.SequenceMatcher(None,n(L[i]),n(tx)).ratio(),3),du[-1:],vol,tx)
def fx(k):
    r=post("https://api.elevenlabs.io/v1/sound-generation",{"text":F[k][0],"duration_seconds":F[k][1],"prompt_influence":.5})
    if r: open(f"fx/{k}.mp3","wb").write(r)
with TP(4) as p:
    A=[p.submit(tts,(i,t)) for i in range(10) for t in range(3)];B=[p.submit(fx,k) for k in F]
    for a in A: print(*(a.result() or ["none"]))
    [b.result() for b in B]
