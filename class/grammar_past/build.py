import sys, os, re
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'korean_yearend'))
from base import *
OUT=sys.argv[1]
A1,A2,A3='#c25a0c','#7a4a9c','#1d7a55'
L={A1:'#ffb36b',A2:'#d3b0f2',A3:'#86e3b4'}
AH=set('갔샀잤났왔봤았빴')
def mk(s,dark=False):
    def f(m):
        x=m[1]; col=A3 if x=='했' else A1 if x in AH else A2
        return f'<b style="color:{L[col] if dark else col}">{x}</b>'
    return re.sub(r'\{(.)\}',f,s)
pl=lambda s:re.sub(r'[{}]','',s)
sm=lambda s,k=26:f'<div class="sm" style="font-size:{k}px">{z(s)}</div>'
g=lambda s,k=24:f'<span class="sm" style="font-size:{k}px">{z(s)}</span>'
LONG=lambda w:f'<span class="bl" style="min-width:{w}px;border-color:#8b8a84"></span>'
def ex(a,b): return f'<div class="card" style="padding:12px 26px 15px"><p style="font-size:32px;font-weight:700;line-height:1.4;margin:0">{mk(a)}</p>{sm(b)}</div>'
def two(*x): return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">{"".join(x)}</div>'
def box(col,a,b,e,w): return f'<div style="background:{col};color:#fff;border-radius:24px;padding:14px 24px 20px"><div style="font-size:39px;font-weight:900;line-height:1.5;white-space:nowrap">{a}</div><div style="font-size:29px;font-weight:700">{b}</div><div style="font-size:25px">{z(e)}</div><div style="font-size:26px;white-space:nowrap;font-weight:700;margin-top:10px;border-top:2px solid rgba(255,255,255,.4);padding-top:8px">{w}</div></div>'
T='과거형 았/었어요 쉬운 문법'
d=Doc(T,7);P=d.P

P(f'''<h2>어제 <em>뭐 했어요?</em></h2><div class="sub">{z("过去式：说「已经发生的事」")}</div><div class="g">
<div class="card ink" style="padding:22px 34px 26px"><p style="font-size:41px;font-weight:900;margin:0;line-height:1.5">지금 밥을 먹어요. <span style="font-size:28px;color:#c9d3e6;font-weight:400">{z("现在吃饭。")}</span><br>어제 밥을 {mk("먹{었}어요",True)}. <span style="font-size:28px;color:#c9d3e6;font-weight:400">{z("昨天吃饭<b>了</b>。")}</span></p></div>
<div class="card"><h3>「다」 앞의 모음을 보세요 {z("看「다」前面的元音，分3种")}</h3></div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px">
{box(A1,"았어요 ☀️","ㅏ, ㅗ","元音是 ㅏ 或 ㅗ","가다 → 갔어요<br>오다 → 왔어요")}
{box(A2,"었어요 🌙","ㅓ, ㅜ, ㅣ …","其他元音","먹다 → 먹었어요<br>읽다 → 읽었어요")}
{box(A3,"했어요 ⭐","하다","只要是 하다","공부하다<br>→ 공부했어요")}</div>
<div class="card tint"><h3>더 쉬운 방법 🎉 {z("更简单的办法")}</h3><p style="font-size:33px;font-weight:700">현재형에서 「요」를 빼고 + <b class="hl">ㅆ어요</b></p>{sm("现在式去掉「요」，加上「ㅆ어요」就行！",27)}
<p style="font-size:33px;font-weight:700;line-height:1.7">가요 → {mk("{갔}어요")}　먹어요 → {mk("먹{었}어요")}　해요 → {mk("{했}어요")}</p></div></div>''',1,'① 뜻',z('意思'),3)

V1=[("가다","가요","{갔}어요","去"),("사다","사요","{샀}어요","买"),("자다","자요","{잤}어요","睡觉"),("만나다","만나요","만{났}어요","见面"),("오다","와요","{왔}어요","来"),("보다","봐요","{봤}어요","看"),("좋다","좋아요","좋{았}어요","好")]
V2=[("먹다","먹어요","먹{었}어요","吃"),("읽다","읽어요","읽{었}어요","读"),("마시다","마셔요","마{셨}어요","喝"),("배우다","배워요","배{웠}어요","学"),("있다","있어요","있{었}어요","有、在"),("없다","없어요","없{었}어요","没有、不在"),("맛있다","맛있어요","맛있{었}어요","好吃")]
V3=[("하다","해요","{했}어요","做"),("공부하다","공부해요","공부{했}어요","学习"),("일하다","일해요","일{했}어요","工作"),("운동하다","운동해요","운동{했}어요","运动")]
def tb(col,t,V,s=''): return f'<table class="v"><tr><th style="background:{col}">{t}</th><th style="background:{col}">어제 {z("过去")}</th></tr>'+''.join(f'<tr><td class="nw" style="padding:9px 16px;font-size:28px">{b}<br>{g(c,22)}</td><td class="nw" style="padding:9px 16px;font-size:33px;font-weight:700">{mk(p)}</td></tr>' for a,b,p,c in V)+'</table>'
P(f'''<h2>같이 <em>만들어요</em></h2><div class="sub">{z("一起变：先读左边，再读右边。")}</div><div class="g">
{two(tb(A1,"지금 ☀️ 았",V1),tb(A2,"지금 🌙 었",V2))}
<div class="card" style="padding:14px 28px 18px"><h3 style="color:{A3}">⭐ 하다 → 했어요</h3><div style="display:grid;grid-template-columns:1fr 1fr;font-size:30px;line-height:1.65">'''+''.join(f'<span>{b} → <b>{mk(p)}</b> {g(c,23)}</span>' for a,b,p,c in V3)+f'''</div></div>
<div class="card tint" style="padding:14px 28px 18px"><h3>👂 발음 {z("发音")}</h3><p style="font-size:31px;margin:0">갔어요 <b>[가써요]</b>　먹었어요 <b>[머거써요]</b></p>{sm("「ㅆ」要连到后面的「어」一起读。",25)}</div></div>''',2,'② 만들기',z('变化'),4)

P(f'''<h2><em>언제</em> 했어요?</h2><div class="sub">{z("和过去式一起用的时间词")}</div><div class="g">
<table><tr><th>「에」 없어요 {z("不加 에")}</th><th>「에」 있어요 {z("要加 에")}</th></tr>
<tr><td><b>어제</b> {g("昨天")}</td><td><b>지난주에</b> {g("上周")}</td></tr>
<tr><td><b>그저께</b> {g("前天")}</td><td><b>지난달에</b> {g("上个月")}</td></tr>
<tr><td><b>아까</b> {g("刚才")}</td><td><b>작년에</b> {g("去年")}</td></tr></table>
{two(ex("어제 영화를 {봤}어요.","昨天看电影了。"),ex("아까 커피를 마{셨}어요.","刚才喝咖啡了。"))}
{two(ex("지난주에 옷을 {샀}어요.","上周买衣服了。"),ex("작년에 한국에 {갔}어요.","去年去韩国了。"))}
<div class="card ink"><h3 style="color:#fff">같이 말해요 🗣️ {z("两个人练习")}</h3><p style="font-size:31px;line-height:1.75;margin:0">'''+'<br>'.join(f'{a} <span style="font-size:24px;color:#c9d3e6">{z(b)}</span>' for a,b in [(mk("가: 어제 뭐 {했}어요?",True),"昨天做什么了？"),(mk("나: 집에서 쉬{었}어요.",True),"在家休息了。"),(mk("가: 저녁에 뭐 먹{었}어요?",True),"晚上吃什么了？"),(mk("나: 훠궈를 먹{었}어요. 🍲",True),"吃火锅了。"),(mk("가: 맛있{었}어요?",True),"好吃吗？"),(mk("나: 네! 그런데 매{웠}어요. 😭",True),"好吃！但是很辣。")])+'''</p></div></div>''',3,'③ 언제',z('时间'),5)

P(f'''<h2><em>「了」와 달라요!</em> ⚠️</h2><div class="sub">{z("中国学生最容易错的地方")}</div><div class="g">
<div class="card"><h3>1. {z("中文没有「了」，韩语也要用过去式")}</h3><p style="font-size:33px;font-weight:700;line-height:1.7;margin:0">{mk("어제 날씨가 좋{았}어요.")} {g("昨天天气很好。",26)}<br>{mk("작년에 많이 바{빴}어요.")} {g("去年很忙。",26)}</p>{sm("只要是「以前的事」，就用 았/었어요。",26)}</div>
<div class="card"><h3>2. {z("中文有「了」，但说的是现在 → 不用过去式")}</h3><p style="font-size:33px;font-weight:700;line-height:1.7;margin:0">너무 비싸요! {g("太贵了！",26)}<br>너무 좋아요! {g("太好了！",26)}</p></div>
<div class="card tint"><h3>모양이 특별해요 {z("有点特别的词")}</h3><div style="display:grid;grid-template-columns:1fr 1fr;font-size:30px;line-height:1.7">
<span>추워요 → {mk("추{웠}어요")} {g("춥다 冷",23)}</span><span>더워요 → {mk("더{웠}어요")} {g("덥다 热",23)}</span><span>매워요 → {mk("매{웠}어요")} {g("맵다 辣",23)}</span><span>예뻐요 → {mk("예{뻤}어요")} {g("예쁘다 漂亮",23)}</span><span>바빠요 → {mk("바{빴}어요")} {g("바쁘다 忙",23)}</span><span>들어요 → {mk("들{었}어요")} {g("듣다 听",23)}</span></div>{sm("先记住现在式，再用「요 → ㅆ어요」就不会错。",25)}</div>
<div class="go"><b class="hl">이에요 / 예요</b> {z("（是）→ 单独记：有收音 이었어요，没有 였어요")}<br>학생<b>이에요</b> → {mk("학생이{었}어요")} {g("以前是学生",25)}<br>친구<b>예요</b> → {mk("친구{였}어요")} {g("以前是朋友",25)}</div></div>''',4,'④ 조심',z('注意'),0)

ST=[("⏰","어제 늦게 일어{났}어요.","昨天起得很晚。"),("🛍️","백화점에 {갔}어요.","去商场了。"),("👗","옷을 {봤}어요. 옷이 예{뻤}어요!","看了衣服。衣服很漂亮！"),("💸","옷을 {샀}어요. 신발도 {샀}어요.","买了衣服，也买了鞋。"),("🍜","집에서 라면을 먹{었}어요.","在家吃了泡面。"),("😭","지금은 돈이 없어요…","现在没有钱了……")]
P(f'''<h2>어제 <em>이야기</em> 📖</h2><div class="sub">{z("先听老师读，再自己读一遍。")}</div><div class="g">
<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">'''+''.join(f'<div class="card" style="padding:12px 24px 16px"><div style="font-size:60px;line-height:1.25">{e}</div><div style="font-size:29px;font-weight:700;line-height:1.4">{i}. {mk(a)}</div>{sm(b,24)}</div>' for i,(e,a,b) in enumerate(ST,1))+f'''</div>
<div class="card ink" style="padding:16px 30px 20px"><p style="font-size:29px;margin:0;line-height:1.55;color:#fff">{z("第6句为什么不是")} 없었어요？<br><span style="color:#c9d3e6">{z("因为说的是「现在」。지금 ＋ 现在式！")}</span></p></div>
<div class="card tint"><h3>대답해요 🙋 {z("看故事回答")}</h3><p style="font-size:30px;line-height:1.7;margin:0">1) 어제 어디에 갔어요? {g("昨天去哪里了？")}<br>2) 뭐를 샀어요? {g("买什么了？")}<br>3) 어디에서 라면을 먹었어요? {g("在哪里吃泡面了？")}</p></div></div>''',5,'⑤ 읽기',z('阅读'),2)

Q1=[("가다","갔어요 / 겄어요","去","{갔}어요"),("먹다","먹았어요 / 먹었어요","吃","먹{었}어요"),("좋다","좋았어요 / 좋었어요","好","좋{았}어요"),("읽다","읽았어요 / 읽었어요","读","읽{었}어요"),("일하다","일하었어요 / 일했어요","工作","일{했}어요"),("없다","없었어요 / 없았어요","没有","없{었}어요")]
Q2=[("와요","来","{왔}어요"),("자요","睡觉","{잤}어요"),("마셔요","喝","마{셨}어요"),("봐요","看","{봤}어요"),("배워요","学","배{웠}어요"),("만나요","见面","만{났}어요"),("운동해요","运动","운동{했}어요"),("맛있어요","好吃","맛있{었}어요")]
Q3=[("어제 책을 ( 읽어요 / 읽었어요 ).","昨天看书了","읽{었}어요"),("지금 커피를 ( 마셔요 / 마셨어요 ).","现在喝咖啡","마셔요"),("작년에 많이 ( 바빠요 / 바빴어요 ).","去年很忙","바{빴}어요"),("와, 너무 ( 예뻐요 / 예뻤어요 )!","哇，太漂亮了！（现在看到）","예뻐요"),("지난주에 ( 추워요 / 추웠어요 ).","上周很冷","추{웠}어요")]
P(f'''<h2>연습해요 ① <em>만들기</em></h2><div class="sub">{z("忘了的话，翻回第1、2页看看。")}</div><div class="g">
<div class="card"><h3>1단계. 맞는 것에 ○ 하세요. {g("圈出对的")}</h3><div style="display:grid;grid-template-columns:1fr 1fr">'''+''.join(f'<p style="font-size:29px;line-height:1.5;margin:4px 0">{i}. <b>{a}</b> {g(c)}<br>　( {b} )</p>' for i,(a,b,c,_) in enumerate(Q1,1))+f'''</div></div>
<div class="card"><h3>2단계. 과거형을 쓰세요. {g("写过去式：去掉「요」，加「ㅆ어요」")}</h3><div style="display:grid;grid-template-columns:1fr 1fr">'''+''.join(f'<p style="font-size:29px;line-height:1.9;margin:0">{i}. {a} {g(b,23)} → {LONG(135)}</p>' for i,(a,b,_) in enumerate(Q2,1))+f'''</div></div>
<div class="card tint"><h3>3단계. 지금? 옛날? {g("现在还是以前？选对的")}</h3>'''+''.join(f'<p style="font-size:29px;line-height:1.75;margin:0">{i}. {a} {g(b)}</p>' for i,(a,b,_) in enumerate(Q3,1))+'''</div></div>''',6,'⑥ 연습',z('练习'),1)

Q4=[("어제 친구를 만나요.","昨天见朋友了","어제 친구를 만{났}어요."),("어제 날씨가 좋아요.","昨天天气很好","어제 날씨가 좋{았}어요."),("어제 한국어를 공부하었어요.","昨天学韩语了","어제 한국어를 공부{했}어요."),("지금 집에 있었어요.","现在在家","지금 집에 있어요.")]
Q5=[("토요일에 친구를 [만나다|만{났}어요]","星期六见朋友了。"),("영화를 [보다|{봤}어요]🎬","看电影了。"),("영화가 [재미있다|재미있{었}어요]","电影很有意思。"),("식당에서 고기를 [먹다|먹{었}어요]🥩","在餐厅吃肉了。"),("일요일에 집에 [있다|있{었}어요]","星期天在家。"),("한국어를 5분 [공부하다|공부{했}어요]📚","学了5分钟韩语。"),("그리고 [자다|{잤}어요]😴","然后就睡了。")]
def f5(s): return re.sub(r'\[(.+?)\|.+?\]',lambda m:f'{LONG(190)}. {g("（"+m[1]+"）",25)}',s)
P(f'''<h2>연습해요 ② <em>내 주말</em></h2><div class="sub">{z("填完以后大声读一遍，再说说你的周末。")}</div><div class="g">
<div class="card"><h3>4단계. 틀린 곳을 고치세요. {g("每句有一个错")}</h3>'''+''.join(f'<p style="font-size:28px;line-height:1.75;margin:0">{i}. {a} {g(b,23)} → {LONG(270)}</p>' for i,(a,b,_) in enumerate(Q4,1))+f'''</div>
<div class="card"><h3>5단계. 과거형으로 쓰세요. {g("把（ ）里的词变成过去式")}</h3>'''+''.join(f'<p style="font-size:29px;line-height:1.8;margin:0">{i}. {f5(a)} {g(b,23)}</p>' for i,(a,b) in enumerate(Q5,1))+f'''</div>
<div class="card tint"><h3>6단계. 거짓말 찾기 🤥 {g("两真一假：说3句，让对方猜哪句是假的")}</h3><p style="font-size:29px;line-height:1.8;margin:0">1) 저는 어제 {LONG(420)}.<br>2) 저는 지난주에 {LONG(370)}.<br>3) 저는 작년에 {LONG(390)}.</p>{sm("猜的人说：1번! 거짓말! （1号！骗人！）",25)}</div></div>''',7,'⑦ 연습',z('练习'),2)
d.save(OUT+'/s.html')

t=Doc(T+' · 정답',0)
def A(h,L,cols=1): return f'<div class="card" style="padding:12px 28px 16px"><h3>{h}</h3><div style="display:grid;grid-template-columns:repeat({cols},auto);gap:0 18px;font-size:28px;line-height:1.6">'+''.join(f'<span>{i}. {mk(x)}</span>' for i,x in enumerate(L,1))+'</div></div>'
t.P(f'''<h2>정답 <em>{z("答案")}</em></h2><div class="g">
{A("5쪽 대답해요",["백화점에 {갔}어요.","옷을 {샀}어요. 신발도 {샀}어요.","집에서 먹{었}어요."])}
{A("1단계",[x for *_,x in Q1],3)}
{A("2단계",[x for *_,x in Q2],4)}
{A("3단계",[x for *_,x in Q3],5)}
{A("4단계",[x for *_,x in Q4],2)}
{A("5단계",[re.search(r'\|(.+?)\]',a)[1] for a,_ in Q5],4)}
<div class="card" style="padding:12px 28px 16px"><h3>6단계 (예시) {z("参考")}</h3><p style="font-size:28px;line-height:1.6;margin:0">{mk("1) 저는 어제 라면을 먹{었}어요.")} {g("我昨天吃泡面了。")}<br>{mk("2) 저는 지난주에 옷을 {샀}어요.")} {g("我上周买衣服了。")}<br>{mk("3) 저는 작년에 한국에 {갔}어요.")} {g("我去年去韩国了。")}</p></div></div>''',0,'정답','먼저 풀고 보세요',5)
t.save(OUT+'/t.html')

# 활용 검사: 현재형 -요 + ㅆ어요 = 과거형
def past(p):
    s=p[:-1]; return s[:-1]+chr(ord(s[-1])+20)+'어요'
for V in (V1,V2,V3):
    for _,b,p,_ in V: assert past(b)==pl(p),(b,p)
for b,_,p in Q2: assert past(b)==pl(p),(b,p)
print('활용 OK')
