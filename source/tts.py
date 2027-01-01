import json,subprocess,base64,sys
T="สามอย่างที่บอกว่า คุณทำงานเก่งขึ้นโดยที่ไม่รู้ตัวนะคะ ... ข้อแรก คุณตอบว่ารับทราบค่ะ ทั้งที่ยังไม่ได้อ่าน ... ข้อที่สอง คุณทำหน้าเครียดใส่จอ ทั้งที่จอว่างเปล่า ... และข้อที่สาม คุณเดินถือเอกสารไปมา ทั้งที่ไม่มีที่ไป ... เนี่ยแหละค่ะ มืออาชีพ"
for n,v in [("sarah","EXAVITQu4vr4xnSDxMaL"),("jessica","cgSgspJ2msm6clMCkdW9")]:
    r=subprocess.run(["curl","-s",f"https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128","-H","Content-Type: application/json","-d",json.dumps({"text":T,"model_id":"eleven_v3","language_code":"th"})],capture_output=True,text=True).stdout
    d=json.loads(r)
    if "audio_base64" not in d: print(n,r[:400]);continue
    open(n+".mp3","wb").write(base64.b64decode(d.pop("audio_base64")))
    json.dump(d,open(n+".json","w"),ensure_ascii=False)
    a=d["alignment"]; print(n,a["character_end_times_seconds"][-1])
    s=subprocess.run(["curl","-s","https://api.elevenlabs.io/v1/speech-to-text","--form-string","model_id=scribe_v1","-F",f"file=@{n}.mp3"],capture_output=True,text=True).stdout
    print(json.loads(s).get("text",s[:300]))
