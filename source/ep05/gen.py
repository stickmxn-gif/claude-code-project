import json,subprocess,base64,difflib,re,time
from concurrent.futures import ThreadPoolExecutor as TP
J="cgSgspJ2msm6clMCkdW9";VO=[J]*15;VO[7]="FGY2WhTYpPnrIDTdsKH5";VO[12]="pqHfZKP75CvOlQylNhV4"
L=["[deadpan] มึงลองนึกภาพ... ถ้าถอนหายใจหนึ่งที... แล้วตัวลอยขึ้นหนึ่งเซน",
"[tired] เช้าวันจันทร์... ยังไม่ทันเปิดคอม... มึงลอยไปสามเซนละ",
"[nervous] หัวหน้าทักมา... ขอคุยแป๊บนึง... หัวมึงชนเพดาน!",
"[matter-of-fact] บ่ายโมง... ทั้งแผนกติดเพดาน... แต่ก็ประชุมกันต่อ",
"[cheerful] บริษัทเห็นโอกาส รื้อลิฟต์ทิ้ง! อยากขึ้นชั้นสิบ... ก็เปิดสลิปเงินเดือนดู",
"[proudly] สายการบินเอาบ้าง! เลิกใช้น้ำมัน... ใช้ฝ่ายบัญชีสี่สิบคน... ช่วงปิดงบ",
"[ominous] จนวันนึง... มีคนส่งเมลผิด... ไปหาคนทั้งโลก",
"[sweetly] ขอแก้อีกนิดนึงนะคะ",
"[seriously] ทั้งโลก... ถอนหายใจพร้อมกัน",
"[surprised] แล้วก็มีข้อความเด้งมา... พรุ่งนี้หยุดนะทุกคน",
"[awestruck] มนุษย์ยิ้มพร้อมกัน ครั้งแรกในประวัติศาสตร์... [deadpan] แล้วก็ร่วงพร้อมกัน",
"[tense] เหลืออีกเมตรเดียวถึงพื้น... หัวหน้าพิมพ์มาอีกบรรทัด",
"[cheerfully] แต่เปิดคอมไว้ด้วยนะ!",
"[deadpan] รอดทุกคน",
"[reluctantly] เออ... หัวหน้าแม่ง ช่วยชีวิตมึงไว้"]
F={"sigh":("one tired young woman sighing heavily, close microphone, single exhale",1.8),"pop":("soft cartoon pop, tiny bubble",0.5),"creak":("office chair squeak creak",0.9),"ding":("phone message notification ding, single",0.6),"whoosh":("fast cartoon whoosh upward",0.7),"bonk":("head bonk on ceiling, cartoon thud with plaster debris",1.0),"pen":("ballpoint pen clicking repeatedly in a quiet meeting room",2.5),"lift":("elevator arrival bell ding, single",0.9),"jet":("wind rushing past an airplane wing, steady",4.5),"crowdsigh":("a few dozen people sighing together, tired",1.8),"heart":("slow heartbeat, tense, deep",3.5),"click":("one big plastic button press click",0.5),"dings":("hundreds of phone notification dings at once, overlapping, growing",2.5),"bigsigh":("huge crowd of thousands of people sighing in unison, long deep exhale, stadium reverb",3),"rumble":("earth cracking and rumbling, ground breaking loose, deep",3.5),"fall":("falling through the sky, loud wind rushing with descending whistle",3.5),"brake":("cartoon tire screech brake, sudden stop",0.8),"wind":("gentle quiet breeze in an empty street",3),"scream":("crowd happily cheering hooray",1.8)}
def post(u,b,o=None):
    for k in range(5):
        r=subprocess.run(["curl","-s","-m","100",u,"-H","Content-Type: application/json","-d",json.dumps(b)],capture_output=True).stdout
        if b'"detail"' in r[:200]: err=r[:250]; time.sleep(3+3*k); continue
        return r
    print("FAIL",err);return None
def tts(a):
    i,t=a
    r=post(f"https://api.elevenlabs.io/v1/text-to-speech/{VO[i]}/with-timestamps?output_format=mp3_44100_128",{"text":L[i],"model_id":"eleven_v3","language_code":"th","voice_settings":{"stability":[0.0,0.0,0.5][t]},"seed":100+t*7+i})
    if not r:return
    d=json.loads(r);f=f"e5/v/{i}_{t}";open(f+".mp3","wb").write(base64.b64decode(d.pop("audio_base64")));json.dump(d,open(f+".json","w"))
    s=subprocess.run(["curl","-s","-m","100","https://api.elevenlabs.io/v1/speech-to-text","--form-string","model_id=scribe_v1","--form-string","language_code=tha","-F",f"file=@{f}.mp3"],capture_output=True,text=True).stdout
    tx=json.loads(s).get("text","ERR "+s[:150]);n=lambda x:re.sub(r"[^\u0e00-\u0e7f]","",re.sub(r"[\[(].*?[\])]","",x))
    m=subprocess.run(["ffmpeg","-hide_banner","-i",f+".mp3","-af","silenceremove=1:0:-45dB,areverse,silenceremove=1:0:-45dB,areverse,volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    du=re.findall(r"time=\d+:\d+:([\d.]+)",m);vol=re.findall(r"mean_volume: (\S+)",m)
    return (i,t,round(difflib.SequenceMatcher(None,n(L[i]),n(tx)).ratio(),3),du[-1:],vol,tx)
def fx(k):
    r=post("https://api.elevenlabs.io/v1/sound-generation",{"text":F[k][0],"duration_seconds":F[k][1],"prompt_influence":.5})
    if r: open(f"e5/fx/{k}.mp3","wb").write(r)
with TP(2) as p:
    A=[p.submit(tts,(i,t)) for i in range(15) for t in range(3)];B=[p.submit(fx,k) for k in F]
    for a in A: print(*(a.result() or ["none"]),flush=True)
    [b.result() for b in B]
