import sys, os, re
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'korean_yearend'))
from base import *
OUT=sys.argv[1]
c=lambda k:(lambda s:f'<b style="color:{k}">{s}</b>')
E1,E2='#c25a0c','#7a4a9c'
O,V=c(E1),c(E2); OY,VY=c('#ffb36b'),c('#d3b0f2')
R,B,N=c('#c8372d'),c('#2f5fb3'),c('#1d7a55')
def mk(s,dark=False):
    f={'에':OY if dark else O,'에서':VY if dark else V,'이':R,'가':R,'을':B,'를':B,'은':N,'는':N}
    return re.sub(r'\{(.+?)\}',lambda m:f.get(m[1],lambda x:f'<b>{x}</b>')(m[1]),s)
sm=lambda s,k=26:f'<div class="sm" style="font-size:{k}px">{z(s)}</div>'
g=lambda s,k=24:f'<span class="sm" style="font-size:{k}px">{z(s)}</span>'
BL='<span class="bl" style="min-width:88px;border-color:#8b8a84"></span>'
LONG=lambda w:f'<span class="bl" style="min-width:{w}px;border-color:#8b8a84"></span>'
blank=lambda s:re.sub(r'\{(.+?)\}',BL,s)
def ex(a,b): return f'<div class="card" style="padding:12px 26px 15px"><p style="font-size:32px;font-weight:700;line-height:1.4;margin:0">{mk(a)}</p>{sm(b)}</div>'
def two(*x): return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">{"".join(x)}</div>'
def h3(a,b): return f'<h3 style="font-size:32px">{a} {g(b,27)}</h3>'
def box(col,a,b,e): return f'<div style="background:{col};color:#fff;border-radius:26px;padding:18px 28px 24px"><div style="font-size:72px;font-weight:900;line-height:1.4">{a}</div><div style="font-size:31px;font-weight:700">{b}</div><div style="font-size:27px">{z(e)}</div></div>'
T='에 · 에서 쉬운 문법'
d=Doc(T,7);P=d.P

P(f'''<h2>에와 에서, <em>뭐가 달라요?</em></h2><div class="sub">{z("中文的一个「在」，韩语要分成两个！")}</div><div class="g">
{two(box(E1,"에 📍","가는 곳, 있는 곳","一个点：去哪里、在哪里"),box(E2,"에서 🎬","무엇을 하는 곳","一个舞台：在哪里做什么"))}
<div class="card ink" style="padding:24px 34px 28px"><p style="font-size:41px;font-weight:900;margin:0;line-height:1.5">집{OY("에")} 있어요. <span style="font-size:28px;color:#c9d3e6;font-weight:400">{z("<b>在</b>家。")}</span><br>집{VY("에서")} 자요. <span style="font-size:28px;color:#c9d3e6;font-weight:400">{z("<b>在</b>家<b>睡觉</b>。")}</span></p></div>
<div class="card"><h3>뒤에 오는 말을 보세요 {z("看后面的词")}</h3>
<table style="margin-top:10px;border:2px solid #eee8db"><tr><td class="nw">{O("에")}</td><td>가다, 오다, 있다, 없다</td><td>{z("去、来、在、不在")}</td></tr><tr><td class="nw">{V("에서")}</td><td>먹다, 자다, 사다</td><td>{z("吃、睡、买（做什么）")}</td></tr></table></div>
<div class="card tint"><h3>좋은 소식 🎉 {z("好消息")}</h3><p>받침을 안 봐도 돼요! 집{O("에")}, 학교{O("에")}, 집{V("에서")}, 학교{V("에서")}</p>{sm("这次不用看收音，直接贴上去就行。")}</div></div>''',1,'① 뜻',z('意思'),3)

P(f'''<h2><em>에</em>는 언제 써요? 📍</h2><div class="sub">{z("先记住这3种情况就够了。")}</div><div class="g">
{h3("1. 어디에 가요? 어디에 와요?","去哪里？来哪里？")}
{two(ex("학교{에} 가요.","去学校。"),ex("친구가 집{에} 와요.","朋友来家里。"))}
{h3("2. 어디에 있어요?","在哪里？")}
{two(ex("저는 카페{에} 있어요.","我在咖啡厅。"),ex("화장실이 어디{에} 있어요?","洗手间在哪里？"))}
{h3("3. 언제?","什么时候？")}
{two(ex("세 시{에} 만나요.","三点见。"),ex("토요일{에} 쉬어요.","星期六休息。"))}
<div class="card tint"><h3>⚠️ {z("这些时间词不加")} 에!</h3><p style="font-size:31px"><b>오늘　어제　내일　지금</b> {g("今天、昨天、明天、现在",25)}</p><p style="font-size:31px"><span class="x">✕</span> 내일에 만나요　→　<span class="o">○</span> 내일 만나요</p></div></div>''',2,'② 에',z('点：去、在、时间'),3)

W=[("집{에서} 자요.","在家睡觉"),("도서관{에서} 책을 읽어요.","在图书馆看书"),("식당{에서} 밥을 먹어요.","在餐厅吃饭"),("회사{에서} 일해요.","在公司工作"),("공원{에서} 운동해요.","在公园运动"),("시장{에서} 과일을 사요.","在市场买水果")]
P(f'''<h2><em>에서</em>는 언제 써요? 🎬</h2><div class="sub">{z("在那个地方「做什么」，就用 에서。（去、来 除外，用 에）")}</div><div class="g">
<div class="card ink"><p style="font-size:33px;font-weight:700;line-height:1.55;margin:0">장소 + {VY("에서")} + (뭐를) + 동작</p><p style="color:#c9d3e6">{z("地方 ＋ 에서 ＋（什么）＋ 动作")}</p></div>
<table><tr><th>예문 {z("例句")}</th><th>{z("中文")}</th></tr>'''+''.join(f'<tr><td class="nw" style="font-size:32px;font-weight:700">{mk(a)}</td><td>{z(b)}</td></tr>' for a,b in W)+f'''</table>
<div class="card"><h3>하나 더! {z("还有一个意思：从")}</h3><p style="font-size:31px"><b>저는 청두{V("에서")} 왔어요.</b> {g("我从成都来。",26)}</p>{sm("注意：청두에 와요 ＝ 来成都　청두에서 와요 ＝ 从成都来")}</div>
<div class="card tint"><h3>💡 말할 때는 짧게 {z("说话时可以缩短")}</h3><p style="font-size:31px">여기에서 → <b>여기서</b>　어디에서 → <b>어디서</b></p><p style="font-size:31px">어디서 만나요? {g("在哪儿见？",26)}</p></div></div>''',3,'③ 에서',z('舞台：做动作'),4)

M=[("집{에} 가요.","回家。","집{에서} 드라마를 봐요.","在家看电视剧。"),("카페{에} 있어요.","在咖啡厅。","카페{에서} 친구를 만나요.","在咖啡厅见朋友。"),("한국{에} 가요.","去韩国。","한국{에서} 왔어요.","从韩国来的。")]
P(f'''<h2>헷갈려요? <em>같은 장소로 비교해요</em></h2><div class="sub">{z("地方一样，后面的词不一样 → 에 还是 에서？")}</div><div class="g">
'''+''.join(f'<div class="card" style="padding:14px 28px 17px"><div style="display:flex;gap:16px;font-size:32px;font-weight:700"><div style="flex:1">{mk(a)}{sm(b)}</div><div style="flex:1.25">{mk(e)}{sm(f)}</div></div></div>' for a,b,e,f in M)+f'''
<table><tr><th>틀려요 ✕</th><th>맞아요 ○</th><th>{z("为什么")}</th></tr>
<tr><td>학교에 공부해요.</td><td><b>학교{V("에서")} 공부해요.</b></td><td>{z("学习是动作")}</td></tr>
<tr><td>집에서 있어요.</td><td><b>집{O("에")} 있어요.</b></td><td>{z("있어요 → 에")}</td></tr>
<tr><td>식당에 밥을 먹어요.</td><td><b>식당{V("에서")} 밥을 먹어요.</b></td><td>{z("吃是动作")}</td></tr>
<tr><td>오늘에 가요.</td><td><b>오늘 가요.</b></td><td>{z("오늘 不加 에")}</td></tr></table>
<div class="go"><b class="hl">살다</b> {z("（住）")}는 둘 다 돼요: 서울{O("에")} 살아요 = 서울{V("에서")} 살아요<br><span class="sm" style="font-size:25px">{z("「住」两个都可以，不用担心。")}</span><br><b class="hl">앉다</b> {z("（坐）")}는 에: 의자{O("에")} 앉아요 {g("坐在椅子上（特别，记住就好）")}</div></div>''',4,'④ 비교',z('对比'),5)

desk='<div style="position:absolute;left:50%;margin-left:-85px;top:74px;width:170px;height:14px;background:#a9743f;border-radius:4px"></div><div style="position:absolute;left:50%;margin-left:-74px;top:88px;width:12px;height:66px;background:#a9743f"></div><div style="position:absolute;left:50%;margin-left:62px;top:88px;width:12px;height:66px;background:#a9743f"></div>'
def bx(zi=1,dx=0,bg='#d9a566'): return f'<div style="position:absolute;left:50%;margin-left:{-55+dx}px;top:62px;width:110px;height:90px;background:{bg};border:5px solid #a9743f;border-radius:6px;z-index:{zi}"></div>'
def cat(x,y,zi=2,s=60): return f'<div style="position:absolute;left:50%;margin-left:{x-s//2}px;top:{y}px;font-size:{s}px;line-height:1.15;z-index:{zi}">🐱</div>'
pos=[("위","上面",desk+cat(0,8),"책상 위{에}"),("아래","下面",desk+cat(0,88,2,56),"책상 아래{에}"),("안","里面",bx(1,0,'#fff6e6')+cat(0,74),"상자 안{에}"),("앞","前面",bx(1,-14)+cat(22,88,3,66),"상자 앞{에}"),("뒤","后面",cat(0,16,1,64)+bx(2),"상자 뒤{에}"),("옆","旁边",bx(1,-46)+cat(58,84),"상자 옆{에}")]
P(f'''<h2>고양이가 <em>어디에 있어요?</em></h2><div class="sub">{z("猫在哪里？ 位置词 ＋ 에 있어요")}</div><div class="g">
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px">'''+''.join(f'<div class="card" style="padding:12px 10px 16px;text-align:center"><div style="position:relative;height:160px">{pic}</div><div style="font-size:42px;font-weight:900;line-height:1.3">{w} {g(cz,27)}</div><div style="font-size:27px;font-weight:700">{mk(e)}</div></div>' for w,cz,pic,e in pos)+f'''</div>
<div class="card ink"><p style="font-size:34px;font-weight:700;margin:0;line-height:1.55">고양이가 책상 위{OY("에")} 있어요.</p><p style="color:#c9d3e6">{z("猫在桌子上面。 顺序：谁 ＋ 东西（地方） ＋ 位置 ＋ 에 ＋ 있어요")}</p></div>
<div class="card tint"><h3>같이 말해요 🗣️ {z("两个人练习")}</h3><p style="font-size:30px;line-height:1.7">가: 휴대폰이 어디{O("에")} 있어요? {g("手机在哪里？")}<br>나: 가방 안{O("에")} 있어요. {g("在包里。")}<br>가: 화장실이 어디{O("에")} 있어요? {g("洗手间在哪里？")}<br>나: 카페 옆{O("에")} 있어요. {g("在咖啡厅旁边。")}</p></div></div>''',5,'⑤ 위치',z('位置'),3)

Q1=[("학교( 에 / 에서 ) 가요.","去学校","학교{에}"),("도서관( 에 / 에서 ) 책을 읽어요.","在图书馆看书","도서관{에서}"),("저는 집( 에 / 에서 ) 있어요.","我在家","집{에}"),("회사( 에 / 에서 ) 일해요.","在公司工作","회사{에서}"),("친구가 청두( 에 / 에서 ) 와요.","朋友来成都","청두{에}"),("식당( 에 / 에서 ) 점심을 먹어요.","在餐厅吃午饭","식당{에서}"),("일요일( 에 / 에서 ) 만나요.","星期天见","일요일{에}"),("공원( 에 / 에서 ) 사진을 찍어요.","在公园拍照","공원{에서}")]
Q2=[("집{에} 가요.","回家","집{에서} 자요.","在家睡觉"),("카페{에} 있어요.","在咖啡厅","카페{에서} 커피를 마셔요.","在咖啡厅喝咖啡"),("시장{에} 가요.","去市场","시장{에서} 과일을 사요.","在市场买水果"),("한국{에} 가요.","去韩国","한국{에서} 한국어를 배워요.","在韩国学韩语")]
Q3=[("오늘","✕"),("두 시","{에}"),("내일","✕"),("토요일","{에}"),("지금","✕"),("아침","{에}")]
P(f'''<h2>연습해요 ① <em>고르기</em></h2><div class="sub">{z("先看后面的词：去、来、在？还是「做什么」？")}</div><div class="g">
<div class="card"><h3>1단계. 맞는 것에 ○ 하세요. {g("圈出对的")}</h3>'''+''.join(f'<p style="font-size:30px;line-height:1.72;margin:0">{i}. {a} {g(b)}</p>' for i,(a,b,_) in enumerate(Q1,1))+f'''</div>
<div class="card"><h3>2단계. 빈칸을 채우세요. {g("左右对比着填")}</h3><div style="display:grid;grid-template-columns:1fr 1.35fr;gap:0 18px">'''+''.join(f'<div style="font-size:28px;line-height:1.35;padding:7px 0;border-top:2px solid #f0ebdf">{i}. {blank(a)}<br>{g(b,23)}</div><div style="font-size:28px;line-height:1.35;padding:7px 0;border-top:2px solid #f0ebdf">{blank(e)}<br>{g(f,23)}</div>' for i,(a,b,e,f) in enumerate(Q2,1))+f'''</div></div>
<div class="card tint"><h3>3단계. 시간 뒤에 에를 써요? {g("要加 에 就写 에，不用就画 ✕")}</h3><div style="display:grid;grid-template-columns:1fr 1fr 1fr;font-size:30px;line-height:1.75">'''+''.join(f'<span>{i}. {a}{BL}</span>' for i,(a,_) in enumerate(Q3,1))+'''</div></div></div>''',6,'⑥ 연습',z('练习'),1)

Q4=[("도서관에 공부해요.","在图书馆学习","도서관{에서} 공부해요."),("저는 집에서 있어요.","我在家","저는 집{에} 있어요."),("내일에 만나요.","明天见","내일 만나요."),("카페에 일해요.","在咖啡厅工作","카페{에서} 일해요.")]
S="저는 여덟 시{에} 일어나요. ⏰|아홉 시{에} 학교{에} 가요.|학교{에서} 한국어를 배워요. 📖|식당{에서} 점심을 먹어요. 🍚|오후에 카페{에} 가요.|카페{에서} 친구를 만나요. ☕|밤{에} 집{에} 와요.|집{에서} 드라마를 봐요. 🥰"
n=[0]
def num(m): n[0]+=1; return f'<sup style="font-size:19px;color:#8b8a84">{n[0]}</sup>'+BL
story=[re.sub(r'\{(.+?)\}',num,x) for x in S.split('|')]
SZ=["我八点起床。","九点去学校。","在学校学韩语。","在餐厅吃午饭。","下午去咖啡厅。","在咖啡厅见朋友。","晚上回家。","在家看电视剧。"]
P(f'''<h2>연습해요 ② <em>나의 하루</em></h2><div class="sub">{z("我的一天：填完以后大声读一遍。")}</div><div class="g">
<div class="card"><h3>4단계. 틀린 곳을 고치세요. {g("每句有一个错")}</h3>'''+''.join(f'<p style="font-size:29px;line-height:1.75;margin:0">{i}. {a} {g(b)} → {LONG(300)}</p>' for i,(a,b,_) in enumerate(Q4,1))+f'''</div>
<div class="card"><h3>5단계. 에, 에서를 넣으세요. {g("一共10个空")}</h3>'''+''.join(f'<p style="font-size:30px;line-height:1.8;margin:0">{a} {g(b,23)}</p>' for a,b in zip(story,SZ))+f'''</div>
<div class="card tint"><h3>6단계. 나는 어때요? 🙋 {g("说说你自己")}</h3><p style="font-size:29px;line-height:1.8;margin:0">가: 내일 어디에 가요? {g("明天去哪里？")}<br>나: {LONG(230)}에 가요.<br>가: 거기에서 뭐 해요? {g("在那里做什么？")}<br>나: 거기에서 {LONG(330)}.</p></div></div>''',7,'⑦ 연습',z('练习'),2)
d.save(OUT+'/s.html')

t=Doc(T+' · 정답',0)
def A(h,L,cols=1): return f'<div class="card" style="padding:12px 28px 16px"><h3>{h}</h3><div style="display:grid;grid-template-columns:repeat({cols},auto);gap:0 18px;font-size:28px;line-height:1.6">'+''.join(f'<span>{i}. {mk(x)}</span>' for i,x in enumerate(L,1))+'</div></div>'
t.P(f'''<h2>정답 <em>{z("答案")}</em></h2><div class="g">
{A("1단계",[x for _,_,x in Q1],4)}
{A("2단계",[a+' / '+e for a,_,e,_ in Q2])}
{A("3단계",[a+' '+b if b=='✕' else a+b for a,b in Q3],3)}
{A("4단계",[x for _,_,x in Q4],2)}
{A("5단계",[x for x in re.findall(r'(?:(?:여덟|아홉) )?[가-힣]+\{.+?\}',S)],4)}
<div class="card" style="padding:12px 28px 16px"><h3>6단계 (예시) {z("参考")}</h3><p style="font-size:28px;line-height:1.6;margin:0">나: 백화점{O("에")} 가요. {g("去商场。")}<br>나: 거기{V("에서")} 옷을 사요. {g("在那里买衣服。")}</p></div></div>''',0,'정답','먼저 풀고 보세요',5)
t.save(OUT+'/t.html')
