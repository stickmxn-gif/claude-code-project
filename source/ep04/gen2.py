import json,subprocess,base64,difflib,re,time
from concurrent.futures import ThreadPoolExecutor as TP
V="cgSgspJ2msm6clMCkdW9"
L=["[deadpan] เพื่อนที่ทำงาน... แม่งแดกชานมมึง",
"[confident] มึงก็เลย... แปะชื่อไว้",
"[shocked] มันก็เลย... ไปเปลี่ยนชื่อเป็นชื่อมึง",
"[determined] มึงก็เลย... เข้าไปนอนเฝ้าในตู้เย็น",
"[panicked] มันก็เลย... ลากกลับบ้านทั้งตู้",
"[quietly] แม่มันเปิดตู้มา... เจอมึง",
"[confused] แม่มันก็เลย... นึกว่าแฟนลูก",
"[exhausted] มึงก็เลย... ได้แต่งงาน",
"[slowly] แล้วมึงก็เพิ่งเห็น... ข้างแก้ว",
"[whispering] ป้าก็เลย..."]
F={"slurp":("someone slurping the last drops of bubble tea through a straw, loud empty cup slurp",1.6),"stick":("rapid sticky notes being slapped onto a surface one after another",2.2),"shutter":("camera shutter with flash pop",0.7),"sparkle":("bright cartoon sparkle ding",0.8),"hum":("old refrigerator humming, cold room tone",4),"teeth":("teeth chattering from cold, cartoon",1.6),"steps":("cartoon fast running footsteps on asphalt",3),"rattle":("heavy refrigerator dragged on a road, bottles rattling inside",3),"door":("fridge door creaking open slowly",1.2),"crickets":("crickets chirping at night, awkward silence",4),"rice":("wet scoop of rice plopped onto a plate, single plop",0.6),"bell":("church wedding bells ringing",3),"popper":("party popper confetti pop",0.7),"scratch":("vinyl record scratch stop",0.9),"power":("lights power down, electrical shut off thunk",1.2),"thunder":("close thunder crack",2.2),"mop":("wooden mop handle knocks on the floor once, echo in a hall",0.9)}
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
    d=json.loads(r);f=f"e4/v/{i}_{t}";open(f+".mp3","wb").write(base64.b64decode(d.pop("audio_base64")));json.dump(d,open(f+".json","w"))
    s=subprocess.run(["curl","-s","-m","100","https://api.elevenlabs.io/v1/speech-to-text","--form-string","model_id=scribe_v1","--form-string","language_code=tha","-F",f"file=@{f}.mp3"],capture_output=True,text=True).stdout
    tx=json.loads(s).get("text","ERR "+s[:150]);n=lambda x:re.sub(r"[^\u0e00-\u0e7f]","",re.sub(r"[\[(].*?[\])]","",x))
    m=subprocess.run(["ffmpeg","-hide_banner","-i",f+".mp3","-af","silenceremove=1:0:-45dB,areverse,silenceremove=1:0:-45dB,areverse,volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    du=re.findall(r"time=\d+:\d+:([\d.]+)",m);vol=re.findall(r"mean_volume: (\S+)",m)
    return (i,t,round(difflib.SequenceMatcher(None,n(L[i]),n(tx)).ratio(),3),du[-1:],vol,tx)
def fx(k):
    r=post("https://api.elevenlabs.io/v1/sound-generation",{"text":F[k][0],"duration_seconds":F[k][1],"prompt_influence":.5})
    if r: open(f"e4/fx/{k}.mp3","wb").write(r)
L[9]="[ominous] ป้า... ก็เลย..."
def z(a):
    L[9]=["[ominous] ป้า... ก็เลย...","[slowly] [mysterious] ป้า... ก็เลย...!","ป้า... ก็เลย......"][a];return tts((9,a))
print(*(tts((0,1)) or ['none']));
for a in range(3):print(*(z(a) or ['none']))
