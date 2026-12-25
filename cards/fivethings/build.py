# 「叫金叫焕后不敢做的5件事」 1장: python3 build.py <출력폴더(face.png 필요)>
import sys,subprocess
W=sys.argv[1]
R=[("相亲","💘",["我：你好，我叫金叫焕","她：我都没碰你，<i>你叫啥子？</i>"]),
("打针","💉",["护士：金叫焕！　我：到！","护士：叫啥子，<i>针都还没打</i>"]),
("喝奶茶","🥤",["店员：金叫焕！金叫焕！","客人：<i>哪个又惹到他了？</i>"]),
("半夜说话","🌙",["室友：你再叫一声试试！","我：<i>……金叫焕</i>"]),
("遇到保安","🔦",["保安：你叫啥子？　我：金叫焕","保安：<i>还敢叫？！</i>"])]
css='''@import url("https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css");
@import url("https://cdn.jsdelivr.net/npm/@fontsource/nanum-pen-script/korean.css");
*{margin:0;box-sizing:border-box}i{font-style:normal;color:#ffd978}
body{width:1080px;height:1440px;overflow:hidden;position:relative;color:#f4f1ea;font-family:"LXGW WenKai Screen","Noto Color Emoji";background:#3a2a2c}
.face{position:absolute;left:0;top:0;width:400px;height:350px;object-fit:cover}
.t{position:absolute;left:436px;top:34px;font-weight:700;line-height:1.22}.t b{display:block;white-space:nowrap;font-size:43px;margin-top:14px}.t u{text-decoration:none;display:block;font-size:104px;color:#ffd978}
.l{position:absolute;left:70px;right:70px;top:366px}.r{height:166px;display:flex;align-items:center;border-bottom:2px dashed #ffffff2b}
.n{width:206px;font-size:42px;font-weight:700;line-height:1.3}.n span{font-size:46px}.d{font-size:49px;line-height:1.5;white-space:nowrap}
.f{position:absolute;left:0;right:0;top:1222px;text-align:center;font-size:40px;color:#e6d8cf}.f b{font-family:"Nanum Pen Script";font-weight:400;font-size:100px;line-height:.95;color:#ffd978}'''
rows="".join(f'<div class="r"><div class="n">{a}<br><span>{e}</span></div><div class="d">{"<br>".join(d)}</div></div>' for a,e,d in R)
h=f'''<img class="face" src="face.png"><div class="t"><u>我都没碰你<br>你叫啥子？</u><b>在四川叫金叫焕，5件事不敢做</b></div><div class="l">{rows}</div>
<div class="f">「莫惊叫唤」用韩语说<br><b>시끄러워!</b>（西哥罗我）</div>'''
open(f"{W}/1.html","w").write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{h}')
open(f"{W}/shot.js","w").write('''const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
await p.goto('file://'+__dirname+'/1.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.d')].map(e=>Math.round(e.getBoundingClientRect().right)).join(' ')));
await p.screenshot({path:__dirname+'/1.jpg',type:'jpeg',quality:95});await b.close()})()''')
subprocess.run(["node",f"{W}/shot.js"],check=True)
