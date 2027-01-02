// node build.cjs [out.mp4] [from] [to]   with from/to in seconds it makes only that part, to check a fix
//   sound + every frame + join. Uses plan.json, and voice.npy when voice.py has made it.
const{spawn,spawnSync}=require('child_process'),fs=require('fs'),os=require('os');process.chdir(__dirname);
const out=process.argv[2]||(fs.existsSync('voice.npy')?'ep08.mp4':'ep08-no-voice.mp4'),T=JSON.parse(fs.readFileSync('plan.json','utf8')).T,N=Math.round(T[T.length-1]*30)+72,W=Math.max(1,Math.min(6,os.cpus().length-1));
const A=process.argv[3]?Math.round(process.argv[3]*30):0,Z=process.argv[4]?Math.min(N,Math.round(process.argv[4]*30)):N;const env={...process.env,PYTHONUTF8:'1'},py=['python3','python','py'].find(c=>spawnSync(c,['-c','import numpy'],{env}).status===0);if(!py){console.error('Python with numpy not found');process.exit(1)}
const run=(c,a)=>new Promise((r,j)=>{const p=spawn(c,a,{stdio:'inherit',env});p.on('error',j);p.on('close',k=>k?j(Error(c+' failed')):r())});
(async()=>{await run(py,['mix.py']);console.log(Z-A,'frames,',W,'workers');const s=[...Array(W).keys()].map(i=>`part${i}.mp4`);
await Promise.all(s.map((f,i)=>run(process.execPath,['ren.cjs',String(A+Math.floor((Z-A)*i/W)),String(A+Math.floor((Z-A)*(i+1)/W)),f])));
fs.writeFileSync('parts.txt',s.map(f=>`file '${f}'`).join('\n'));await run('ffmpeg',['-nostdin','-v','error','-y','-f','concat','-safe','0','-i','parts.txt','-ss',String(A/30),'-t',String((Z-A)/30),'-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',out]);
s.concat('parts.txt').forEach(f=>fs.unlinkSync(f));console.log('done:',out)})().catch(e=>{console.error(e.message);process.exit(1)})
