// node render.cjs scenes.js out.mp4 [audio.wav]     full render, 1080x1920, 30 fps
// node render.cjs scenes.js --sheet sheet.png [n]   n frames from each cut, to check poses first
// Optional beside the scenes file: amp.json = one 0..1 voice level per frame, drives mouths through AM.
const fs=require('fs'),path=require('path'),{spawn}=require('child_process'),{chromium}=require('playwright');
const [file,out,arg]=process.argv.slice(2);if(!file||!out){console.error('usage: render.cjs scenes.js out.mp4 [audio] | --sheet out.png [n]');process.exit(1)}
const A=path.join(__dirname,'../assets'),rd=f=>fs.readFileSync(f,'utf8'),fo=n=>'data:font/woff2;base64,'+fs.readFileSync(path.join(A,'fonts',n)).toString('base64');
const ampF=path.join(path.dirname(path.resolve(file)),'amp.json'),amp=fs.existsSync(ampF)?rd(ampF):'[]';
const main=`
const T=[0];CUTS.forEach(c=>T.push(T[T.length-1]+c.d));const AMP=${amp};window.T=T;
const capt=(c,t)=>{if(!c.cap)return'';const z=c.cap.length>24?66:c.cap.length>17?80:98;return g(540,1690,.7+.3*bk(t,0,.17,2.6),0,'<text font-size="'+z+'" text-anchor="middle" fill="'+(c.hi?'#FFC93C':'#FFF8E8')+'" stroke="#3A1A0C" stroke-width="26" stroke-linejoin="round" paint-order="stroke">'+c.cap+'</text>')};
window.go=fr=>{U=0;CZ=0;CX=0;TH=[190,190];G=fr/30;AM=AMP[fr]||0;let k=CUTS.length-1;while(k&&Math.round(T[k]*30)>fr)k--;const t=(fr-Math.round(T[k]*30))/30,s=CUTS[k].f(t,CUTS[k].d)+capt(CUTS[k],t);if(/NaN|undefined/.test(s))throw Error('bad value in cut '+k+' at '+t.toFixed(2)+'s');
document.getElementById('d').innerHTML='<svg width=1080 height=1920 viewBox="0 0 1080 1920">'+DEFS.replace('seed="8"','seed="'+(8+(fr>>1)%6)+'"').replace('<filter id="pt" x="0" y="0" width="1" height="1" filterUnits="objectBoundingBox">','<filter id="pt" x="-420" y="-200" width="1920" height="2320" filterUnits="userSpaceOnUse">')+s+'</svg>'};`;
const js=['rig','filters','sets','motion'].map(x=>rd(path.join(A,x+'.js'))).concat(rd(file),main).join('\n');
const html=`<meta charset=utf-8><style>@font-face{font-family:M;font-weight:600;src:url(${fo('mitr-thai-600-normal.woff2')});unicode-range:U+0E00-0E7F}@font-face{font-family:M;font-weight:600;src:url(${fo('mitr-latin-600-normal.woff2')})}body{margin:0}svg{display:block;font-family:M;font-weight:600}</style><div id=d>กA</div><script>${js}</script>`;
const ff=a=>{const p=spawn('ffmpeg',['-v','error','-y',...a],{stdio:['pipe','inherit','inherit']});p.done=new Promise((r,j)=>p.on('close',c=>c?j(Error('ffmpeg '+c)):r()));return p};
(async()=>{const b=await chromium.launch();const pg=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exit(1)});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);return p};
const shot=async(p,f)=>{await p.evaluate(f=>go(f),f);return p.screenshot({type:'jpeg',quality:95})};
const p0=await pg(),T=await p0.evaluate(()=>window.T),N=Math.round(T[T.length-1]*30);
if(out=='--sheet'){const n=+process.argv[5]||5,w=ff(['-f','image2pipe','-c:v','mjpeg','-i','-','-vf',`scale=216:-2,tile=${n}x${T.length-1}`,'-frames:v','1','-update','1',arg]);for(let k=0;k<T.length-1;k++)for(let j=0;j<n;j++)w.stdin.write(await shot(p0,Math.min(N-1,Math.round((T[k]+(T[k+1]-T[k])*(j+.35)/n)*30))));w.stdin.end();await w.done}
else{const W=Math.min(4,require('os').cpus().length),ps=[p0];while(ps.length<W)ps.push(await pg());const parts=ps.map((_,i)=>out+`.part${i}.mp4`);
await Promise.all(ps.map(async(p,i)=>{const a=Math.floor(N*i/W),z=Math.floor(N*(i+1)/W),w=ff(['-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-r','30',parts[i]]);for(let f=a;f<z;f++)if(!w.stdin.write(await shot(p,f)))await new Promise(r=>w.stdin.once('drain',r));w.stdin.end();await w.done}));
fs.writeFileSync(out+'.txt',parts.map(x=>`file '${path.resolve(x)}'`).join('\n'));await ff(['-f','concat','-safe','0','-i',out+'.txt',...(arg?['-i',arg,'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k']:[]),'-c:v','copy','-movflags','+faststart',out]).done;[...parts,out+'.txt'].forEach(x=>fs.unlinkSync(x))}
await b.close();console.log(out=='--sheet'?arg:out,N+' frames')})().catch(e=>{console.error(e.message);process.exit(1)});
