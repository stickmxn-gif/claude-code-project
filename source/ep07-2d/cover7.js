window.cover=()=>{U=0;CZ=0;CX=0;G=1.02;AM=0;
const T=(y,z,t,c,w=40,rr=-3)=>g(540,y,1,rr,`<text font-size="${z}" text-anchor="middle" fill="#1A0A06" stroke="#1A0A06" stroke-width="${w+14}" stroke-linejoin="round" x="8" y="14">${t}</text><text font-size="${z}" text-anchor="middle" fill="${c}" stroke="#2A1208" stroke-width="${w}" stroke-linejoin="round" paint-order="stroke">${t}</text>`);
const card=(x,y,rr,c,a,n)=>live(x,y,1,sp('M-165 -190H165V190H-165Z',W,'#E0D0B0',-14,-12,13)+p('M-165 -190H165V-70H-165Z',c,13)+tx(0,-100,82,a,W)+tx(0,120,190,n,'#4A2A1C')+[-90,90].map(u=>p(`M${u-11} -222h22v62h-22z`,'#C9B99A',8)).join(''),rr);
const hole='M-150 -176L-96 -196L-40 -170L24 -200L86 -172L150 -190L138 -100L160 -20L136 70L158 168L84 186L20 164L-50 194L-110 168L-158 180L-138 80L-160 0L-136 -96Z';
const shadow=`<g opacity=".62" style="filter:blur(9px)">${g(760,800,2.15,4,el(0,0,165,178,'#04120A')+g(-88,-140,1,-20,el(0,-52,46,100,'#04120A'))+g(88,-140,1,20,el(0,-52,46,100,'#04120A')))}</g>`;
const who=CH('ning',540,1610,1.86,{still:1,noleg:1,tilt:-4,hL:[-196,-40],hR:[196,-40],HL:'',HR:'',eL:1,eR:-1,sway:10},{...EX.shock,ps:.5,ln:0,sw:0,py:12,nb:1,m:'O'},{fl:0});
const hn=(x,y,s)=>live(x,y,1,[-58,0,58].map(v=>lb(`M${s*60} ${v}L${-s*26} ${v+6}`,46,SK)).join(''));
d.innerHTML='<svg width=1080 height=1920 viewBox="0 0 1080 1920">'+DEFS+`<g style="filter:blur(7px)">${cam(540,900,1.25,DEPOT({sign:0}))}</g>`+r(0,0,1080,1920,'#062012',0,'opacity=".45"')+glow(540,1050,560,'#4FE06A',.5,90)+who
+`<circle cx="540" cy="1400" r="430" fill="#6CFF7E" opacity=".55" style="filter:blur(80px);mix-blend-mode:soft-light"/>`+glow(540,1420,230,'#5CFF7A',.35,60)
+card(205,1480,-6,'#E48AA0','อังคาร','3')+card(875,1480,6,'#E08A35','พฤหัส','5')
+g(540,1480,1.04,0,`<path d="${hole}" fill="#5CFF7A" opacity=".8" style="filter:blur(30px)"/>`+p(hole,'#0A2A14',12)+`<path d="${hole}" fill="none" stroke="#B8FFB0" stroke-width="6"/>`+`<text font-size="270" y="96" text-anchor="middle" fill="#7CFF8A" style="filter:drop-shadow(0 0 22px #5CFF7A)">?</text>`)
+hn(52,1490,-1)+hn(1028,1490,1)+grade({vc:'#020A06',v:.8})+T(430,178,'วันพุธหายไป','#FFD33C',44)+T(590,92,'ใครมันเอาไป!?','#FFF8E8',30)+'</svg>'};
