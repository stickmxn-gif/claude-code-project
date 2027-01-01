def ed(f,rs):
    s=open(f).read()
    for a,b in rs:
        assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w').write(s)
s=open('site/kit.js').read()
i=s.index('export function person');j=s.index('// limbs');s=s[:i]+s[i:j].replace("if(kind==","if(K==").replace("||kind==","||K==")+s[j:]
open('site/kit.js','w').write(s)
ed('site/kit.js',[
("export const LOOK={","export const LOOK={boss:{top:'#46557F',cuff:'#fff',in:'#fff',leg:'#33406A',shoe:'#1b2238',hair:'#7B7F8D',face:'boss',skin:'#EDB98C'},a1:{like:'mom',top:'#7FA8D6',cuff:'#5F86B2',leg:'#46557F',shoe:N,hair:'#5B3A2E',face:'nong',plain:1},a2:{like:'pal',top:'#6FB59B',cuff:'#549A80',leg:'#5E6B8C',shoe:W,hair:'#2B2B35',face:'nong'},a3:{like:'pal',top:'#E9A15F',cuff:'#C98443',leg:'#46557F',shoe:W,hair:'#A5673F',face:'nong'},a4:{like:'mom',top:'#E58FA5',cuff:'#C56F86',leg:'#6B4E7D',shoe:W,hair:'#33262B',face:'nong',plain:1},"),
("const c=LOOK[kind],g=","const c=LOOK[kind],K=c.like||kind,SK=c.skin||COL.SK,g="),
("if(K=='mom')body.add(at(box(.5,.62","if(K=='mom'&&!c.plain)body.add(at(box(.5,.62"),
("if(K=='groom'){for","if(K=='boss'){for(const s of[-1,1])body.add(at(box(.2,.11,.05,W,.02,{line:.014}),s*.1,.74,.2,-.7,0,s*-.65));body.add(at(box(.09,.5,.03,R,.02,{line:.012}),0,.4,.31,-.12),at(box(.11,.09,.05,R,.02,{line:.012}),0,.69,.25))}\n if(K=='groom'){for"),
(" else{sh([...top,[.655,.1]"," else if(K=='boss'){sh([[.6,.3],[.67,.22],[.68,-.05],[.6,-.18],[.56,0]],1.15,3.98);for(const s of[-1,1]){hd.add(at(ball(.1,SK),s*.6,-.1,0));const t=M(new THREE.TorusGeometry(.13,.014,6,16,2.4),h,{line:.008});hd.add(at(t,s*.09,.62,.05,0,0,.3))}}\n else{sh([...top,[.655,.1]"),
("const {N,Y,R,C,SK,HL,W}=COL;","const {N,Y,R,C,HL,W}=COL;"),
("export const flat=","export const phone=(t,s=1,{bg='#DDEBFF',b='#fff',fg=N}={})=>{const g=G(box(1.3,2.3,.12,'#1b2238',.1),at(flat(1.18,2.12,glow(bg)),0,0,.068),at(label(t,1.06,t.includes('\\n')?.62:.42,{bg:b,fg,size:.62,r:.06}),0,.35,.075),at(label('หัวหน้า',.55,.18,{bg,fg:'#46557F',size:.85}),-.24,.78,.074));g.scale.setScalar(s);return g};\n// little clouds of a sigh\nexport function puff(s=1){const g=G();for(let i=0;i<5;i++)g.add(at(ball(.09+i*.035,'#fff',{line:.014,cast:false}),i*.17,Math.sin(i*2)*.06+i*.02,0));g.scale.setScalar(s);return g}\nexport const flat="),
])
s=open('site/kit.js').read()
for f in["ball(.125,SK)","cap(.045,.09,SK)","cap(.04,.1,SK)"]:assert f in s
s=s.replace("export function cup","const SK0=COL.SK;export function cup",1);open('site/kit.js','w').write(s)
