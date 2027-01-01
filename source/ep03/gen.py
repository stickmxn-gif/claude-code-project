import json,subprocess,base64,difflib,re,time
from concurrent.futures import ThreadPoolExecutor as TP
V="cgSgspJ2msm6clMCkdW9"
L=["[deadpan] สามสัญญาณ... ว่าหัวหน้าแม่งไว้ใจมึงมาก",
"[annoyed] ข้อแรก วันอาทิตย์... แม่งก็ยังทัก",
"[sarcastic] คิดถึงกูขนาดนั้นเลย?",
"[frustrated] ข้อสอง งานคนอื่น... ก็โยนมาให้มึง",
"[exhausted] เออ... กูเก่งไง",
"[mocking] ข้อสาม มันบอก... ทำเหมือนเป็นบริษัทตัวเองเลย",
"[menacing] ได้... กูจัดให้",
"[deadpan] กูไล่แม่งออกเลย",
"[nervous] พี่... หนูลาออกนะ",
"[overly sweet] น้องคะ... เราอยู่กันแบบครอบครัวนะคะ"]
F={"fanfare":("short out of tune trumpet fanfare, pathetic, comedic",1.8),"clap":("two people clapping slowly, sparse awkward applause",2.5),"waves":("gentle beach waves and seagulls",4),"splash":("big water splash, person bursting out of the sea",1.5),"drip":("single water drop drip, clear",0.6),"folders":("many heavy folders and paper stacks dropping one after another rapidly thud",3),"crash":("huge pile of folders and papers collapsing",1.6),"whistle":("sad descending slide whistle, comedic",1.3),"sparkle":("bright cartoon teeth sparkle ding",0.8),"pat":("hand patting a shoulder firmly, one single pat",0.5),"creak":("office leather chair slowly creaking while turning",1.3),"purr":("cat purring then a short soft meow",2.5),"thunder":("close thunder crack",2.2),"rain":("steady rain falling on pavement",4),"clock":("wall clock ticking in a silent room",4),"poof":("cartoon magic poof transformation",0.8),"stamp":("heavy rubber stamp slam on a desk",0.6)}
def post(u,b,o=None):
    for k in range(5):
        r=subprocess.run(["curl","-s","-m","100",u,"-H","Content-Type: application/json","-d",json.dumps(b)],capture_output=True).stdout
        if b'"detail"' in r[:200]: err=r[:250]; time.sleep(3+3*k); continue
        return r
    print("FAIL",err);return None
def tts(a):
    i,t=a
    r=post(f"https://api.elevenlabs.io/v1/text-to-speech/{'FGY2WhTYpPnrIDTdsKH5' if i==8 else V}/with-timestamps?output_format=mp3_44100_128",{"text":L[i],"model_id":"eleven_v3","language_code":"th","voice_settings":{"stability":[0.0,0.0,0.5][t]},"seed":100+t*7+i})
    if not r:return
    d=json.loads(r);f=f"e3/v/{i}_{t}";open(f+".mp3","wb").write(base64.b64decode(d.pop("audio_base64")));json.dump(d,open(f+".json","w"))
    s=subprocess.run(["curl","-s","-m","100","https://api.elevenlabs.io/v1/speech-to-text","--form-string","model_id=scribe_v1","--form-string","language_code=tha","-F",f"file=@{f}.mp3"],capture_output=True,text=True).stdout
    tx=json.loads(s).get("text","ERR "+s[:150]);n=lambda x:re.sub(r"[^\u0e00-\u0e7f]","",re.sub(r"[\[(].*?[\])]","",x))
    m=subprocess.run(["ffmpeg","-hide_banner","-i",f+".mp3","-af","silenceremove=1:0:-45dB,areverse,silenceremove=1:0:-45dB,areverse,volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    du=re.findall(r"time=\d+:\d+:([\d.]+)",m);vol=re.findall(r"mean_volume: (\S+)",m)
    return (i,t,round(difflib.SequenceMatcher(None,n(L[i]),n(tx)).ratio(),3),du[-1:],vol,tx)
def fx(k):
    r=post("https://api.elevenlabs.io/v1/sound-generation",{"text":F[k][0],"duration_seconds":F[k][1],"prompt_influence":.5})
    if r: open(f"e3/fx/{k}.mp3","wb").write(r)
with TP(4) as p:
    A=[p.submit(tts,(i,t)) for i in range(10) for t in range(3)];B=[p.submit(fx,k) for k in F]
    for a in A: print(*(a.result() or ["none"]))
    [b.result() for b in B]
