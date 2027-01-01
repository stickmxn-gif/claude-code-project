const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+process.cwd()+'/anim.html');await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));
await p.evaluate(()=>{TT=1.1;RS=7;
let o=B(2,deep())+R2(0,0,1080,1920,'#EF5B3F','opacity=".38"')+B(3,fl(90,1330,2.3,1)+fl(980,1300,2.4,2)+fl(540,1050,1.5,3))+`<circle cx=540 cy=1000 r=900 fill="url(#fire)" opacity=".5"/>`+B(4,`<ellipse cx=540 cy=60 rx=900 ry=330 fill="#2A2233"/>`,'opacity=".9"');
o+=fl(110,1620,1.5,4)+fl(980,1620,1.6,5)+[...Array(34)].map(()=>`<circle cx="${rnd()*1080}" cy="${rnd()*1700}" r="${4+rnd()*8}" fill="${rnd()>.5?Y:'#FFB27A'}"/>`).join('');
o+=g(-27,85,1.05,0,chair+bust({o:0,w:.85,lid:.45},540,800,-3)+limb('M230 1360 Q80 1420 200 1480 L372 1450',104,Y)+limb('M850 1360 Q1000 1420 880 1480 L710 1450',104,Y)+`<circle cx=232 cy=1365 r=55 fill="${Y}"/><circle cx=848 cy=1365 r=55 fill="${Y}"/>`+envl(540,1370,1.45,-4)+hand(312,1400,.95,70)+hand(772,1375,.95,-70))+desk(1690);
o+=B(3,fl(-30,2080,1.9,7)+fl(1110,2090,2,8))+VG;
o+=T(540,365,120,'ทำไมคุณ',C,N,34)+g(540,555,1,-3,T(0,0,206,'ควรลาออก',Y,N,46));
document.getElementById('s').innerHTML=DEF+o});
await p.screenshot({path:'/home/user/ep02-cover.png'});await b.close()})()
