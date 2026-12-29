import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from grammar_base import *
from content import *
OUT=sys.argv[1]
d=Doc('안 / 못 쉬운 문법',7);P=d.P
def bx(col,a,b,rows): return f'<div style="background:{col};color:#fff;border-radius:24px;padding:14px 28px 22px"><div style="font-size:52px;font-weight:900;line-height:1.35">{a}</div><div style="font-size:26px;line-height:1.4;min-height:73px">{z(b)}</div><div style="font-size:30px;font-weight:700;line-height:1.75;margin-top:10px;border-top:2px solid rgba(255,255,255,.4);padding-top:8px">'+'<br>'.join(f'{x} <span style="font-size:25px;font-weight:400">{z(y)}</span>' for x,y in rows)+'</div></div>'

P(f'''<h2><span style="color:{AN}">안</span> 가요? <span style="color:{MOT}">못</span> 가요?</h2><div class="sub">{z("否定：「不做」和「做不了」")}</div><div class="g">
<div class="card ink" style="padding:20px 34px 24px"><p style="font-size:37px;font-weight:900;margin:0;line-height:1.5">토요일이에요. 학교에 {mk("{안}",True)} 가요. 😎<br>{gd("今天是星期六，<b>不去</b>学校。",27)}<br>아파요. 학교에 {mk("{못}",True)} 가요. 🤒<br>{gd("生病了，<b>去不了</b>学校。",27)}</p></div>
{two(bx(AN,"안 🙅","不、没<br>自己不做，或者只是说事实",[("안 먹어요","不吃"),("안 매워요","不辣"),("비가 안 와요","不下雨")]),bx(MOT,"못 😭","不能、不会、…不了<br>想做，但是做不到",[("못 먹어요","吃不了"),("못 가요","去不了"),("못 자요","睡不着")]))}
<div class="card"><h3>어디에 넣어요? {z("放在哪里？")}</h3><p style="font-size:33px;font-weight:700;line-height:1.6;margin:0">가요 → {mk("{안} 가요")} → {mk("{못} 가요")} {g("去 → 不去 → 不能去",26)}</p>{sm("和中文的「不」「不能」一样，放在动词前面！动词不用变 🎉",26)}</div>
<div class="card tint"><h3>비교해요 {z("比一比")}</h3><p style="font-size:33px;font-weight:700;line-height:1.65;margin:0">술을 {mk("{안}")} 마셔요. {g("不喝酒。（不想喝）",26)}<br>술을 {mk("{못}")} 마셔요. {g("不会喝酒。（喝不了）",26)}</p></div></div>''',1,'① 뜻',z('意思'),2)

V=[("가요","去"),("와요","来"),("먹어요","吃"),("마셔요","喝"),("자요","睡觉"),("사요","买"),("봐요","看")]
H=[("공부","学习"),("운동","运动"),("일","工作"),("전화","打电话")]
td='class="nw" style="padding:8px 26px;font-size:32px;font-weight:700"'
P(f'''<h2>같이 <em>만들어요</em></h2><div class="sub">{z("一起变：从左到右大声读。")}</div><div class="g">
<table><tr><th style="padding-left:26px">지금 {z("现在")}</th><th style="padding-left:26px;background:{AN}">안 {z("不")}</th><th style="padding-left:26px;background:{MOT}">못 {z("…不了")}</th></tr>{''.join(f'<tr><td {td}>{a} {g(b)}</td><td {td}>{mk("{안} "+a)}</td><td {td}>{mk("{못} "+a)}</td></tr>' for a,b in V)}</table>
<div class="card tint"><h3>⭐ 하다는 달라요! {z("「○○하다」要分开")}</h3>{sm("안 / 못 放在「해요」前面，不是最前面！",26)}<div style="display:grid;grid-template-columns:auto auto auto auto;gap:0 14px;font-size:31px;line-height:1.65;margin-top:4px">{''.join(f'<span>{a}해요 {g(b,23)}</span><span>→</span><b>{mk(a+" {안} 해요")}</b><b>{mk(a+" {못} 해요")}</b>' for a,b in H)}</div></div>
<div class="go"><b class="hl">좋아해요</b> {z("是一个整体，不能分开")} → <b>{mk("{안} 좋아해요")}</b> {g("不喜欢",25)}</div>
<div class="card" style="padding:14px 28px 18px"><h3>👂 발음 {z("发音：못 后面的音会变")}</h3><div style="display:grid;grid-template-columns:1fr 1fr;font-size:31px;line-height:1.6"><span>못 가요 <b>[몯까요]</b></span><span>못 와요 <b>[모돠요]</b></span><span>못 먹어요 <b>[몬머거요]</b></span><span>못 해요 <b>[모태요]</b></span></div></div></div>''',2,'② 만들기',z('变化'),1)

W=[("{안} 가요","不去","{안} 갔어요","没去"),("{못} 가요","去不了","{못} 갔어요","没去成"),("{안} 먹어요","不吃","{안} 먹었어요","没吃"),("{못} 사요","买不到","{못} 샀어요","没买到"),("공부 {안} 해요","不学习","공부 {안} 했어요","没学习")]
P(f'''<h2>어제 <em>못 갔어요</em></h2><div class="sub">{z("和上次学的过去式一起用")}</div><div class="g">
<table><tr><th style="padding-left:26px">지금 {z("现在")}</th><th style="padding-left:26px">어제 {z("过去")}</th></tr>{''.join(f'<tr><td class="nw" style="font-size:32px;font-weight:700;padding:9px 26px">{mk(a)} {g(b,25)}</td><td class="nw" style="font-size:32px;font-weight:700;padding:9px 26px">{mk(c)} {g(e,25)}</td></tr>' for a,b,c,e in W)}</table>
<div class="card tint"><h3>⚠️ {z("中文「没去」没有「了」，韩语也要用过去式！")}</h3><p style="font-size:32px;line-height:1.6;margin:0">{X("어제 안 가요")}　{O("어제 {안} 갔어요")} {g("昨天没去",25)}</p></div>
<div class="card"><h3>선생님한테 뭐라고 말해요? {z("跟老师怎么说？")}</h3><p style="font-size:33px;font-weight:700;line-height:1.6;margin:0">숙제를 {mk("{안}")} 했어요. 😬 {g("没做作业。（就是没做）",25)}<br>숙제를 {mk("{못}")} 했어요. 🥺 {g("没能做作业。（想做，但是……）",25)}</p></div>
{talk([("가: 어제 콘서트에 갔어요?","昨天去演唱会了吗？"),("나: 아니요, {못} 갔어요.","没有，没去成。"),("가: 왜요?","为什么？"),("나: 표를 {못} 샀어요. 😭","没买到票。"),("가: 그럼 어제 뭐 했어요?","那昨天做什么了？"),("나: 집에서 영상을 봤어요. 잠도 {못} 잤어요.","在家看视频，觉也没睡好。")],k=30)}</div>''',3,'③ 어제',z('过去式'),4)

SP=[("있어요","有、在","없어요","没有、不在"),("알아요","知道","몰라요","不知道"),("맛있어요","好吃","맛없어요","不好吃"),("재미있어요","有意思","재미없어요","没意思"),("학생이에요","是学生","학생이 아니에요","不是学生"),("친구예요","是朋友","친구가 아니에요","不是朋友")]
P(f'''<h2><em>조심해요!</em> ⚠️</h2><div class="sub">{z("中国学生最容易错的地方")}</div><div class="g">
<div class="card"><h3>1. {z("形容词（辣、贵、漂亮……）只能用「안」")}</h3><p style="font-size:33px;line-height:1.65;margin:0">{X("못 매워요")}　{O("{안} 매워요")} {g("不辣",26)}<br>{X("못 비싸요")}　{O("{안} 비싸요")} {g("不贵",26)}</p></div>
<div class="card"><h3>2. {z("「○○하다」：안 / 못 在「해요」前面")}</h3><p style="font-size:33px;line-height:1.65;margin:0">{X("안 공부해요")}　{O("공부 {안} 해요")} {g("不学习",26)}</p></div>
<div class="card tint"><h3>3. 「안」을 안 써요 😂 {z("这些词不加「안」，有自己的否定形式")}</h3><div style="display:grid;grid-template-columns:auto auto 1fr;gap:0 18px;font-size:31px;line-height:1.66;margin-top:4px">{''.join(f'<span>{a} {g(b,24)}</span><span>→</span><span><b>{c}</b> {g(e,24)}</span>' for a,b,c,e in SP)}</div><p style="font-size:30px;margin:6px 0 0">{X("안 있어요")}　{X("안 알아요")}</p></div>
<div class="card ink"><h3 style="color:#fff">4. 대답해요 {z("怎么回答？和中文一样 👍")}</h3><p style="font-size:32px;line-height:1.7;margin:0">가: {mk("{안}",True)} 가요? {gd("你不去吗？")}<br>나: 네, {mk("{안}",True)} 가요. {gd("对，不去。")}<br>나: 아니요, 가요. {gd("不，我去。")}</p></div></div>''',4,'④ 조심',z('注意'),0)

ST=[("🥗","어제 다이어트를 시작했어요.","昨天开始减肥了。"),("☕","아침을 {안} 먹었어요.<br>커피를 마셨어요.","没吃早饭，喝了咖啡。"),("🍚","점심은 조금 먹었어요.","午饭吃了一点点。"),("🍗","밤에 친구가 치킨을 사 왔어요.","晚上朋友买来了炸鸡。"),("😌","저는 {안} 먹었어요.","我没吃。"),("😭","5분 후… {못} 참았어요.<br>다 먹었어요.","5分钟后……没忍住，全吃了。")]
RQ=[("아침을 먹었어요?","吃早饭了吗？"),("누가 치킨을 사 왔어요?","谁买来了炸鸡？"),("치킨을 {안} 먹었어요?","没吃炸鸡吗？")]
P(f'''<h2>다이어트 <em>첫날</em> 📖</h2><div class="sub">{z("减肥第一天。先听老师读，再自己读一遍。")}</div><div class="g">
{story(ST)}
<div class="card ink" style="padding:16px 30px 20px"><p style="font-size:29px;margin:0;line-height:1.55;color:#fff">{z("第5句用「안」，第6句用「못」，为什么？")}<br><span style="color:#c9d3e6">{z("第5句：自己决定不吃。　第6句：想忍，但是没忍住！")}</span></p></div>
<div class="card tint"><h3>대답해요 🙋 {z("看故事回答")}</h3><p style="font-size:31px;line-height:1.7;margin:0">{'<br>'.join(f'{i}) {pl(a)} {g(b)}' for i,(a,b) in enumerate(RQ,1))}</p></div></div>''',5,'⑤ 읽기',z('阅读'),2)

P(f'''<h2>연습해요 ① <em>고르기</em></h2><div class="sub">{z("忘了的话，翻回第2、4页看看。")}</div><div class="g">
<div class="card"><h3>1단계. 맞는 것에 ○ 하세요. {g("圈出对的")}</h3><div style="display:grid;grid-template-columns:1fr 1fr">{''.join(f'<p style="font-size:29px;line-height:1.5;margin:4px 0">{i}. <b>{a}</b> {g(c)}<br><span class="nw">( {b} )</span></p>' for i,(a,b,c,_) in enumerate(Q1,1))}</div></div>
<div class="card"><h3>2단계. 「안」이나 「못」을 넣으세요. {g("看中文，加上 안 或 못")}</h3><div style="display:grid;grid-template-columns:1fr 1fr">{''.join(f'<p style="font-size:29px;line-height:1.9;margin:0">{i}. {a} {g(b,24)} → {LONG(150)}</p>' for i,(a,b,_) in enumerate(Q2,1))}</div></div>
<div class="card tint"><h3>3단계. 안? 못? {g("不做，还是做不了？")}</h3>{''.join(f'<p style="font-size:28px;line-height:1.75;margin:0">{i}. {a} {g(b,23)}</p>' for i,(a,b,_) in enumerate(Q3,1))}</div></div>''',6,'⑥ 연습',z('练习'),1)

def f5(s): return re.sub(r'\[(.+?)\|.+?\](\.”?)',lambda m:f'{LONG(170)}{m[2]} {g("("+m[1]+")",24)}',s)
food=[("고수","香菜"),("닭발","鸡爪"),("순대","血肠"),("매운 음식","辣的"),("생선회","生鱼片"),("두리안","榴莲"),("우유","牛奶"),("가지","茄子")]
P(f'''<h2>연습해요 ② <em>쓰고 말하기</em></h2><div class="sub">{z("写完以后，大声读一遍。")}</div><div class="g">
<div class="card"><h3>4단계. 틀린 곳을 고치세요. {g("每句有一个错")}</h3>{''.join(f'<p style="font-size:28px;line-height:1.75;margin:0">{i}. {a} {g(b,23)} → {LONG(300)}</p>' for i,(a,b,_) in enumerate(Q4,1))}</div>
<div class="card"><h3>5단계. 어제 이야기예요. 과거형으로 쓰세요. {g("写成过去式")}</h3>{''.join(f'<p style="font-size:28px;line-height:1.72;margin:0">{i}. {f5(a)} {g(b,22)}</p>' for i,(a,b) in enumerate(Q5,1))}</div>
<div class="card tint"><h3>6단계. 우리 둘 다 못 먹어요! 🙅 {g("找出3个两个人都吃不了的东西")}</h3><p style="font-size:29px;line-height:1.7;margin:0">가: 저는 {LONG(140)}을/를 {mk("{못}")} 먹어요. 선생님은요? {g("老师呢？",23)}<br>나: 저도 {mk("{못}")} 먹어요! {g("我也吃不了！",23)}　/　저는 좋아해요! {g("我很喜欢！",23)}</p><p style="font-size:26px;line-height:1.6;margin:4px 0 0">{' · '.join(f'<span class="nw">{a} {g(b,22)}</span>' for a,b in food)}</p></div></div>''',7,'⑦ 연습',z('练习'),2)
d.save(OUT+'/s.html')

# 검사: 보기 안에 정답이 있는지, 과거형이 맞는지
for a,b,c,x in Q1: assert pl(x) in [t.strip() for t in b.split('/')],(a,b,x)
for a,c,x in Q2:
    w=pl(x); assert w in (f'안 {a}',f'못 {a}') or (a.endswith('해요') and w in (a[:-2]+' 안 해요',a[:-2]+' 못 해요')),(a,x)
for a,b,c,e in W:
    p,q=pl(a),pl(c); assert past(p)==q,(p,q)
base={'먹다':'먹어요','오다':'와요','타다':'타요','하다':'해요','자다':'자요'}
for s,_ in Q5:
    m=re.search(r'\[(안|못) (.+?)\|(.+?)\]',s); assert f'{m[1]} {past(base[m[2]])}'==pl(m[3]),m[0]
print('문제·정답·과거형 검사 OK')
