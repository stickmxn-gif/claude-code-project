// transparent caption images + timing
const{chromium}=require('playwright'),fs=require('fs');const D=JSON.parse(fs.readFileSync('t6.json'));
const V=JSON.parse(fs.readFileSync('vcap.json'));
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:360}});fs.mkdirSync('cap',{recursive:true});
const f=n=>'data:font/woff2;base64,'+fs.readFileSync('node_modules/three/'+n).toString('base64');
await p.setContent(`<style>@font-face{font-family:M;font-weight:600;src:url(${f('mitr-thai-600-normal.woff2')});unicode-range:U+0E00-0E7F}@font-face{font-family:M;font-weight:600;src:url(${f('mitr-latin-600-normal.woff2')})}body{margin:0;background:transparent}</style><svg id=s width=1080 height=360 style="font-family:M;font-weight:600"></svg>`);
const dr=async(t,z,col,o,w)=>{await p.evaluate(([t,z,col,w])=>{s.innerHTML=`<text x="540" y="220" font-size="${z}" text-anchor="middle" fill="${col}" stroke="#25304A" stroke-width="${w}" stroke-linejoin="round" paint-order="stroke">${t}</text>`},[t,z,col,w]);await p.evaluate(()=>document.fonts.ready);const wd=await p.evaluate(()=>s.firstChild.getBBox().width);if(wd>980)console.log('WIDE',t,wd);await p.screenshot({path:o,omitBackground:true})};
await dr('ก A',90,'#fff','cap/x.png',26);const C=[];for(let k=0;k<V.length;k++){const[i,a,b,t,h]=V[k],n=`cap/v${k}.png`;await dr(t,t.length>20?80:t.length>15?98:114,h?'#F2B632':'#FFF6E3',n,28);C.push({f:n,a,b,y:1690})}
await dr('ลองนับคนในออฟฟิศมึงดู',80,'#FFF6E3','cap/e0.png',0);await dr('แล้วเช็กบัตรตัวเองด้วย',80,'#F2B632','cap/e1.png',0);fs.writeFileSync('caps.json',JSON.stringify(C));await b.close()})()
