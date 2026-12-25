# 「叫金叫焕后不敢做的5件事」 1장: python3 build.py <출력폴더(face.png 필요)>
import sys,subprocess
W=sys.argv[1]
R=[("相亲","💘",["她：你叫啥子？　我：我叫金叫焕","她：我问你<i>叫啥子</i>！　我：金叫焕啊！"]),
("看病","💉",["护士：金叫焕！　我：到！","护士：叫啥子，<i>还没打针</i>"]),
("喝奶茶","🥤",["店员：金叫焕！金叫焕！","客人：<i>哪个把他惹到了？</i>"]),
("坐过山车","🎢",["工作人员：害怕就叫出来！","我：<i>我叫金叫焕！</i>"]),
("见邻居","🚪",["邻居：昨晚哪个在惊叫唤？","我：<i>……我</i>"])]
css='''@import url("https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css");
@import url("https://cdn.jsdelivr.net/npm/@fontsource/nanum-pen-script/korean.css");
*{margin:0;box-sizing:border-box}i{font-style:normal;color:#ffd978}
body{width:1080px;height:1440px;overflow:hidden;position:relative;color:#f4f1ea;font-family:"LXGW WenKai Screen","Noto Color Emoji";background:#3a2a2c}
.face{position:absolute;left:0;top:0;width:400px;height:350px;object-fit:cover}
.t{position:absolute;left:440px;top:40px;font-weight:700;line-height:1.22}.t b{display:block;font-size:66px}.t u{text-decoration:none;display:block;font-size:92px;color:#ffd978}
.l{position:absolute;left:70px;right:70px;top:366px}.r{height:166px;display:flex;align-items:center;border-bottom:2px dashed #ffffff2b}
.n{width:216px;font-size:44px;font-weight:700;line-height:1.3}.n span{font-size:46px}.d{font-size:43px;line-height:1.5;white-space:nowrap}
.f{position:absolute;left:0;right:0;top:1222px;text-align:center;font-size:40px;color:#e6d8cf}.f b{font-family:"Nanum Pen Script";font-weight:400;font-size:100px;line-height:.95;color:#ffd978}'''
rows="".join(f'<div class="r"><div class="n">{a}<br><span>{e}</span></div><div class="d">{"<br>".join(d)}</div></div>' for a,e,d in R)
h=f'''<img class="face" src="face.png"><div class="t"><b>叫金叫焕以后</b><u>不敢做的<br>5件事</u></div><div class="l">{rows}</div>
<div class="f">「莫惊叫唤」用韩语说<br><b>시끄러워!</b>（西哥罗我）</div>'''
open(f"{W}/1.html","w").write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{h}')
open(f"{W}/shot.js","w").write('''const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
await p.goto('file://'+__dirname+'/1.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.d')].map(e=>Math.round(e.getBoundingClientRect().right)).join(' ')));
await p.screenshot({path:__dirname+'/1.jpg',type:'jpeg',quality:95});await b.close()})()''')
subprocess.run(["node",f"{W}/shot.js"],check=True)
