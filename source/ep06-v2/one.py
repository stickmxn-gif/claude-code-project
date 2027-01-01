import json,subprocess,base64,re,difflib,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
from gen import J,H,B,post
from score import load
N=["บริษัทมึงมีพนักงานสิบสองคน","แต่นับยังไงก็ได้สิบสาม","หัวหน้าปิดประตูแล้วบอกว่า","ไอ้เสื้อแดง ไม่เคยมีใครเห็นมันทำงาน","ป้าแม่บ้าน รู้ความลับทุกคน","หัวหน้าเอง ก็ไม่มีใครรู้ว่ามีหน้าที่อะไร","มึงเลยอาสาสืบ","แต่ยิ่งสืบ ก็ยิ่งแปลก","ประตูอัตโนมัติ ไม่เคยเปิดให้มึง","วันเกิดมึง ไม่เคยมีใครจำได้","มึงเปิดรายชื่อพนักงาน ไล่จนบรรทัดสุดท้าย","ไม่มีชื่อมึง!","หัวหน้าเลยสั่งว่า","สิบสองใบ เขียนว่าพนักงาน","มึงก้มลงมองบัตรตัวเอง","ผู้มาติดต่อ","สามปีก่อน มึงมาสัมภาษณ์งาน","เขาบอกมึงว่า","แล้วก็ลืม","มึงก็เลยทำงานให้เขามาสามปี นึกว่าเงินเดือนออกช้า","มึงโกรธมาก จะลาออกเดี๋ยวนี้ แต่ลาออกไม่ได้","เพราะมึงยังไม่เคยเข้า"]
T={'n':(J,"[fast-paced, playful storytelling] "+"\n".join(N)),'b':(B,"[serious] มีคนนึงในนี้ ไม่ใช่พวกเรา\nทุกคน พลิกบัตร!"),'h':(H,"[cheerful] นั่งรอตรงนี้ก่อนนะคะ\nขอโทษที่ให้รอนะคะ เชิญสัมภาษณ์ค่ะ\nไม่ผ่านค่ะ ประสบการณ์ไม่ถึง")}
def go(a):
    k,t,st=a;v,tx=T[k];r=post(f"https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128",{"text":tx,"model_id":"eleven_v3","language_code":"th","voice_settings":{"stability":st},"seed":900+t})
    if not r:return a,'none'
    d=json.loads(r);f=f"w/{k}{t}";open(f+".mp3","wb").write(base64.b64decode(d.pop("audio_base64")));json.dump(d,open(f+".json","w"))
    s=subprocess.run(["curl","-s","-m","100","https://api.elevenlabs.io/v1/speech-to-text","--form-string","model_id=scribe_v1","--form-string","language_code=tha","-F",f"file=@{f}.mp3"],capture_output=True,text=True).stdout;o=json.loads(s).get('text',s[:100])
    x=load(f+".mp3");return a,'len %.1f'%(len(x)/16000),o
if __name__=="__main__":
    with TP(2) as p:
        for r in p.map(go,[('n',0,.5),('n',1,.5),('n',2,1.0),('n',3,.5),('b',0,.5),('b',1,.5),('h',0,.5),('h',1,.5)]):print(*r,flush=True)
