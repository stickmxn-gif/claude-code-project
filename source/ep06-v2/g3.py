import gen,os,sys,json
from gen import J,H,B,TP,tts
gen.L=[[(J,"[whispering] [ominous] บริษัทมึง... มีพนักงาน... สิบสองคน")],[(J,"[nervous] แต่นับยังไง... [gasps] ก็ได้ สิบสาม!")],
[(J,"[tense] [whispering] หัวหน้าปิดประตู..."),(B,"[menacing] [slowly] มีคนนึงในนี้... [growling] ไม่ใช่พวกเรา!")],[(J,"[suspicious] ไอ้เสื้อแดง! [scoffs] ไม่เคยมีใคร เห็นมันทำงาน!")],
[(J,"[whispering] [scared] ป้าแม่บ้าน... รู้ความลับ... ทุกคน!")],[(J,"[sarcastic] หัวหน้าเอง... [laughs] ก็ไม่มีใครรู้ ว่ามีหน้าที่อะไร!")],
[(J,"[excited] [proudly] มึงเลย... อาสาสืบ!")],[(J,"[whispering] [trembling] แต่ยิ่งสืบ... [gasps] ยิ่งแปลก")],[(J,"[confused] ประตูอัตโนมัติ... [frustrated] ไม่เคยเปิดให้มึง!")],
[(J,"[sad] [voice breaking] วันเกิดมึง... [crying] ไม่เคยมีใครจำได้")],[(J,"[nervous] มึงเปิดรายชื่อพนักงาน... [panicking] ไล่จนบรรทัดสุดท้าย!")],[(J,"[gasps] [shocked] ไม่มี! [whispering] ชื่อมึง...")],
[(J,"[urgent] หัวหน้าสั่ง!"),(B,"[shouting] [angry] ทุกคน! พลิกบัตร!")],[(J,"[ominous] [slowly] สิบสองใบ... เขียนว่า... พนักงาน")],[(J,"[whispering] [terrified] มึงก้มลง... [gulps] มองบัตรตัวเอง...")],
[(J,"[long pause] [deadpan] ผู้มาติดต่อ")],[(J,"[happily] [nostalgic] สามปีก่อน... มึงมาสัมภาษณ์งาน!")],
[(J,"[calm] เขาบอก"),(H,"[cheerfully] [bubbly] นั่งรอตรงนี้ก่อนนะคะ!"),(J,"[sighs] [deadpan] แล้วก็ลืม")],
[(J,"[exhausted] มึงก็เลย... ทำงานให้เขามาสามปี! [sighs] [resigned] นึกว่า... เงินเดือนออกช้า")],[(J,"[furious] [shouting] มึงโกรธมาก! จะลาออกเดี๋ยวนี้! [confused] [quietly] แต่... ลาออกไม่ได้")],
[(J,"[deadpan] เพราะมึง... [sighs] ยังไม่เคยเข้า")],[(H,"[cheerfully] [excited] ขอโทษที่ให้รอนะคะ! [laughs] เชิญสัมภาษณ์ค่ะ!")],[(H,"[sweetly] ไม่ผ่านค่ะ! [giggles] ประสบการณ์... ไม่ถึง")]]
if __name__=="__main__":
    Q=[(i,j,t) for t in(4,6) for i in range(23) for j in range(len(gen.L[i])) if not os.path.exists(f"p/{i}_{j}_{t}.mp3")]
    with TP(2) as p:
        for r in p.map(tts,Q):print(*r,flush=True)
    print("DONE")
