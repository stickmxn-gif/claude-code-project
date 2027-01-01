const{chromium}=require('playwright'),fs=require('fs');const D=fs.readFileSync('data.json','utf8');
const m=process.argv[2];(async()=>{const b=await chromium.launch();
const mk=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+process.cwd()+'/scene.html');await p.evaluate(d=>{window.D=JSON.parse(d);render(0)},D);await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));return p};
let L=m=='t'?process.argv.slice(3).map(Number):[...Array(567).keys()].map(i=>i/30);
fs.mkdirSync('fr',{recursive:true});let i=0;
await Promise.all([0,1,2,3].map(async()=>{const p=await mk();while(i<L.length){const k=i++;await p.evaluate(t=>render(t),L[k]);await p.screenshot({path:m=='t'?`t${String(k).padStart(2,0)}.png`:`fr/${String(k).padStart(4,0)}.jpg`,...(m=='t'?{}:{type:'jpeg',quality:95})})}}));await b.close()})()
