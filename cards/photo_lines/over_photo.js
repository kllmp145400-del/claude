// 사진을 꽉 채우고 그 위에 담백한 한두 줄(1080x1440, 흰 글씨 하나). 얼굴·손글씨·간판 위는 피하고, 더우인에서 가려지는 자리(오른쪽 930px 뒤·아래 1190px 밑)는 비우기
// node over_photo.js <목록.json> <출력폴더>
// 목록 = [{"out":"1_이름","photo":"경로.jpg","dark":"top"|"bottom"(브이로그 자막용)|"low"(샤오홍슈 전용, 자막이 맨 아래일 때)|"both"(위아래 둘 다)|"none","blocks":[{"css":"left:0;right:0;top:54px;text-align:center","lines":[["글",80],["작은 글",52]]}]}]
const {chromium}=require('playwright'),fs=require('fs');const jobs=JSON.parse(fs.readFileSync(process.argv[2])),OUT=process.argv[3];fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440},deviceScaleFactor:+(process.argv[4]||1)});
for(const j of jobs){const u='data:image/jpeg;base64,'+fs.readFileSync(j.photo).toString('base64');
 await p.setContent(`<style>@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');@import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&display=swap');
 *{margin:0;box-sizing:border-box}body{width:1080px;height:1440px;overflow:hidden;background:#000;position:relative}
 img{position:absolute;inset:0;width:1080px;height:1440px}.g{position:absolute;left:0;right:0;top:0;height:460px;background:linear-gradient(rgba(0,0,0,.62),rgba(0,0,0,.42) 55%,rgba(0,0,0,0))}
 .g.b{top:auto;bottom:0;height:720px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.30) 34%,rgba(0,0,0,.60) 62%,rgba(0,0,0,.66))}
 .g.b.low{height:430px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.46) 38%,rgba(0,0,0,.68))}
 .t{position:absolute;color:#fff;font:700 60px/1.28 'LXGW WenKai Screen';-webkit-text-stroke:1.2px #fff;text-shadow:0 2px 14px rgba(0,0,0,.75),0 0 3px rgba(0,0,0,.6);white-space:nowrap}</style>
 <img src="${u}">${j.dark==='top'||j.dark==='both'?`<div class=g style="opacity:${j.dark==='both'?.6:j.shade||1}"></div>`:''}${j.dark==='bottom'||j.dark==='low'||j.dark==='both'?`<div class="g b ${j.dark==='low'?'low':''}" style="opacity:${j.shade||1}"></div>`:''}${j.blocks.map(k=>`<div class=t style="${k.css}">${k.lines.map(l=>`<div style="font-size:${l[1]}px">${l[0]}</div>`).join('')}</div>`).join('')}`,{waitUntil:'networkidle'});
 await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
 if(!await p.evaluate(()=>document.fonts.check("50px 'LXGW WenKai Screen'",'中文')))throw 'font';
 const r=await p.evaluate(()=>[...document.querySelectorAll('.t div')].map(d=>{const g=document.createRange();g.selectNodeContents(d);const r=g.getBoundingClientRect();return [d.textContent,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]}));
 for(const q of r)console.log(j.out,q.join(' '),(q[4]>(j.app==='xhs'?1400:1190)||q[1]<40||q[3]>1040||(j.app!=='xhs'&&q[3]>930&&q[4]>620))?'← 가려질 수 있음':'괜찮음');
 await p.screenshot({path:`${OUT}/${j.out}.jpg`,type:'jpeg',quality:95});}await b.close()})()
