import json,subprocess,base64,difflib,re,time,sys
from concurrent.futures import ThreadPoolExecutor as TP
J="cgSgspJ2msm6clMCkdW9";H="FGY2WhTYpPnrIDTdsKH5";B="pqHfZKP75CvOlQylNhV4"
L=[[(J,"[ominous] บริษัทมึง... มีพนักงานสิบสองคน")],[(J,"[whispering] แต่นับยังไง... ก็ได้สิบสาม!")],
[(J,"[tense] หัวหน้าปิดประตู"),(B,"[menacing] มีคนนึงในนี้... ไม่ใช่พวกเรา")],[(J,"[suspicious] ไอ้เสื้อแดง... ไม่เคยมีใครเห็นมันทำงาน")],
[(J,"[whispering] ป้าแม่บ้าน... รู้ความลับทุกคน")],[(J,"[sarcastic] หัวหน้าเอง... ก็ไม่มีใครรู้ ว่ามีหน้าที่อะไร")],
[(J,"[confident] มึงเลยอาสาสืบ!")],[(J,"[nervous] แต่ยิ่งสืบ... ยิ่งแปลก")],[(J,"[confused] ประตูอัตโนมัติ... ไม่เคยเปิดให้มึง")],
[(J,"[sad] วันเกิดมึง... ไม่เคยมีใครจำได้")],[(J,"[tense] มึงเปิดรายชื่อพนักงาน... ไล่จนบรรทัดสุดท้าย")],[(J,"[shocked] ไม่มี... ชื่อมึง!")],
[(J,"[tense] หัวหน้าสั่ง"),(B,"[shouting] ทุกคน! พลิกบัตร!")],[(J,"[ominous] สิบสองใบ... เขียนว่า พนักงาน")],[(J,"[scared] มึงก้มลง... มองบัตรตัวเอง")],
[(J,"[deadpan] ผู้มาติดต่อ")],[(J,"[nostalgic] สามปีก่อน... มึงมาสัมภาษณ์งาน")],
[(J,"[deadpan] เขาบอก"),(H,"[cheerfully] นั่งรอตรงนี้ก่อนนะคะ"),(J,"[deadpan] แล้วก็ลืม")],
[(J,"[resigned] มึงก็เลย... ทำงานให้เขามาสามปี... นึกว่าเงินเดือนออกช้า")],[(J,"[furious] มึงโกรธมาก! จะลาออกเดี๋ยวนี้! [hesitant] แต่... ลาออกไม่ได้")],
[(J,"[deadpan] เพราะมึง... ยังไม่เคยเข้า")],[(H,"[cheerfully] ขอโทษที่ให้รอนะคะ เชิญสัมภาษณ์ค่ะ!")],[(H,"[sweetly] ไม่ผ่านค่ะ... ประสบการณ์ไม่ถึง")]]
def post(u,b):
    for k in range(4):
        r=subprocess.run(["curl","-s","-m","100",u,"-H","Content-Type: application/json","-d",json.dumps(b)],capture_output=True).stdout
        if b'"detail"' in r[:300]:
            err=r[:300]
            if b'quota' in err: break
            time.sleep(3+3*k);continue
        return r
    print("FAIL",err.decode()[:250],flush=True);return None
def tts(a):
    i,j,t=a;v,tx=L[i][j]
    r=post(f"https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128",{"text":tx,"model_id":"eleven_v3","language_code":"th","voice_settings":{"stability":0.0},"seed":300+t*7+i})
    if not r:return (i,j,t,"none")
    d=json.loads(r);f=f"p/{i}_{j}_{t}";open(f+".mp3","wb").write(base64.b64decode(d.pop("audio_base64")));json.dump(d,open(f+".json","w"))
    s=subprocess.run(["curl","-s","-m","100","https://api.elevenlabs.io/v1/speech-to-text","--form-string","model_id=scribe_v1","--form-string","language_code=tha","-F",f"file=@{f}.mp3"],capture_output=True,text=True).stdout
    try:o=json.loads(s).get("text","ERR "+s[:150])
    except Exception:o="ERR"
    n=lambda x:re.sub(r"[^\u0e00-\u0e7f]","",re.sub(r"[\[(].*?[\])]","",x))
    return (i,j,t,round(difflib.SequenceMatcher(None,n(tx),n(o)).ratio(),3),o)
if __name__=="__main__":
    print(sum(len(x[1]) for l in L for x in l))
    print(tts((0,0,0)))
