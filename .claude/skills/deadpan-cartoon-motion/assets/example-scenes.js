// Cut list: {d: seconds, cap: caption, hi: punchline colour, f: (t, D) => svg}. t and D are seconds inside the cut.
const CUTS=[
// wide, slow push: establish place and the normal state
{d:1.6,cap:'เช้าวันธรรมดา',f:(t,D)=>scene({K:{z:lp(1,1.12,t/D)},bg:BED({h:7,m:0}),c:CH('lead',540,1230,1.12,{noleg:1,hL:[-90,20],hR:[90,20],nod:.3},'sleepy',{fl:0})+BLANKET(6+6*sn(G*3))})},
// close-up, blurred set: pose to pose, then hold the face
{d:1.6,cap:'มีบางอย่างผิดปกติ',hi:1,f:(t,D)=>scene({K:addK({z:lp(1,1.14,bk(t,.35,.3))},shk(t,.38,18)),bg:BED({h:7,m:0}),cm:[700,760,2.2],blur:9,
 over:CH('lead',540,1640,2.2,kf(t,[[0,{turn:-.5}],[.3,{turn:-.6,tilt:6,sq:.97},.2],[.5,{turn:0,tilt:-10,sq:1.04},.16],[.7,{sq:1},.15]]),ke(t,[[0,'sleepy'],[.38,'shock',{nb:1}]]),{fl:0})+mk(t,.5,860,420,'!?',180,'#FFD34E',12)})},
// real perspective dolly with a walk cycle
{d:1.8,cap:'แต่ก็ไปทำงานต่อ',f:(t,D)=>{CZ=-t*1.1;return scene({bg:STREET({g:1}),c:at('e3',-2.5,5.4-t*.6,.95,walk(G*8,.8),'sleepy',1.55)+CH('lead',540,1400,1.12,walk(t*10.5),'dead')})}}
];
