import sys, os, importlib.util
H0=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H0,'..'))
from grammar_base import *
import quiz_content as qc
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
N=load(H0+'/content.py','neg'); K=load(H0+'/../grammar_want/content.py','want')
OUT=sys.argv[1]
d=Doc('안 / 못 · 고 싶어요 · 선생님용 (학생에게 보내지 마세요)',0);P=d.P
def T(h,rows,c=None): return '<table><tr>'+''.join(f'<th{f" style=background:{c}" if c else ""}>{x}</th>' for x in h)+'</tr>'+''.join('<tr>'+''.join(f'<td{" class=nw" if i<2 else ""} style="padding:9px 16px;font-size:26px">{y}</td>' for i,y in enumerate(r))+'</tr>' for r in rows)+'</table>'
P(f'''<h2>90분 <em>진행 순서</em></h2><div class="sub">앞은 안/못, 뒤는 고 싶어요. 60분이면 맨 아래 순서로 하세요.</div><div class="g">{T(["시간","자료","이렇게 하세요"],[
("0–7분","말로만","<b>복습</b> “어제 뭐 했어요?” 과거형으로 3문장 듣기"),
("7–17분","안/못 1–2쪽","학교 두 문장을 읽고 “뭐가 달라요?” 먼저 묻기. 표는 같이 소리 내어 읽기"),
("17–25분","안/못 3–4쪽",f"「{z('没去')} = 안 갔어요」만 확실히. 콘서트 대화는 역할 바꿔서 2번"),
("25–30분","안/못 5쪽","다이어트 이야기. 5번과 6번이 왜 다른지 학생이 말하게 하기"),
("30–43분","안/못 6–7쪽","<b>1·3·5단계만</b> 쓰기 8분 + 「둘 다 못 먹어요」 게임 5분"),
("43–48분","쉬기",""),
("48–58분","고 싶어요 1–3쪽",f"「요」 말고 「다」에서 바꾸기. {z('朋友想')} → 싶어 해요"),
("58–65분","고 싶어요 4–5쪽","“누가 보고 싶어요?” 묻고, 월요일 아침 읽기"),
("65–75분","고 싶어요 6–7쪽","<b>1·3·5단계만</b> 쓰기 7분 + 서울에서 하고 싶은 것 3개 말하기"),
("75–82분","고 싶어요 8쪽","식당 역할극. 선생님이 직원 먼저, 그다음 바꾸기"),
("82–90분","시험지","1쪽(안/못)만. 2쪽(고 싶어요)은 다음 수업 처음에 복습으로")])}
<div class="card tint"><h3>60분이면</h3><p>복습 + 안/못 전부(43분) → 시험지 1쪽(9분) → 고 싶어요 8쪽 식당 대화만(8분).<br>고 싶어요 1–7쪽은 다음 시간에 하세요.</p></div>
<div class="card"><h3>8쪽 식당 대화는 두 번</h3><p>첫 번째는 <b>신주닭발</b>: 책에 있는 대로 (매워요 → 계란찜도 시키기)<br>두 번째는 <b>보승회관</b>: “이거 매워요?” “아니요, 안 매워요.” “그럼 순대국밥 하나 주세요!”</p></div></div>''',0,'선생님용 1','진행 순서',5)

f5=lambda Q:[re.search(r'\|(.+?)\]',a)[1] for a,_ in Q]
P(f'''<h2>정답 ① <em>안 / 못</em></h2><div class="g">
{ans("5쪽 대답해요",N.R,3)}
{ans("1단계",[x for *_,x in N.Q1],3)}
{ans("2단계",[x for *_,x in N.Q2],4)}
{ans("3단계",[x for *_,x in N.Q3],5)}
{ans("4단계",[x for *_,x in N.Q4],2,'<p class="sm" style="font-size:24px">하다 문제는 「운동을 안 해요」「일을 안 해요」처럼 을/를을 넣어도 맞아요.</p>')}
{ans("5단계",f5(N.Q5),3)}
<div class="card" style="padding:12px 28px 16px"><h3>6단계 (예시)</h3><p style="font-size:28px;line-height:1.6;margin:0">가: 저는 고수를 {mk("{못}")} 먹어요. 선생님은요?<br>나: 저도 {mk("{못}")} 먹어요! / 저는 좋아해요!</p></div>
<div class="card tint" style="padding:12px 28px 16px"><h3>수업 중에 한 번 더 물어보세요</h3><p style="font-size:27px;line-height:1.55;margin:0">“숙제했어요?” → 했어요 / 안 했어요 / 못 했어요 중에 진짜 답 고르기 😂</p></div></div>''',0,'선생님용 2','정답',5)

P(f'''<h2>정답 ② <em>고 싶어요</em></h2><div class="g">
{ans("5쪽 대답해요",K.R,1)}
{ans("1단계",[x for *_,x in K.Q1],3)}
{ans("2단계",[x for *_,x in K.Q2],4)}
{ans("3단계",[x for *_,x in K.Q3],5)}
{ans("4단계",[x for *_,x in K.Q4],1,'<p class="sm" style="font-size:24px">3번은 「콘서트에 가고 싶어요」도 맞아요.</p>')}
{ans("5단계",f5(K.Q5),3)}
<div class="card" style="padding:12px 28px 16px"><h3>6단계 (예시)</h3><p style="font-size:28px;line-height:1.6;margin:0">저는 서울에서 콘서트를 보{mk(K.W)}. / 한복을 입{mk(K.W)}.<br>선생님 대답 예: 저는 서울에서 엄마 밥을 먹{mk(K.W)}.</p></div></div>''',0,'선생님용 3','정답',5)

def qt(A,B,C,D,t):
    r=[(x,y) for *_,x,y in A]+[(x,y) for *_,x,y in B]+[(x,y) for *_,x,y in C]+[(D[3],D[4])]
    return f'<table><tr><th style="width:60px"></th><th>{t}</th><th>왜?</th></tr>'+''.join(f'<tr><td style="padding:5px 16px;font-size:25px">{i}</td><td style="padding:5px 16px;font-size:27px;font-weight:{400 if "<b>" in x else 700}">{x}</td><td style="padding:5px 16px;font-size:24px">{y}</td></tr>' for i,(x,y) in enumerate(r,1))+'</table>'
P(f'''<h2>정답 ③ <em>시험지</em></h2><div class="g">{qt(qc.NA,qc.NB,qc.NC,qc.ND,"1쪽 안 / 못")}{qt(qc.WA,qc.WB,qc.WC,qc.WD,"2쪽 고 싶어요")}
<div class="card tint" style="padding:12px 28px 16px"><p style="font-size:26px;line-height:1.55;margin:0"><b>9~10점</b> 다음 문법으로　<b>6~8점</b> 틀린 것만 다시　<b>0~5점</b> 2쪽 표부터 다시 읽기</p></div></div>''',0,'선생님용 4','정답',5)

S=[("안 / 못","안 是「不做」，못 是「想做，但是做不了」。","안 shì “bú zuò”, 못 shì “xiǎng zuò, dànshì zuò bu liǎo”."),
("넣는 자리","跟中文的「不」「不能」一样，放在动词前面。","Gēn Zhōngwén de “bù”, “bù néng” yíyàng, fàng zài dòngcí qiánmiàn."),
("하다","「学习、运动」这种词要分开，안 放在 해요 前面。","“Xuéxí, yùndòng” zhè zhǒng cí yào fēnkāi, 안 fàng zài 해요 qiánmiàn."),
("안 갔어요","中文说「没去」，韩语要用过去式。","Zhōngwén shuō “méi qù”, Hányǔ yào yòng guòqùshì."),
("형용사","形容词不能用 못，只能用 안。","Xíngróngcí bù néng yòng 못, zhǐ néng yòng 안."),
("고 싶어요","想做什么，就去掉 다，加 고 싶어요。","Xiǎng zuò shénme, jiù qùdiào 다, jiā 고 싶어요."),
("고 싶어 해요","说别人想做什么，要用 고 싶어 해요。","Shuō biérén xiǎng zuò shénme, yào yòng 고 싶어 해요."),
("보고 싶어요","韩语的「想你」，其实是「想见你」。","Hányǔ de “xiǎng nǐ”, qíshí shì “xiǎng jiàn nǐ”."),
("틀렸을 때","没关系，慢慢说，再来一遍。","Méi guānxi, mànmàn shuō, zài lái yí biàn.")]
P(f'''<h2>막히면 이렇게, <em>중국어로</em></h2><div class="sub">학생이 이해를 못 할 때만 짧게 쓰세요.</div><div class="g"><table>'''+''.join(f'<tr><td class="nw" style="font-size:23px;padding:10px 14px 10px 22px;color:#565c66">{a}</td><td style="padding:10px 18px 12px 10px"><span style="font-size:28px;font-weight:700">{z(b)}</span><br><span style="font-family:Noto Sans,Noto Sans KR;font-size:23px;color:#6b6e74">{c}</span></td></tr>' for a,b,c in S)+'</table></div>',0,'선생님용 5','중국어 설명',5)

BAD=[("안 공부해요","공부 안 해요"),("어제 안 가요","어제 안 갔어요"),("못 예뻐요","안 예뻐요"),("안 있어요 · 안 알아요","없어요 · 몰라요"),("마셔고 싶어요","마시고 싶어요"),("친구는 가고 싶어요","친구는 가고 싶어 해요")]
Q=[("「안 가요」하고 「가지 않아요」는 달라요?","뜻은 같아요. 말할 때는 「안 가요」를 많이 쓰고, 「가지 않아요」는 글에서 많이 써요."),
("「못 가요」하고 「갈 수 없어요」는요?","거의 같아요. 말할 때는 「못 가요」가 짧고 편해요."),
("「못해요」하고 「못 해요」는요?","실력이 없으면 붙여 써요: 노래를 못해요("+z("唱得不好")+"). 상황 때문이면 띄어 써요: 숙제를 못 했어요("+z("没能做")+"). 소리는 같아요."),
("「커피가 마시고 싶어요」도 맞아요?","네, 둘 다 맞아요. 지금은 배운 대로 「커피를」로 하면 돼요."),
("「가고 싶지 않아요」는요?","「안 가고 싶어요」하고 같은 뜻이에요. 더 세게 말하면 「가기 싫어요」예요."),
("「맛없어요」는 어떻게 읽어요?","[마덥써요]예요. 「맛있어요」는 [마시써요]예요.")]
P(f'''<h2>자주 틀려요 · <em>물어볼 것 같은 질문</em></h2><div class="g" style="margin-top:14px"><div class="card tint"><h3>자주 틀려요</h3><div style="display:grid;grid-template-columns:auto 1fr;gap:0 26px;font-size:28px;line-height:1.6">{''.join(f'<span>{X(a)}</span><span>{O(b)}</span>' for a,b in BAD)}</div></div>'''+''.join(f'<div class="card" style="padding:11px 26px 14px"><h3 style="font-size:28px">Q. {a}</h3><p style="font-size:26px">{b}</p></div>' for a,b in Q)+'''<div class="card ink"><h3 style="color:#fff">숙제</h3><p style="font-size:27px;color:#fff">① 수업에서 안 한 2·4단계<br>② 하고 싶은 것 2개, 못 먹는 것 2개 쓰기　예: 저는 한국에 가고 싶어요. / 저는 고수를 못 먹어요.</p></div></div>''',0,'선생님용 6','질문',5)
d.save(OUT+'/s.html')
import json; json.dump([[b,c] for _,b,c in S],open(OUT+'/pinyin.json','w'),ensure_ascii=False)
