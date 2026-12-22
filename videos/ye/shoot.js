const {chromium}=require('playwright'),fs=require('fs');const P=JSON.parse(fs.readFileSync('plan.json'));
const ts=process.argv[2]?process.argv[2].split(',').map(Number):null;const N=Math.round(P.T*30);
(async()=>{const b=await chromium.launch();const list=ts?ts.map((t,i)=>[t,`fr/s${i}.jpg`]):[...Array(N).keys()].map(i=>[i/30,`fr/f${String(i).padStart(4,'0')}.jpg`]);
await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/scene.html',{waitUntil:'networkidle'});await p.evaluate(P=>init(P),P);await p.waitForTimeout(300);
for(let i=w;i<list.length;i+=4){await p.evaluate(t=>render(t),list[i][0]);await p.screenshot({path:list[i][1],type:'jpeg',quality:ts?80:95})}}));await b.close()})()
