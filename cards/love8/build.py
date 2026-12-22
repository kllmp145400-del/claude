F='<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@500;700;900&family=Noto+Sans+KR:wght@700;900&family=ZCOOL+KuaiLe&display=block" rel="stylesheet">'
rows=[('今天干嘛了？','오늘 뭐 했어?','哦呢 摸 嗨嗖',10,'可能只是无聊'),
('到了告诉我','도착하면 연락해','都茶卡秒恩 哟拉开',30,'开始担心你了'),
('想到你就买了','네 생각나서 샀어','你 森刚那搜 撒嗖',50,'钱包先动心了'),
('我送你回家','내가 데려다줄게','奈尬 德溜达 珠给',60,'其实他家在反方向'),
('想听你的声音','목소리 듣고 싶어','某嗖里 德够 西破',80,'基本没救了'),
('眼里只有你','너만 보여','诺满 波哟',95,'建议挂个眼科'),
('我喜欢你','나 너 좋아해','那 诺 邹啊嗨',100,'终于！急死我了'),
('睡了吗？','자니?','加你',-1,'快跑🏃')]
def mix(a,b,t): return '#'+''.join('%02x'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in (0,2,4))
def heart(v):
    t=v/100; w=round(80+t*52); fs=round(25+t*10)
    return f'<div class="h"><svg style="width:{w}px" viewBox="0 0 100 90"><path fill="{mix("ec7f9c","dc0f46",t)}" d="M50 88C14 62 1 46 1 27 1 11 13 1 27 1c10 0 18 5 23 13C55 6 63 1 73 1c14 0 26 10 26 26 0 19-13 35-49 61z"/></svg><b style="font-size:{fs}px">{v}%</b></div>'
r=''
for i,(z,k,p,v,c) in enumerate(rows):
    pc=heart(v) if v>=0 else '<div class="why">原因看<br>下一张👉</div>'
    bg=f'style="background:{mix("ffffff","ffd3de",max(v,0)/100)}"' if v>=0 else ''
    r+=f'<div class="r {"bad" if v<0 else ""}" {bg}><div class="n">{i+1}</div><div class="l"><div class="zh">{z}</div><div class="os">{c}</div></div><div class="kr"><div class="ko">{k}</div><div class="py">{p}</div></div>{pc}</div>'
base='*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:"Noto Sans SC","Noto Sans KR","Noto Color Emoji"}'
band='.band{position:absolute;left:0;top:1580px;width:1080px;height:340px;background:#1d2433;text-align:center;font-size:42px;font-weight:900;color:#ffe14d;padding-top:36px;white-space:nowrap}.band p{font-family:"Noto Sans KR";font-size:104px;line-height:1.12;color:#fff;opacity:.08;margin:16px -80px 0;letter-spacing:6px}'
G='<p>자니? 자니? 자니? 자니?<br>자니? 자니? 자니? 자니?</p></div>'
open('1.html','w').write(f'''<!doctype html><meta charset=utf-8>{F}<style>{base}
body{{background:linear-gradient(#ff4f7d,#ff7f9f 40%,#ffb3c4 82%)}}
.me{{position:absolute;right:70px;top:222px;width:266px;height:320px;border-radius:30px;border:9px solid #fff;background:#2a2320 url(me.jpg) 50% 0/cover no-repeat;transform:rotate(4deg);box-shadow:0 14px 34px #7a0f2e55}}
.tag{{position:absolute;left:70px;top:176px;background:#1d2433;color:#fff;font-size:34px;font-weight:900;padding:7px 24px 10px;border-radius:40px}}
h1{{position:absolute;left:68px;top:252px;font-size:88px;line-height:1.14;font-weight:900;color:#fff;text-shadow:0 5px 0 #a81743}}
.sub{{position:absolute;left:70px;top:462px;font-size:44px;font-weight:900;color:#1d2433;background:#ffe14d;padding:3px 22px 8px;border-radius:14px;transform:rotate(-2deg)}}
.lg{{position:absolute;left:516px;top:480px;font-size:33px;font-weight:900;color:#fff;white-space:nowrap}}.lg svg{{width:34px;margin-right:8px;vertical-align:-4px}}
.w{{position:absolute;left:70px;width:940px;top:556px}}
.r{{display:flex;align-items:center;height:117px;border-radius:26px;margin-bottom:9px;position:relative;padding:0 46px 0 24px}}
.n{{flex:none;width:52px;height:52px;border-radius:50%;background:#ff3b6b;color:#fff;font-size:31px;font-weight:900;text-align:center;line-height:50px;margin-right:18px}}
.l{{flex:0 0 322px}}.zh{{font-size:45px;font-weight:900;color:#1d2433;line-height:1.18;white-space:nowrap}}.os{{font-family:"ZCOOL KuaiLe","Noto Color Emoji";font-size:35px;color:#c4124a;line-height:1.2;white-space:nowrap}}
.kr{{flex:1;padding-left:10px}}.ko{{font-family:"Noto Sans KR";font-size:47px;font-weight:900;color:#1d2433;white-space:nowrap;line-height:1.2}}.py{{font-size:31px;font-weight:700;color:#5a4650;white-space:nowrap;line-height:1.35}}
.h{{flex:none;width:112px;position:relative;display:flex;justify-content:center;align-items:center}}.h svg{{display:block;flex:none}}.h b{{position:absolute;color:#fff;font-weight:900;top:46%;transform:translateY(-54%)}}
.r:nth-child(7) .h svg{{filter:drop-shadow(0 0 0 #fff) drop-shadow(0 6px 10px #a8174366);}}
.bad{{background:#1d2433;box-shadow:0 0 0 5px #ffe14d}}.bad .zh,.bad .ko{{color:#fff}}.bad .n{{background:#ffe14d;color:#1d2433}}.bad .py,.bad .os{{color:#ffe14d}}.why{{background:#ffe14d;color:#1d2433;border-radius:14px;padding:6px 14px 8px;font-size:28px;line-height:1.25;font-weight:900;text-align:center;margin-right:-8px}}
{band}</style><div class=me></div><div class=tag>首尔来的韩语老师</div><h1>韩国男生喜欢你<br>会说这几句💘</h1><div class=sub>听到第8句，快跑！</div><div class=lg><svg viewBox="0 0 100 90"><path fill="#fff" d="M50 88C14 62 1 46 1 27 1 11 13 1 27 1c10 0 18 5 23 13C55 6 63 1 73 1c14 0 26 10 26 26 0 19-13 35-49 61z"/></svg>＝心动值</div><div class=w>{r}</div><div class=band>先收藏⭐ 看看他说到第几句了{G}''')
def b(z,k,p,t,me=0):
    return f'<div class="c {"me" if me else ""}">{"" if me else "<div class=av>🤡</div>"}<div class="bb"><div class="k">{k}</div><div class="z">{z}</div><div class="p">{p}</div></div><div class="t">{t}</div></div>'
open('2.html','w').write(f'''<!doctype html><meta charset=utf-8>{F}<style>{base}
body{{background:linear-gradient(#0e1424,#1d2433 60%)}}h1{{position:absolute;left:0;width:1080px;text-align:center;top:116px;font-size:86px;font-weight:900;color:#fff;line-height:1.18}}h1 span{{color:#ff5c86}}
.hd{{position:absolute;left:70px;width:940px;top:338px;height:88px;background:#fff;border-radius:28px 28px 0 0;font-size:40px;font-weight:900;line-height:86px;padding-left:34px;color:#1d2433}}.hd small{{float:right;margin-right:34px;font-size:33px;color:#5b6675}}
.ch{{position:absolute;left:70px;width:940px;top:426px;height:968px;background:#b9cddd;border-radius:0 0 28px 28px;padding:22px 34px 0 26px}}
.c{{display:flex;align-items:flex-end;margin-bottom:16px}}.av{{align-self:flex-start;flex:none;width:76px;height:76px;border-radius:28px;background:#fff;font-size:50px;text-align:center;line-height:76px;margin-right:16px}}
.bb{{background:#fff;border-radius:8px 28px 28px 28px;padding:8px 28px 13px}}.k{{font-family:"Noto Sans KR";font-size:53px;font-weight:900;color:#1d2433;line-height:1.28}}.z{{font-size:38px;font-weight:900;color:#1d2433;line-height:1.35}}.p{{font-size:32px;font-weight:700;color:#c4124a;line-height:1.35}}.t{{font-size:27px;font-weight:700;color:#4a5866;margin:0 12px 6px}}
.me{{flex-direction:row-reverse;margin-top:0}}.me .bb{{background:#ffe14d;border-radius:28px 8px 28px 28px}}
.sy{{width:max-content;margin:0 auto 16px;background:#5f7588;color:#fff;font-size:30px;font-weight:700;border-radius:30px;padding:5px 26px 8px}}
.nt{{position:absolute;background:#e0114a;color:#fff;font-family:"ZCOOL KuaiLe","Noto Color Emoji";font-size:44px;border-radius:18px;padding:8px 24px 10px;transform:rotate(-4deg);white-space:nowrap;box-shadow:0 8px 18px #0003}}
.b{{position:absolute;left:70px;width:940px;top:1412px;display:flex;gap:18px}}.b div{{flex:1;background:#ffe14d;color:#1d2433;border-radius:26px;padding:12px 0 16px;text-align:center;font-size:34px;font-weight:900;line-height:1.25}}.b em{{display:block;font-style:normal;font-size:78px;line-height:1.12}}.b div+div{{background:#e0114a;color:#fff}}
{band}.band{{background:none}}</style><h1>第8句「자니?」<br><span>＝韩国前任专用😱</span></h1><div class=hd>前男友<small>🌙 凌晨2点</small></div>
<div class=ch>{b('睡了吗？','자니?','加你','2:13')}{b('过得好吗？','잘 지내?','加 机奈','2:14')}<div class=sy>对方正在输入…（持续了6分钟）</div>{b('就是…想到你了','그냥… 네 생각나서','格娘 你 森刚那搜','2:20')}{b('您哪位？','누구세요?','努古赛哟','2:21',1)}<div class=sy>对方想撤回，但已经超过2分钟了😂</div></div>
<div class=nt style="left:560px;top:478px">韩国版「在吗」</div><div class=nt style="left:744px;top:938px">就这？🙄</div><div class=nt style="left:206px;top:1180px;background:#1d2433">标准答案👉</div>
<div class=b><div>「자니?」的读音<em>加你</em></div><div>「자니?」的用法<em>删他🗑️</em></div></div><div class=band>中国前任半夜都发什么？评论区见👇{G}''')
