import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from grammar_base import *
from quiz_content import *
OUT=sys.argv[1]
p='<p style="font-size:32px;line-height:1.85;margin:0">'
def page(d,t,sub,A,B,C,D,hb,hd,c,w):
    d.P(f'''<h2>{t} <em>10문제</em> ✍️</h2><div class="sub">{z(sub)}　이름 {LONG(170)}　점수 {LONG(80)} / 10</div><div class="g">
<div class="card"><h3>맞는 것에 ○ 하세요. {g("圈出对的")}</h3>{''.join(f'{p}{i}. {a} {g(b)}</p>' for i,(a,b,*_) in enumerate(A,1))}</div>
<div class="card"><h3>{hb}</h3>{''.join(f'{p}{i}. {a} {LONG(w)}. {g("("+v+") "+b)}</p>' for i,(a,v,b,*_) in enumerate(B,4))}</div>
<div class="card"><h3>틀린 곳을 고치세요. {g("每句有一个错")}</h3>{''.join(f'{p}{i}. {a} {g(b)}<br>　→ {LONG(560)}</p>' for i,(a,b,*_) in enumerate(C,8))}</div>
<div class="card tint"><h3>{hd}</h3>{p}10. {D[0]} {g(D[1])}<br>　→ {D[2]} {LONG(430)}.</p></div></div>''',0,'시험','小测试',c)
d=Doc('안 / 못 · 고 싶어요 10문제',0)
page(d,'안 / 못','小测试：每题1分，满分10分',NA,NB,NC,ND,f'「안」이나 「못」을 넣어서 쓰세요. {g("看中文，加上 안 或 못，注意时间")}',f'대답하세요. {g("用「못」回答")}',2,200)
page(d,'고 싶어요','小测试：每题1分，满分10分',WA,WB,WC,WD,f'「고 싶어요」로 쓰세요. {g("看中文，注意是谁想")}',f'대답하세요. {g("用「고 싶어요」回答")}',4,270)
d.save(OUT+'/s.html')
for A in (NA,WA):
    for a,b,x,_ in A: assert x in [t.strip() for t in re.search(r'\((.+?)\)',a)[1].split('/')],a
for a,v,b,x,_ in WB: assert x in [v[:-1]+e for e in ('고 싶어요','고 싶어 해요')],x
print('시험지 정답 검사 OK')
