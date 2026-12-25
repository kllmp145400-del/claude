# 영화 대사 캡처 스타일 1장: python3 build.py <출력폴더(still.jpg 필요)>
import sys,subprocess
W=sys.argv[1]
L=[("她问我：你叫啥子？","이름이 뭐예요?"),("我说：金叫焕","김규환이요"),("她说：我晓得你在惊叫唤","소리 지르는 건 알겠고요"),
("我问你叫啥子","이름이 뭐냐고요"),("那晚，我们聊了两个小时","그날 밤, 우리는 두 시간을 이야기했다"),("她到现在，还不知道我的名字","그녀는 아직도 내 이름을 모른다")]
FH,SH=600,122
css=f'''@import url("https://cdn.jsdelivr.net/npm/@fontsource/noto-serif-sc/600.css");
@import url("https://cdn.jsdelivr.net/npm/@fontsource/noto-serif-kr/500.css");
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1440px;overflow:hidden;background:#0d0b0a}}
.f{{position:relative;height:{FH}px;background:url(still.jpg) 0 0/1080px {FH}px}}
.s{{position:relative;height:{SH}px;border-top:3px solid #0d0b0a;background:url(still.jpg) 0 -{FH-SH}px/1080px {FH}px}}
.t{{position:absolute;left:0;right:0;bottom:12px;text-align:center;color:#fff;font:600 53px/1.16 "Noto Serif SC";text-shadow:0 0 6px #000,0 2px 5px #000,0 0 14px #000c}}
.t small{{display:block;font:500 25px/1.35 "Noto Serif KR";color:#f3ead9}}
.e{{text-align:center;color:#cfc4b4;font:600 34px/1.6 "Noto Serif SC";padding-top:26px}}.e b{{display:block;color:#fff;font-size:50px;letter-spacing:4px}}'''
t=lambda a:f'<div class="t">{a[0]}<small>{a[1]}</small></div>'
h=f'<div class="f">{t(L[0])}</div>'+"".join(f'<div class="s">{t(a)}</div>' for a in L[1:])+'<div class="e"><b>《你叫啥子》</b>主演：金叫焕</div>'
open(f"{W}/1.html","w").write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{h}')
open(f"{W}/shot.js","w").write('''const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
await p.goto('file://'+__dirname+'/1.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:__dirname+'/1.jpg',type:'jpeg',quality:95});await b.close()})()''')
subprocess.run(["node",f"{W}/shot.js"],check=True)
