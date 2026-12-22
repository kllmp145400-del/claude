F='<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@500;700;900&family=Noto+Sans+KR:wght@700;900&display=block" rel="stylesheet">'
rows=[('今天干嘛了？','오늘 뭐 했어?','哦呢 摸 嗨嗖',10,'可能只是无聊'),
('到了告诉我','도착하면 연락해','都茶卡秒恩 哟拉开',30,'开始担心你了'),
('想到你就买了','네 생각나서 샀어','你 森刚那搜 撒嗖',50,'钱包先动心了'),
('我送你回家','내가 데려다줄게','奈尬 德溜达 珠给',60,'其实他家在反方向'),
('想听你的声音','목소리 듣고 싶어','某嗖里 德够 西破',80,'基本没救了'),
('眼里只有你','너만 보여','诺满 波哟',95,'建议挂个眼科'),
('我喜欢你','나 너 좋아해','那 诺 邹啊嗨',100,'终于！急死我了'),
('睡了吗？','자니?','加你',-1,'快跑🏃')]
r=''
for i,(z,k,p,v,c) in enumerate(rows):
    pc=f'<div class="pc">{v}%<small>心动值</small></div>' if v>=0 else '<div class="why">原因看<br>下一张👉</div>'
    fill=f'<div class="fill" style="width:{v}%"></div>' if v>=0 else ''
    r+=f'<div class="r {"bad" if v<0 else ""}">{fill}<div class="n">{i+1}</div><div class="l"><div class="zh">{z}</div><div class="os">{c}</div></div><div class="kr"><div class="ko">{k}</div><div class="py">{p}</div></div>{pc}</div>'
base='*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:"Noto Sans SC","Noto Sans KR","Noto Color Emoji"}'
open('1.html','w').write(f'''<!doctype html><meta charset=utf-8>{F}<style>{base}
body{{background:linear-gradient(#ff5c86,#ff8fa9 34%,#ffd3dc)}}
.me{{position:absolute;right:74px;top:196px;width:256px;height:300px;border-radius:34px;border:8px solid #fff;background-clip:padding-box;background:#2a2320 url(me.jpg) 50% 0/cover no-repeat;transform:rotate(4deg);box-shadow:0 12px 30px #0003}}
.tag{{position:absolute;left:70px;top:150px;background:#1d2433;color:#fff;font-size:36px;font-weight:900;padding:8px 26px 10px;border-radius:40px}}
h1{{position:absolute;left:70px;top:226px;font-size:90px;line-height:1.13;font-weight:900;color:#fff;text-shadow:0 5px 0 #b3204b}}
.sub{{position:absolute;left:70px;top:428px;font-size:42px;font-weight:900;color:#1d2433;background:#ffe14d;padding:4px 22px 8px;border-radius:14px;transform:rotate(-2deg)}}
.w{{position:absolute;left:70px;width:940px;top:512px}}
.r{{display:flex;align-items:center;height:122px;background:#fff;border-radius:26px;margin-bottom:8px;position:relative;overflow:hidden;padding:0 48px 0 26px}}
.n{{flex:none;width:54px;height:54px;border-radius:50%;background:#ff3b6b;color:#fff;font-size:32px;font-weight:900;text-align:center;line-height:52px;margin-right:18px}}
.r>*{{position:relative}}.r .fill{{position:absolute;left:0;top:0;height:100%;background:linear-gradient(90deg,#fff0f3,#ffc4d2 calc(100% - 70px),#ffc4d200)}}.r:nth-child(7) .fill{{background:linear-gradient(90deg,#fff0f3,#ffb9ca)}}.r:not(.bad){{box-shadow:0 0 0 3px #fff}}
.l{{flex:0 0 318px}}.zh{{font-size:45px;font-weight:900;color:#1d2433;line-height:1.2;white-space:nowrap}}.os{{font-size:31px;font-weight:900;color:#c01f49;line-height:1.3;white-space:nowrap}}.pc{{font-size:38px;font-weight:900;color:#e02a55;text-align:center;line-height:1.1}}.pc small{{display:block;font-size:25px;color:#c01f49;margin-top:3px}}
.kr{{flex:1;padding-left:14px}}.ko{{font-family:"Noto Sans KR";font-size:48px;font-weight:900;color:#1d2433;white-space:nowrap;line-height:1.2}}.py{{font-size:32px;font-weight:700;color:#5a4650;white-space:nowrap}}
.bad{{background:#1d2433}}.bad .zh,.bad .ko{{color:#fff}}.bad .n{{background:#ffe14d;color:#1d2433}}.bad .py{{color:#ffe14d}}.bad .os{{color:#ffe14d;font-size:34px}}.why{{background:#ffe14d;color:#1d2433;border-radius:14px;padding:6px 16px 8px;font-size:28px;line-height:1.25;font-weight:900;text-align:center}}
.band{{position:absolute;left:0;top:1572px;width:1080px;height:348px;background:#1d2433;clip-path:polygon(0 26px,5% 0,10% 26px,15% 0,20% 26px,25% 0,30% 26px,35% 0,40% 26px,45% 0,50% 26px,55% 0,60% 26px,65% 0,70% 26px,75% 0,80% 26px,85% 0,90% 26px,95% 0,100% 26px,100% 100%,0 100%);text-align:center;font-size:40px;font-weight:900;color:#ffe14d;padding-top:44px;white-space:nowrap}}.band p{{font-family:"Noto Sans KR";font-size:104px;line-height:1.12;color:#fff;opacity:.09;margin:14px -80px 0;letter-spacing:6px}}

</style><div class=me></div><div class=tag>首尔来的韩语老师</div><h1>韩国男生喜欢你<br>会说这几句💘</h1><div class=sub>听到第8句，快跑！</div><div class=w>{r}</div><div class=band>先收藏⭐ 左滑看第8句为什么要跑👉<p>자니? 자니? 자니? 자니?<br>자니? 자니? 자니? 자니?</p></div>''')
def b(z,k,p,t,me=0):
    return f'<div class="c {"me" if me else ""}"><div class="bb"><div class="k">{k}</div><div class="z">{z}</div><div class="p">{p}</div></div><div class="t">{t}</div></div>'
open('2.html','w').write(f'''<!doctype html><meta charset=utf-8>{F}<style>{base}
body{{background:#b5c9da}}h1{{position:absolute;left:0;width:1080px;text-align:center;top:112px;font-size:84px;font-weight:900;color:#1d2433;line-height:1.2}}h1 span{{color:#e02a55}}
.hd{{position:absolute;left:70px;width:940px;top:326px;height:94px;background:#fff;border-radius:26px 26px 0 0;font-size:40px;font-weight:900;line-height:92px;padding-left:34px;color:#1d2433}}.hd small{{float:right;margin-right:30px;font-size:32px;color:#8a93a0}}
.ch{{position:absolute;left:70px;width:940px;top:420px;height:946px;background:#dfe9f1;border-radius:0 0 26px 26px;padding:28px 62px 28px 34px}}
.c{{display:flex;align-items:flex-end;margin-bottom:22px}}.bb{{background:#fff;border-radius:8px 30px 30px 30px;padding:12px 30px 16px}}.k{{font-family:"Noto Sans KR";font-size:56px;font-weight:900;color:#1d2433;line-height:1.3}}.z{{font-size:39px;font-weight:900;color:#1d2433}}.p{{font-size:33px;font-weight:700;color:#d1284f}}.t{{font-size:28px;font-weight:700;color:#6c7a88;margin:0 14px 6px}}
.me{{flex-direction:row-reverse;margin-top:0}}.me .bb{{background:#ffe14d;border-radius:30px 8px 30px 30px}}
.nt{{position:absolute;background:#e02a55;color:#fff;font-size:32px;font-weight:900;border-radius:16px;padding:8px 20px 11px;transform:rotate(-4deg)}}
.b{{position:absolute;left:70px;width:940px;top:1384px;display:flex;gap:18px}}.b div{{flex:1;background:#1d2433;color:#fff;border-radius:26px;padding:16px 0 22px;text-align:center;font-size:36px;font-weight:900;line-height:1.3}}.b em{{display:block;font-style:normal;color:#ffe14d;font-size:74px;line-height:1.2}}.b div+div{{background:#e02a55}}
.band{{position:absolute;left:0;top:1572px;width:1080px;height:348px;background:#1d2433;clip-path:polygon(0 26px,5% 0,10% 26px,15% 0,20% 26px,25% 0,30% 26px,35% 0,40% 26px,45% 0,50% 26px,55% 0,60% 26px,65% 0,70% 26px,75% 0,80% 26px,85% 0,90% 26px,95% 0,100% 26px,100% 100%,0 100%);text-align:center;font-size:40px;font-weight:900;color:#ffe14d;padding-top:44px;white-space:nowrap}}.band p{{font-family:"Noto Sans KR";font-size:104px;line-height:1.12;color:#fff;opacity:.09;margin:14px -80px 0;letter-spacing:6px}}
</style><h1>第8句「자니?」<br><span>＝韩国前任专用😱</span></h1><div class=hd>前男友<small>凌晨 2:13</small></div>
<div class=ch>{b('睡了吗？','자니?','加你','2:13')}{b('过得好吗？','잘 지내?','加 机奈','2:14')}{b('就是…想到你了','그냥… 네 생각나서','格娘 你 森刚那搜','2:20')}{b('您哪位？','누구세요?','努古赛哟','2:21',1)}</div>
<div class=nt style="left:610px;top:492px">韩国版「在吗？」</div><div class=nt style="left:530px;top:822px">憋了6分钟，就憋出这句🙄</div><div class=nt style="left:226px;top:1176px;background:#1d2433">标准答案👉</div>
<div class=b><div>「자니?」的读音<em>加你</em></div><div>「자니?」的用法<em>删他🗑️</em></div></div><div class=band>中国前任半夜都发什么？评论区见👇<p>자니? 자니? 자니? 자니?<br>자니? 자니? 자니? 자니?</p></div>''')