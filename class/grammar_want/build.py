import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from grammar_base import *
from content import *
OUT=sys.argv[1]
d=Doc('고 싶어요 쉬운 문법',8);P=d.P
b32='font-size:33px;font-weight:700;line-height:1.65;margin:0'

P(f'''<h2>뭐 <em>먹고 싶어요?</em></h2><div class="sub">{z("「想做……」用韩语怎么说？")}</div><div class="g">
<div class="card ink" style="padding:20px 34px 24px"><p style="font-size:39px;font-weight:900;margin:0;line-height:1.55">커피를 마셔요. {gd("喝咖啡。",28)}<br>커피를 마시{mk(W,True)}. {gd("<b>想</b>喝咖啡。",28)}</p></div>
<div class="card"><h3>어떻게 만들어요? {z("去掉「다」，直接加「고 싶어요」")}</h3><p style="{b32}">가<s style="color:#c93a3a">다</s> → 가{mk(W)} {g("想去",26)}<br>먹<s style="color:#c93a3a">다</s> → 먹{mk(W)} {g("想吃",26)}<br>공부하<s style="color:#c93a3a">다</s> → 공부하{mk(W)} {g("想学习",26)}</p></div>
<div class="card tint"><h3>좋은 소식 🎉 받침을 안 봐도 돼요!</h3>{sm("不用看有没有收音，也不分元音，加的方法都一样！",27)}</div>
{talk([("가: 뭐 먹{고 싶어요}?","想吃什么？"),("나: 라면을 먹{고 싶어요}. 🍜","想吃泡面。"),("가: 어디에 가{고 싶어요}?","想去哪里？"),("나: 제주도에 가{고 싶어요}. 🌊","想去济州岛。")],'묻고 대답해요 🗣️','问答练习',33)}
<div class="card"><h3>👂 발음 {z("发音")}</h3><p style="font-size:32px;line-height:1.55;margin:0">싶어요 <b>[시퍼요]</b>　가고 싶어요 <b>[가고 시퍼요]</b></p></div></div>''',1,'① 뜻',z('意思'),4)

V1=[("가다","去"),("오다","来"),("사다","买"),("보다","看"),("만나다","见面"),("배우다","学")]
V2=[("먹다","吃"),("마시다","喝"),("읽다","读"),("듣다","听"),("자다","睡觉"),("쉬다","休息")]
V3=[("여행하다","旅行"),("쇼핑하다","购物"),("운동하다","运动"),("전화하다","打电话")]
f=lambda a:mk(a[:-1]+W)
def tb(V): return f'<table><tr><th style="background:{WANT}">단어 {z("单词")}</th><th style="background:{WANT}">고 싶어요 {z("想……")}</th></tr>'+''.join(f'<tr><td class="nw" style="padding:9px 18px;font-size:28px">{a} {g(b,22)}</td><td class="nw" style="padding:9px 12px;font-size:30px;font-weight:700">{f(a)}</td></tr>' for a,b in V)+'</table>'
BAD=[("마셔고 싶어요","마시"+W),("봐고 싶어요","보"+W),("배워고 싶어요","배우"+W),("들고 싶어요","듣"+W)]
P(f'''<h2>같이 <em>만들어요</em></h2><div class="sub">{z("一起变：先读左边，再读右边。")}</div><div class="g">
{two(tb(V1),tb(V2),gap=14)}
<div class="card" style="padding:14px 28px 18px"><h3>⭐ 하다도 똑같아요 {z("「하다」也一样")}</h3><div style="display:grid;grid-template-columns:1fr 1fr;font-size:30px;line-height:1.65">{''.join(f'<span><b>{f(a)}</b> {g(b,23)}</span>' for a,b in V3)}</div></div>
<div class="card tint"><h3>⚠️ 「요」 말고 「다」! {z("要用原形「다」，不要用「요」的形式")}</h3><div style="display:grid;grid-template-columns:auto auto;gap:0 20px;font-size:31px;line-height:1.7;margin-top:2px">{''.join(f'<span>{X(a)}</span><span>{O(b)}</span>' for a,b in BAD)}</div></div>
<div class="go"><b class="hl">읽고 싶어요</b> <b>[일꼬 시퍼요]</b>　<b class="hl">먹고 싶어요</b> <b>[먹꼬 시퍼요]</b><br>{z("收音 ㄱ、ㄷ、ㅂ 后面的「고」读成「꼬」")}</div></div>''',2,'② 만들기',z('变化'),1)

def bx(col,a,b,rows): return f'<div style="background:{col};color:#fff;border-radius:24px;padding:14px 28px 22px"><div style="font-size:40px;font-weight:900;line-height:1.4">{a}</div><div style="font-size:26px;line-height:1.4">{z(b)}</div><div style="font-size:29px;font-weight:700;line-height:1.4;margin-top:10px;border-top:2px solid rgba(255,255,255,.4);padding-top:10px">'+''.join(f'<div style="margin-bottom:8px">{x}<br><span style="font-size:24px;font-weight:400">{z(y)}</span></div>' for x,y in rows)+'</div></div>'
P(f'''<h2><em>누가</em> 하고 싶어요?</h2><div class="sub">{z("中文都说「想」，韩语不一样！")}</div><div class="g">
{two(bx(WANT,"고 싶어요","我想、你想吗？",[("저는 서울에 가고 싶어요.","我想去首尔。"),("서울에 가고 싶어요?","你想去首尔吗？")]),bx(HE,"고 싶어 해요","别人想（他、她）",[("친구는 서울에 가고 싶어 해요.","朋友想去首尔。"),("동생은 자고 싶어 해요.","弟弟想睡觉。")]))}
<div class="card"><h3>어제 → 고 싶었어요 {z("以前想")}</h3><p style="font-size:32px;font-weight:700;line-height:1.6;margin:0">어제 치킨을 먹{mk(PW)}. 🍗 {g("昨天想吃炸鸡来着。",25)}<br>어제 콘서트에 가{mk(PW)}. 그런데 {mk("{못}")} 갔어요. 😭</p>{sm("昨天想去演唱会，可是没去成。",25)}</div>
{talk([("가: 주말에 뭐 하{고 싶어요}?","周末想做什么？"),("나: 집에서 쉬{고 싶어요}.","想在家休息。"),("가: 친구도 쉬{고 싶어 해요}?","朋友也想休息吗？"),("나: 아니요, 친구는 쇼핑하{고 싶어 해요}. 🛍️","不，朋友想购物。"),("가: 그럼 같이 {안} 가요?","那你不一起去吗？"),("나: 네, {안} 가{고 싶어요}. 😂","对，不想去。")],k=31)}</div>''',3,'③ 누가',z('谁想'),2)

P(f'''<h2>「想」이 <em>다 같아요?</em> ⚠️</h2><div class="sub">{z("中文的「想」有好几种，要小心！")}</div><div class="g">
<div class="card"><h3>1. {z("想你")} ❤️ → 보고 싶어요</h3><p style="{b32}">엄마가 보{mk(W)}. {g("想妈妈。",26)}<br>친구가 보{mk(W)}. {g("想朋友。",26)}</p>{sm("보다（见）＋ 고 싶어요 ＝ 想见 ＝ 想你",26)}<p style="font-size:30px;margin:4px 0 0">👉 누가 보{mk(W)}? {g("你想谁？",26)}</p></div>
<div class="card"><h3>2. {z("想要咖啡 → 名词后面不能直接加，要有动词")}</h3><p style="font-size:32px;line-height:1.65;margin:0">{X("커피 고 싶어요")}　{O("커피를 마시"+W)}<br>{X("휴대폰 고 싶어요")}　{O("휴대폰을 사"+W)}</p></div>
<div class="card"><h3>3. {z("「想」＝「觉得」的时候，不能用「고 싶어요」")}</h3>{sm("我想他是老师。（＝我觉得他是老师。）<br>这个「想」说的是想法，不是「고 싶어요」！",26)}</div>
<div class="card tint"><h3>4. {z("「不想」和「想，但是不行」")}</h3><p style="{b32}">{mk("{안} 먹"+W)}. {g("不想吃。",26)}<br>먹{mk(W)}. 그런데 {mk("{못}")} 먹어요. {g("想吃，可是吃不了。",26)}</p><p style="font-size:31px;margin:2px 0 0">{X("못 먹고 싶어요")}</p></div></div>''',4,'④ 조심',z('注意'),0)

ST=[("⏰","월요일 아침이에요.","星期一早上。"),("🛏️","더 자{고 싶어요}.","还想再睡一会儿。"),("🏫","학교에 {안} 가{고 싶어요}.","不想去学校。"),("💬","그런데 친구가 떡볶이를<br>먹{고 싶어 해요}.","可是朋友想吃辣炒年糕。"),("😋","저도 먹{고 싶어요}!","我也想吃！"),("🏃","5분 후, 학교에 갔어요.","5分钟后，我去学校了。")]
RQ=[("무슨 요일이에요?","星期几？"),("친구는 뭐를 먹고 싶어 해요?","朋友想吃什么？"),("월요일 아침에 뭐 하고 싶어요?","你星期一早上想做什么？")]
P(f'''<h2>월요일 <em>아침</em> 📖</h2><div class="sub">{z("先听老师读，再自己读一遍。")}</div><div class="g">
{story(ST)}
<div class="card ink" style="padding:16px 30px 20px"><p style="font-size:29px;margin:0;line-height:1.55;color:#fff">{z("第4句为什么是「싶어 해요」？")}<br><span style="color:#c9d3e6">{z("因为说的是「朋友想吃」，不是「我想吃」。")}</span></p></div>
<div class="card tint"><h3>대답해요 🙋 {z("看故事回答")}</h3><p style="font-size:31px;line-height:1.7;margin:0">{'<br>'.join(f'{i}) {a} {g(b)}' for i,(a,b) in enumerate(RQ,1))}</p></div></div>''',5,'⑤ 읽기',z('阅读'),2)

P(f'''<h2>연습해요 ① <em>만들기</em></h2><div class="sub">{z("忘了的话，翻回第2、3页看看。")}</div><div class="g">
<div class="card"><h3>1단계. 맞는 것에 ○ 하세요. {g("圈出对的")}</h3><div style="display:grid;grid-template-columns:1fr 1fr">{''.join(f'<p style="font-size:28px;line-height:1.5;margin:4px 0">{i}. <b>{a}</b> {g(c)}<br><span class="nw">( {b} )</span></p>' for i,(a,b,c,_) in enumerate(Q1,1))}</div></div>
<div class="card"><h3>2단계. 「고 싶어요」로 쓰세요. {g("去掉「다」，加「고 싶어요」")}</h3><div style="display:grid;grid-template-columns:1fr 1fr">{''.join(f'<p style="font-size:29px;line-height:1.9;margin:0">{i}. {a} {g(b,23)} → {LONG(145)}</p>' for i,(a,b,_) in enumerate(Q2,1))}</div></div>
<div class="card tint"><h3>3단계. 누가? 언제? {g("谁想？什么时候？选对的")}</h3>{''.join(f'<p style="font-size:28px;line-height:1.75;margin:0">{i}. {a} {g(b,23)}</p>' for i,(a,b,_) in enumerate(Q3,1))}</div></div>''',6,'⑥ 연습',z('练习'),1)

def f5(s): return re.sub(r'\[(.+?)\|.+?\](\.)',lambda m:f'{LONG(190)}{m[2]} {g("("+m[1]+")",24)}',s)
bank=[("콘서트를 보다","看演唱会"),("한복을 입다","穿韩服"),("사진을 찍다","拍照"),("친구를 만나다","见朋友"),("닭발을 먹다","吃鸡爪"),("쇼핑하다","购物")]
P(f'''<h2>연습해요 ② <em>쓰고 말하기</em></h2><div class="sub">{z("写完以后，大声读一遍。")}</div><div class="g">
<div class="card"><h3>4단계. 틀린 곳을 고치세요. {g("每句有一个错")}</h3>{''.join(f'<p style="font-size:28px;line-height:1.75;margin:0">{i}. {a} {g(b,23)} → {LONG(300)}</p>' for i,(a,b,_) in enumerate(Q4,1))}</div>
<div class="card"><h3>5단계. 하고 싶어요. 그런데… {g("想……，可是……")}</h3>{''.join(f'<p style="font-size:28px;line-height:1.5;margin:0 0 6px">{i}. {f5(a)}<br><span style="padding-left:30px">{g(b,23)}</span></p>' for i,(a,b) in enumerate(Q5,1))}</div>
<div class="card tint"><h3>6단계. 서울에서 뭐 하고 싶어요? ✈️ {g("想在首尔做的3件事")}</h3><p style="font-size:29px;line-height:1.75;margin:0">{'<br>'.join(f'{i}) 저는 서울에서 {LONG(330)}고 싶어요.' for i in (1,2,3))}</p><p style="font-size:25px;line-height:1.6;margin:4px 0 0">{' · '.join(f'<span class="nw">{a} {g(b,21)}</span>' for a,b in bank)}</p><p style="font-size:28px;font-weight:700;margin:6px 0 0">👉 선생님은요? {g("也问问老师！",24)}</p></div></div>''',7,'⑦ 연습',z('练习'),2)

DL=[("친구","뭐 먹{고 싶어요}?","你想吃什么？",0),("나","닭발 먹{고 싶어요}! 🌶️","我想吃鸡爪！",1),("친구","매운 거 잘 먹어요?","你能吃辣吗？",0),("나","아니요, 잘 {못} 먹어요. 😅","不，不太能吃。",1),("나","저기요! 이거 많이 매워요?","你好！这个很辣吗？",1),("직원","네, 많이 매워요.","嗯，很辣。",0),("나","{안} 매운 거 있어요?","有不辣的吗？",1),("직원","계란찜은 {안} 매워요.","蒸蛋不辣。",0),("나","그럼 닭발하고 계란찜 주세요!","那请给我鸡爪和蒸蛋！",1)]
def bub(w,a,b,me):
    if me: return f'<div style="background:{WANT};color:#fff;border-radius:22px;border-bottom-right-radius:6px;padding:8px 24px 11px;width:fit-content;margin-left:auto;font-size:30px;font-weight:700;line-height:1.4">{mk(a,True)} <span style="font-size:23px;font-weight:400">{z(b)}</span></div>'
    return f'<div style="display:flex;align-items:center;gap:12px"><span style="font-size:23px;font-weight:900;color:#8b8a84;width:52px">{w}</span><div style="background:#fff;border:3px solid #e6dfd1;border-radius:22px;border-bottom-left-radius:6px;padding:7px 24px 10px;width:fit-content;font-size:30px;font-weight:700;line-height:1.4">{mk(a)} {g(b,23)}</div></div>'
KEY=[("매운 거 {못} 먹어요.","我不能吃辣。"),("{안} 맵게 해 주세요.","请做成不辣的。"),("양념장은 빼 주세요.","请不要放辣酱。"),("이거 하나 주세요.","请来一份这个。")]
P(f'''<h2>서울 <em>식당에서</em> 🍲</h2><div class="sub">{z("和老师分角色读两遍，然后换角色。")}　친구 {z("朋友")} · 직원 {z("店员")}</div><div class="g">
<div style="display:flex;flex-direction:column;gap:9px">{''.join(bub(*r) for r in DL[:4])}<div style="display:flex;align-items:center;gap:16px;color:#8b8a84;font-size:23px;font-weight:700"><i style="flex:1;border-top:2px dashed #cfc8ba"></i>직원을 불러요 {z("叫店员")}<i style="flex:1;border-top:2px dashed #cfc8ba"></i></div>{''.join(bub(*r) for r in DL[4:])}</div>
<div class="card tint"><h3>통째로 외워요 ⭐ {z("整句背下来，去首尔就能用")}</h3><div style="display:grid;grid-template-columns:1fr 1fr;gap:4px 20px;margin-top:4px">{''.join(f'<div style="font-size:30px;font-weight:700;line-height:1.35">{mk(a)}<br>{g(b,24)}</div>' for a,b in KEY)}</div></div>
<div class="card ink" style="padding:14px 30px 18px"><h3 style="color:#fff">바꿔서 말해요 🔁 {z("换一个菜，再说一遍")}</h3><p style="font-size:28px;line-height:1.6;margin:0">🌶️ 매워요: 떡볶이 {gd("辣炒年糕",23)} · 짬뽕 {gd("辣海鲜面",23)} · 낙지볶음 {gd("辣炒章鱼",23)}<br>😊 안 매워요: 순대국밥 {gd("血肠汤饭",23)} · 삼계탕 {gd("参鸡汤",23)} · 갈비탕 {gd("排骨汤",23)}</p></div></div>''',8,'⑧ 실전',z('实战'),4)
d.save(OUT+'/s.html')

# 검사: 다 빼고 + 고 싶어요 / 보기 안에 정답 / 빈칸 정답
import itertools
def want(b,e='고 싶어요'): return b[:-1]+e
for a,b,c,x in Q1:
    assert pl(x) in [t.strip() for t in b.split('/')],(a,b,x)
    assert pl(x) in (want(a),want(a.split()[-1],'고 싶어 해요')),(a,x)
for a,c,x in Q2: assert pl(x)==want(a),(a,x)
for a,b,x in Q3: assert x in a,(a,x)
for s,_ in Q5:
    m=re.search(r'\[(.+?)\|(.+?)\]',s); assert pl(m[2]) in [want(m[1],e) for e in ('고 싶어요','고 싶어 해요','고 싶었어요')],m[0]
print('문제·정답 검사 OK')
