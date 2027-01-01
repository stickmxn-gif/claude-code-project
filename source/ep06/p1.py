from ed import ed
ed('site/kit.js',[
("export const toon=(c,o={})=>new THREE.MeshToonMaterial({color:c,gradientMap:ramp,...o});","// smooth CG surfaces instead of flat toon bands\nexport const toon=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.62,metalness:0,...o});"),
("if(line){const k","if(line&&INK){const k"),("export const toon","const INK=0;\nexport const toon"),
("const fm=new THREE.MeshBasicMaterial({","const fm=new THREE.MeshStandardMaterial({roughness:.5,"),
("fm.map=tex[n+v]||tex[n];","const was=fm.map;fm.map=tex[n+v]||tex[n];if(!was)"),
("LOOK={boss:","LOOK={a5:{like:'pal',top:'#8C7BC4',cuff:'#6B5CA0',leg:'#33406A',shoe:W,hair:'#1f2230',face:'nong',skin:'#E0A97E'},a6:{like:'mom',top:'#F0D9A8',cuff:'#CDB27B',leg:'#5E6B8C',shoe:N,hair:'#8A4B2C',face:'nong',plain:1},a7:{like:'groom2',top:'#DDE6F2',cuff:'#B9C7DB',leg:'#33406A',shoe:N,hair:'#3A2B26',face:'nong',skin:'#D99F74'},a8:{like:'pal',top:'#4F8F9E',cuff:'#39707D',leg:'#46557F',shoe:W,hair:'#B98A4E',face:'nong'},a9:{like:'mom',top:'#C9665A',cuff:'#A24C42',leg:'#33406A',shoe:N,hair:'#20242F',face:'nong',plain:1,skin:'#E8B48A'},boss:"),
(" // head\n"," // staff pass: blue for staff. ning wears a red one\n if(K!='ning')body.add(at(G(box(.15,.2,.025,W,.02),at(flat(.14,.07,toon('#2F6FD0')),0,.055,.014),at(ball(.028,N),0,-.02,.008)),-.19,.42,.285,-.1));\n // head\n"),
("at(box(.12,.02,.01,R,.005,{line:0}),0,-.06,.02)","at(flat(.18,.075,toon(R)),0,.085,.017),at(box(.12,.02,.01,R,.005,{line:0}),0,-.07,.02)"),
])
