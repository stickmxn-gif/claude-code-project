import json,subprocess,base64,sys
sys.path.append('../e6b')
from concurrent.futures import ThreadPoolExecutor as TP
from gen import J,H,B,post
N=['เมื่อคืนวันอังคาร มึงนอนตอนเที่ยงคืน', 'ตื่นมา เป็นวันพฤหัส', 'มึงนึกว่านอนเพลิน แต่ปฏิทินก็ไม่มีวันพุธ', 'ไปถามแม่ แม่บอกว่า', 'เปิดเน็ตหา มันถามว่า หมายถึงพุงใช่ไหม', 'เพื่อนมึงที่เกิดวันพุธ เป่าเค้กอยู่ แต่จำไม่ได้ว่าเป่าทำไม', 'แล้วสีเขียว ก็หายไปจากโลก', 'ต้นไม้เทา ไฟจราจรเหลือสองสี รถติดตั้งแต่เช้า', 'มีรถขนของ ทำใบไม้สีเขียวหล่นไว้ใบนึง', 'มึงแอบตามไป จนเจอโกดังท้ายเมือง', 'ข้างในมีวันพุธ ซ้อนกันเป็นพันกล่อง', 'บางกล่องยังบ่นอยู่ว่า', 'มึงตะโกนลั่น ใครขโมยวันพุธไป!', 'พนักงานเปิดแฟ้ม แล้วบอกว่า', 'ในสัญญา เป็นลายเซ็นมึง', 'เมื่อคืนวันอังคาร มึงโหลดแอปแต่งรูปหมา', 'เงื่อนไขแปดสิบหน้า มึงกดยอมรับในศูนย์จุดสามวิ', 'มึงถามว่า แล้วกูได้อะไร', 'มึงเดินคอตกกลับบ้าน แล้วสีม่วง ก็เริ่มซีด', 'มือถือเด้งว่า คิวถัดไป วันเสาร์']
MO='XrExE9yKIg1WjnnlVkGX'
T={'n':(J,"[fast-paced, energetic, playful storytelling] "+"\n".join(N)),'m':(MO,"[annoyed] พุธไหน ลูกใคร!"),'b':(B,"[tired, grumbling] เพิ่งกลางอาทิตย์เองเหรอวะ"),'h':(H,"[cheerful] ไม่ได้ขโมยค่ะ มีคนขาย\nได้หูหมาค่ะ")}
def go(a):
    k,t,st=a;v,tx=T[k];r=post(f"https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128",{"text":tx,"model_id":"eleven_v3","language_code":"th","voice_settings":{"stability":st},"seed":700+t})
    if not r:return a,'none'
    d=json.loads(r);f=f"w/{k}{t}"
    if 'audio_base64' not in d:return a,str(d)[:200]
    open(f+".mp3","wb").write(base64.b64decode(d.pop("audio_base64")));json.dump(d,open(f+".json","w"))
    s=subprocess.run(["curl","-s","-m","100","https://api.elevenlabs.io/v1/speech-to-text","--form-string","model_id=scribe_v1","--form-string","language_code=tha","-F",f"file=@{f}.mp3"],capture_output=True,text=True).stdout
    l=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f+".mp3"],capture_output=True,text=True).stdout.strip()
    return a,l,json.loads(s).get('text',s[:100])
if __name__=="__main__":
    with TP(2) as p:
        for r in p.map(go,[('n',4,.5),('n',5,.5),('n',6,.5),('n',7,.5)]):print(*r,flush=True)
