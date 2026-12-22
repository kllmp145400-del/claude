F='<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@500;700;900&family=Noto+Sans+KR:wght@700;900&display=block" rel="stylesheet">'
rows=[('今天干嘛了？','오늘 뭐 했어?','哦呢 摸 嗨嗖',10),
('到了告诉我','도착하면 연락해','都茶卡秒恩 哟拉开',30),
('想到你就买了','네 생각나서 샀어','你 森刚那搜 撒嗖',50),
('我送你回家','내가 데려다줄게','奈尬 德溜达 珠给',60),
('想听你的声音','목소리 듣고 싶어','某嗖里 德够 西破',80),
('眼里只有你','너만 보여','诺满 波哟',95),
('我喜欢你','나 너 좋아해','那 诺 邹啊嗨',100),
('睡了吗？','자니?','加你',-1)]
r=''
for i,(z,k,p,v) in enumerate(rows):
    if v>=0: g=f'<div class="g"><i style="width:{v}%"></i></div><b>{v}%</b>'
    else: g='<div class="g x"></div><b class="run">快跑🏃</b>'
    r+=f'<div class="r {"bad" if v<0 else ""}"><div class="n">{i+1}</div><div class="l"><div class="zh">{z}</div><div class="m">{g}</div></div><div class="kr"><div class="ko">{k}</div><div class="py">{p}</div></div></div>'
base='*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:"Noto Sans SC","Noto Sans KR","Noto Color Emoji"}'
open('1.html','w').write(f'''<!doctype html><meta charset=utf-8>{F}<style>{base}
body{{background:linear-gradient(#ff5c86,#ff8fa9 34%,#ffd3dc)}}
.me{{position:absolute;right:40px;top:120px;width:300px;height:372px;border-radius:34px;border:8px solid #fff;background-clip:padding-box;background:#2a2320 url(me.jpg) 50% 0/cover no-repeat;transform:rotate(4deg);box-shadow:0 12px 30px #0003}}
.tag{{position:absolute;left:44px;top:140px;background:#1d2433;color:#fff;font-size:36px;font-weight:900;padding:8px 26px 10px;border-radius:40px}}
h1{{position:absolute;left:44px;top:216px;font-size:84px;line-height:1.16;font-weight:900;color:#fff;text-shadow:0 5px 0 #b3204b}}
.sub{{position:absolute;left:44px;top:420px;font-size:42px;font-weight:900;color:#1d2433;background:#ffe14d;padding:4px 22px 8px;border-radius:14px;transform:rotate(-2deg)}}
.w{{position:absolute;left:36px;width:912px;top:520px}}
.r{{display:flex;align-items:center;height:126px;background:#fff;border-radius:24px;margin-bottom:9px;padding:0 18px}}
.n{{flex:none;width:54px;height:54px;border-radius:50%;background:#ff3b6b;color:#fff;font-size:32px;font-weight:900;text-align:center;line-height:52px;margin-right:18px}}
.l{{flex:0 0 330px}}.zh{{font-size:42px;font-weight:900;color:#1d2433;line-height:1.25;white-space:nowrap}}
.m{{display:flex;align-items:center;margin-top:4px}}.g{{width:170px;height:16px;border-radius:9px;background:#ffdce4;overflow:hidden;margin-right:12px}}.g i{{display:block;height:100%;background:#ff3b6b;border-radius:9px}}.m b{{font-size:28px;line-height:1.1;color:#ff3b6b;font-weight:900}}
.kr{{flex:1;padding-left:14px}}.ko{{font-family:"Noto Sans KR";font-size:47px;font-weight:900;color:#1d2433;white-space:nowrap;line-height:1.25}}.py{{font-size:30px;font-weight:700;color:#d1284f;white-space:nowrap}}
.bad{{background:#1d2433}}.bad .zh,.bad .ko{{color:#fff}}.bad .n{{background:#ffe14d;color:#1d2433}}.bad .py{{color:#ffe14d}}.bad .g{{display:none}}.bad .m b{{color:#ffe14d;font-size:32px}}
.why{{position:absolute;right:30px;top:36px;background:#ffe14d;color:#1d2433;border-radius:14px;padding:6px 18px 9px;font-size:30px;font-weight:900}}.bad{{position:relative}}
.foot{{position:absolute;left:36px;width:912px;top:1614px;text-align:center;font-size:32px;font-weight:900;color:#8c2442}}
</style><div class=me></div><div class=tag>首尔来的韩语老师</div><h1>韩国男生喜欢你<br>会说这几句💘</h1><div class=sub>听到第8句，快跑！</div><div class=w>{r}</div><div class=foot>粉色＝心动值 ｜ 先收藏⭐ 左滑看第8句👉</div>'''.replace('加你</div></div></div>','加你</div></div><div class=why>原因看下一张👉</div></div>'))
def b(z,k,p,t,me=0):
    return f'<div class="c {"me" if me else ""}"><div class="bb"><div class="k">{k}</div><div class="z">{z}</div><div class="p">{p}</div></div><div class="t">{t}</div></div>'
open('2.html','w').write(f'''<!doctype html><meta charset=utf-8>{F}<style>{base}
body{{background:#b5c9da}}h1{{position:absolute;left:0;width:1080px;text-align:center;top:130px;font-size:80px;font-weight:900;color:#1d2433;line-height:1.2}}h1 span{{color:#e02a55}}
.hd{{position:absolute;left:40px;width:900px;top:350px;height:96px;background:#fff;border-radius:26px 26px 0 0;font-size:40px;font-weight:900;line-height:92px;padding-left:34px;color:#1d2433}}.hd small{{float:right;margin-right:30px;font-size:32px;color:#8a93a0}}
.ch{{position:absolute;left:40px;width:900px;top:446px;height:880px;background:#dfe9f1;border-radius:0 0 26px 26px;padding:28px 30px}}
.c{{display:flex;align-items:flex-end;margin-bottom:22px}}.bb{{background:#fff;border-radius:8px 30px 30px 30px;padding:12px 30px 16px}}.k{{font-family:"Noto Sans KR";font-size:52px;font-weight:900;color:#1d2433;line-height:1.3}}.z{{font-size:36px;font-weight:900;color:#1d2433}}.p{{font-size:30px;font-weight:700;color:#d1284f}}.t{{font-size:28px;font-weight:700;color:#6c7a88;margin:0 14px 6px}}
.me{{flex-direction:row-reverse;margin-top:0}}.me .bb{{background:#ffe14d;border-radius:30px 8px 30px 30px}}
.nt{{position:absolute;background:#e02a55;color:#fff;font-size:32px;font-weight:900;border-radius:16px;padding:8px 20px 11px;transform:rotate(-4deg)}}
.b{{position:absolute;left:40px;width:900px;top:1356px;background:#1d2433;color:#fff;border-radius:26px;padding:22px 34px 28px;font-size:42px;font-weight:900;line-height:1.45}}.b em{{font-style:normal;color:#ffe14d}}
</style><h1>第8句「자니?」<br><span>＝韩国前任专用😱</span></h1><div class=hd>前男友<small>凌晨 2:13</small></div>
<div class=ch>{b('睡了吗？','자니?','加你','2:13')}{b('过得好吗？','잘 지내?','加 机奈','2:14')}{b('就是…想到你了','그냥… 네 생각나서','格娘 你 森刚那搜','2:20')}{b('您哪位？','누구세요?','努古赛哟','2:21',1)}</div>
<div class=nt style="left:600px;top:512px">韩国版「在吗？」</div><div class=nt style="left:622px;top:830px">第3句的老套路🙄</div><div class=nt style="left:196px;top:1140px;background:#1d2433">标准答案👉</div>
<div class=b>白天说想你 ＝ <em>可能是喜欢你💘</em><br>凌晨2点问睡没 ＝ <em>他喝多了🍺</em></div>''')