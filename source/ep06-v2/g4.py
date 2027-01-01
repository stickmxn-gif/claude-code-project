import gen,g3,os
from gen import J,TP,tts
gen.L[7]=[(J,"[whispering] [scared] แต่ยิ่งสืบเท่าไหร่... [gasps] มันก็ยิ่งแปลก!")];gen.L[12][0]=(J,"[urgent] แล้วหัวหน้า ก็สั่งทุกคน!");gen.L[17][0]=(J,"[calm] แล้วเขาก็บอกมึงว่า...");gen.L[14]=[(J,"[whispering] [terrified] มึง... ก้มลงมองบัตรตัวเอง... [gulps]")]
if __name__=="__main__":
    with TP(2) as p:
        for r in p.map(tts,[(i,0,t) for i in(7,12,17,14) for t in(8,10)]):print(*r,flush=True)
