const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/cards.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const m={dy:'1_封面_抖音_9x16',xhs:'1_封面_小红书_3x4',c1:'2_是吧_3x4',c2:'3_哪里哪里_3x4',c3:'4_那个_3x4',c4:'5_一_3x4',c5:'6_你_3x4'};
for(const k in m)await p.locator('#'+k).screenshot({path:`final/${m[k]}.png`});await b.close()})()
