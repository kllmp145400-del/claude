import sys, os, re
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'korean_yearend'))
from base import *
OUT=sys.argv[1]
g=lambda s,k=24:f'<span class="sm" style="font-size:{k}px">{z(s)}</span>'
LONG=lambda w:f'<span class="bl" style="min-width:{w}px;border-color:#8b8a84"></span>'
A=[("어제 커피를 ( 마셔요 / 마셨어요 ).","昨天喝咖啡了。","마셨어요","昨天 → 过去式"),
   ("지금 비가 ( 와요 / 왔어요 ).","现在在下雨。","와요","지금（现在）→ 现在式"),
   ("지난주에 시험이 ( 어려워요 / 어려웠어요 ).","上周的考试很难。","어려웠어요","中文没有「了」，也是以前的事")]
B=[("어제 신발을",".","사다","昨天买鞋了。","샀어요","사요 → 샀어요"),
   ("주말에 방을",".","청소하다","周末打扫房间了。","청소했어요","하다 → 했어요"),
   ("아까 음악을",".","듣다","刚才听音乐了。","들었어요","들어요 → 들었어요"),
   ("어제 날씨가",".","춥다","昨天天气很冷。","추웠어요","추워요 → 추웠어요")]
C=[("지난주에 친구가 청두에 와요.","上周朋友来成都了。","지난주에 친구가 청두에 <b>왔어요</b>.","上周 → 过去式"),
   ("어제에 도서관에서 책을 읽었어요.","昨天在图书馆看书了。","<b>어제</b> 도서관에서 책을 읽었어요.","어제 后面不加 에")]
p='<p style="font-size:32px;line-height:1.85;margin:0">'
d=Doc('과거형 10문제',0)
d.P(f'''<h2>과거형 <em>10문제</em> ✍️</h2><div class="sub">{z("过去式小测试：每题1分，满分10分")}　이름 {LONG(170)}　점수 {LONG(80)} / 10</div><div class="g">
<div class="card"><h3>맞는 것에 ○ 하세요. {g("圈出对的")}</h3>{''.join(f'{p}{i}. {a} {g(b)}</p>' for i,(a,b,*_) in enumerate(A,1))}</div>
<div class="card"><h3>과거형으로 쓰세요. {g("把（ ）里的词变成过去式")}</h3>{''.join(f'{p}{i}. {a} {LONG(200)}{e} {g("（"+w+"） "+b)}</p>' for i,(a,e,w,b,*_) in enumerate(B,4))}</div>
<div class="card"><h3>틀린 곳을 고치세요. {g("每句有一个错")}</h3>{''.join(f'{p}{i}. {a} {g(b)}<br>　→ {LONG(560)}</p>' for i,(a,b,*_) in enumerate(C,8))}</div>
<div class="card tint"><h3>대답하세요. {g("用过去式回答")}</h3>{p}10. 어제 저녁에 뭐 먹었어요? {g("昨天晚上吃什么了？")}<br>　→ 저는 어제 저녁에 {LONG(430)}.</p></div></div>''',0,'시험','小测试',1)
d.save(OUT+'/s.html')
t=Doc('과거형 10문제 · 정답',0)
rows=[(x,y) for *_,x,y in A]+[(x,y) for *_,x,y in B]+[(x,y) for *_,x,y in C]+[('저는 어제 저녁에 <b>라면을 먹었어요</b>. (예시)','我昨天晚上吃泡面了。吃什么都行，用 을/를 먹었어요 就对')]
t.P(f'''<h2>정답 <em>{z("答案")}</em></h2><div class="g"><table><tr><th></th><th>정답</th><th>{z("为什么")}</th></tr>'''+''.join(f'<tr><td class="nw"><b>{i}</b></td><td style="font-size:31px;font-weight:{400 if "<b>" in x else 700}">{x}</td><td>{z(y)}</td></tr>' for i,(x,y) in enumerate(rows,1))+f'''</table>
<div class="card tint"><h3>점수 {z("得分")}</h3><p style="font-size:30px;line-height:1.7;margin:0">9~10 → 다음 문법으로! {g("可以学下一个语法了 🎉")}<br>6~8 → 틀린 것만 다시! {g("错的题再做一遍 💪")}<br>0~5 → 과거형 자료 1, 2, 4쪽! {g("再看一遍过去式资料第1、2、4页 📖")}</p></div></div>''',0,'정답','먼저 풀고 보세요',5)
t.save(OUT+'/t.html')
