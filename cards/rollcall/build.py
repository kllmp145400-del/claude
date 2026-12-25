# 点名 카드(金叫焕): python3 build.py <출력폴더(face.png 있어야 함)>
import sys,os,subprocess
W=sys.argv[1]
P1=[("王","왕","汪","自带叫唤，跟我一伙🐶"),("李","이","姨","一点名，先涨辈分"),("张","장","酱","跟「酱」同音，蘸啥都香"),
("刘","유","U","跟「油」同音，家里有矿"),("陈","진","今","跟「真」同音，假不了"),("黄","황","晃","跟「皇」同音，陛下请坐"),("赵","조","邹","조＝一万亿，首富来了"),("罗","나","那","나＝我，全班都站起来了")]
P2=[("杨","양","羊","就是羊，一个字没差"),("周","주","朱","跟「酒」同音，千杯不醉"),
("吴","오","哦","一点名，全班「哦～」"),("何","하","哈","点你名，像在笑场"),("高","고","GO","点完名，直接出发"),
("徐","서","瑟","서！＝站住！别跑"),("孙","손","松","손＝手，手同学你好"),("胡","호","吼","跟「虎」同音，吼一个"),
("林","임","依姆","老韩语里是「心上人」"),("马","마","妈","谁点名，谁吃亏"),("宋","송","耸","Song，点名像点歌"),
("谢","사","撒","사！＝买！带头消费")]
css='''@import url("https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css");
@import url("https://cdn.jsdelivr.net/npm/@fontsource/nanum-pen-script/index.css");
@import url("https://cdn.jsdelivr.net/npm/@fontsource/nanum-pen-script/korean.css");
*{margin:0;box-sizing:border-box}body{width:1080px;height:1440px;overflow:hidden;position:relative;color:#f3f1e6;
font-family:"Nanum Pen K","LXGW WenKai Screen","Noto Color Emoji";
background:radial-gradient(900px 420px at 80% 75%,#3c5a4b55,transparent),radial-gradient(700px 300px at 15% 45%,#48665655,transparent),#27443a}
.zh{font-family:"LXGW WenKai Screen","Noto Color Emoji"}.ko{font-family:"Nanum Pen Script"}
.face{position:absolute;left:0;top:0;width:430px;height:440px;object-fit:cover;object-position:50% 0}
.top{position:absolute;left:468px;top:22px;right:40px}.top p{font-size:41px;line-height:1.32}.top b{display:block;font-size:78px;line-height:1.14;margin-bottom:8px;color:#ffe28a;font-weight:700}.top .nm{height:84px;line-height:84px;font-size:46px;white-space:nowrap}.nm span{font-size:104px;line-height:84px;color:#ffe28a;margin-left:12px;vertical-align:-8px}.h2{position:absolute;left:70px;top:32px;font-size:68px;font-weight:700;color:#ffe28a}.big{font-size:56px;line-height:1.5;color:#ffe28a;font-weight:700}
.list{position:absolute;left:70px;right:70px}.r{display:flex;align-items:center;border-bottom:2px dashed #ffffff2e}
.s{width:92px;font-size:62px;font-weight:700}.k{width:112px;font-size:84px;line-height:1;color:#ffe28a}.p{width:172px;font-size:42px;color:#cfe0d3}.j{font-size:46px;white-space:nowrap}
.foot{position:absolute;left:70px;right:70px;text-align:center;font-size:38px;color:#cfe0d3}'''
def rows(P,h): return "".join(f'<div class="r" style="height:{h}px"><span class="s">{a}</span><span class="k ko">{b}</span><span class="p">（{c}）</span><span class="j">{d}</span></div>' for a,b,c,d in P)
h1=f'''<img class="face" src="face.png"><div class="top zh"><b>笑我的名字？<br>轮到你们了</b>
<p>我：我叫金叫焕🙂</p><p>四川人：莫惊叫唤😂</p>
<p class="nm">在韩国念<span class="ko">김규환</span></p><p>（Kim Q 欢）超正经的😭</p></div>
<div class="list zh" style="top:458px">{rows(P1,90)}</div>
<div class="foot zh" style="top:1222px"><span class="big">你的姓，韩语老师这样点</span><br>后面还有12个姓｜先收藏⭐</div>'''
h2=f'''<div class="zh h2">还没点到的，别躲</div><div class="list zh" style="top:128px">{rows(P2,89)}</div>
<div class="foot zh" style="top:1240px"><span class="big">再笑金叫焕，下次点全名</span><br>没点到的，举手报姓🙋</div>'''
for i,h in enumerate((h1,h2),1): open(f"{W}/{i}.html","w").write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{h}')
open(f"{W}/shot.js","w").write('''const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const i of[1,2]){await p.goto('file://'+__dirname+'/'+i+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log(i,await p.evaluate(()=>[document.fonts.check('40px "Nanum Pen Script"','왕'),document.fonts.check('40px "LXGW WenKai Screen"','叫'),...[...document.querySelectorAll('.j')].map(e=>Math.round(e.getBoundingClientRect().right))].join(' ')));
await p.screenshot({path:__dirname+'/'+i+'.jpg',type:'jpeg',quality:95})}await b.close()})()''')
subprocess.run(["node",f"{W}/shot.js"],check=True)
