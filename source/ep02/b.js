const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();
await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+process.cwd()+'/board.html');
for(let i=w;i<10;i+=4){await p.evaluate(i=>panel(i),i);await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));await p.screenshot({path:`p${i}.png`})}}));await b.close()})()
