import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'korean_yearend'))
from base import *
OUT=sys.argv[1]
R=lambda s:f'<b style="color:#c8372d">{s}</b>'
B=lambda s:f'<b style="color:#2f5fb3">{s}</b>'
g=lambda s,k=24:f'<span class="sm" style="font-size:{k}px">{z(s)}</span>'
BL='<span class="bl" style="min-width:70px;border-color:#8b8a84"></span>'
LONG=lambda w:f'<span class="bl" style="min-width:{w}px;border-color:#8b8a84"></span>'
def lines(L,k=1.75,s=30): return ''.join(f'<p style="font-size:{s}px;line-height:{k};margin:0">{i}. {a} {g(t)}</p>' for i,(a,t) in enumerate(L,1))
import re
mark=lambda s:re.sub(r'\{(.+?)\}',lambda m:(R if m[1] in('이','가','제가') else B)(m[1]),s)
blank=lambda s:re.sub(r'\{(.+?)\}',BL,s)
T='이/가 · 을/를 연습 더 하기'
d=Doc(T,4);P=d.P

Q1=[("빵( 이 / 을 ) 사요.","买面包","빵{을}"),("방( 이 / 을 ) 커요.","房间很大","방{이}"),("숙제( 가 / 를 ) 있어요.","有作业","숙제{가}"),("사진( 이 / 을 ) 찍어요.","拍照片","사진{을}"),("머리( 가 / 를 ) 아파요.","头疼","머리{가}"),("노래( 가 / 를 ) 들어요.","听歌","노래{를}"),("교실( 이 / 을 ) 추워요.","教室很冷","교실{이}"),("남자 친구( 가 / 를 ) 없어요.","没有男朋友","남자 친구{가}"),("차( 가 / 를 ) 마셔요.","喝茶","차{를}"),("떡볶이( 가 / 를 ) 매워요.","炒年糕很辣","떡볶이{가}"),("책( 이 / 을 ) 빌려요.","借书","책{을}"),("아기( 가 / 를 ) 웃어요.","宝宝在笑","아기{가}")]
P(f'''<h2>연습 더 하기 ① <em>뒤의 말을 보세요</em></h2><div class="sub">{z("先看后面的词，再选小标签。")}</div><div class="g">
<div class="card ink"><p style="margin:0;font-size:29px;line-height:1.65"><span class="hl">뭐를?</span> 하고 물을 수 있는 동작 → <b style="color:#9cc4ff">을/를</b><br><span style="color:#c9d3e6">{z("能问「买什么？喝什么？」的动作")}</span><br>있어요, 없어요, 형용사 → <b style="color:#ff9d8f">이/가</b><br><span style="color:#c9d3e6">{z("有、没有、形容词（大、冷、辣）")}</span><br>그 동작을 하는 사람 → <b style="color:#ff9d8f">이/가</b> <span style="color:#c9d3e6">{z("做动作的人")}</span></p></div>
<div class="card"><h3>1단계. 맞는 것에 ○ 하세요. {g("圈出对的")}</h3>{lines([(a,t) for a,t,_ in Q1],1.8)}</div></div>''',1,'① 고르기',z('选择'),0)

Q2=[("옷{을} 사요.","买衣服","옷{이} 예뻐요.","衣服漂亮"),("돈{을} 벌어요.","赚钱","돈{이} 없어요.","没有钱"),("버스{를} 타요.","坐公交车","버스{가} 와요.","公交车来"),("드라마{를} 봐요.","看电视剧","드라마{가} 재미있어요.","电视剧有意思"),("물{을} 마셔요.","喝水","물{이} 차가워요.","水很凉"),("고양이{를} 좋아해요.","喜欢猫","고양이{가} 귀여워요.","猫很可爱"),("음식{을} 만들어요.","做菜","음식{이} 맛있어요.","菜很好吃")]
Q3=[("시간을 없어요.","没有时间","✕ → 시간{이} 없어요."),("신발이 예뻐요.","鞋子漂亮","○"),("지하철가 빨라요.","地铁很快","✕ → 지하철{이} 빨라요."),("누가 왔어요?","谁来了？","○"),("언니가 운동이 해요.","姐姐做运动","✕ → 언니가 운동{을} 해요."),("휴대폰을 비싸요.","手机很贵","✕ → 휴대폰{이} 비싸요."),("저가 갈게요.","我去吧","✕ → {제가} 갈게요.")]
P(f'''<h2>연습 더 하기 ② <em>같은 말, 다른 조사</em></h2><div class="sub">{z("名词一样，后面的词不一样 → 小标签也不一样！")}</div><div class="g">
<div class="card"><h3>2단계. 빈칸을 채우세요. {g("左右对比着填")}</h3><div style="display:grid;grid-template-columns:1fr 1.12fr;gap:0 20px">'''+''.join(f'<div style="font-size:28px;line-height:1.35;padding:7px 0;border-top:2px solid #f0ebdf">{i}. {blank(a)}<br>{g(b,23)}</div><div style="font-size:28px;line-height:1.35;padding:7px 0;border-top:2px solid #f0ebdf">{blank(c)}<br>{g(e,23)}</div>' for i,(a,b,c,e) in enumerate(Q2,1))+f'''</div></div>
<div class="card tint"><h3>3단계. 맞으면 ○, 틀리면 고치세요. {g("对的画○，错的改正")}</h3>'''+''.join(f'<p style="font-size:29px;line-height:1.7;margin:0">{i}. {a} {g(t)} → {LONG(290)}</p>' for i,(a,t,_) in enumerate(Q3,1))+'''</div></div>''',2,'② 비교',z('对比'),2)

Q4=[("언니{가} 옷{을} 사요.","姐姐买衣服"),("아빠{가} 신문{을} 읽어요.","爸爸看报纸"),("학생{이} 질문{을} 해요.","学生提问"),("강아지{가} 물{을} 마셔요.","小狗喝水"),("형{이} 버스{를} 타요.","哥哥坐公交车"),("누{가} 창문{을} 열었어요?","谁开了窗户？"),("제{가} 커피{를} 살게요. ☕","咖啡我来请"),("동생{이} 제 과자{를} 먹었어요. 😭","弟弟吃了我的零食")]
Q5=[("엄마 / 과일 / 사다","妈妈买水果","엄마{가} 과일{을} 사요."),("친구 / 한국 노래 / 듣다","朋友听韩国歌","친구{가} 한국 노래{를} 들어요."),("남자 친구 / 꽃 / 주다","男朋友送花","남자 친구{가} 꽃{을} 줘요."),("김치찌개 / 맛있다","泡菜汤好吃","김치찌개{가} 맛있어요.")]
P(f'''<h2>연습 더 하기 ③ <em>두 개를 같이</em></h2><div class="sub">{z("做动作的人 → 이/가，动作的对象 → 을/를")}</div><div class="g">
<div class="card"><h3>4단계. 두 칸을 다 채우세요. {g("两个空都要填")}</h3>{lines([(blank(a),t) for a,t in Q4],1.85)}</div>
<div class="card tint"><h3>5단계. 문장을 만드세요. {g("加上小标签，变成句子（…요）")}</h3><p style="font-size:27px;margin:4px 0">예) 동생 / 빵 / 먹다 → 동생{R("이")} 빵{B("을")} 먹어요.</p>'''+''.join(f'<div style="font-size:29px;margin-top:10px">{i}. {a} {g(t)}</div><div style="height:48px;border-bottom:3px solid #b9c6e3;margin-left:34px"></div>' for i,(a,t,_) in enumerate(Q5,1))+'''</div></div>''',3,'③ 문장',z('句子'),2)

S="날씨{가} 좋아요. ☀️ 저는 친구{를} 만나요.|그런데 친구{가} 안 와요. 😡|저는 커피{를} 마셔요. 커피{가} 너무 비싸요.|이제 돈{이} 없어요. 😭|드디어 친구{가} 와요!|친구{가} 밥{을} 사요.|친구{가} 정말 좋아요! 🥰"
n=[0]
def num(m): n[0]+=1; return f'<sup style="font-size:19px;color:#8b8a84">{n[0]}</sup>'+BL
story='<br>'.join(re.sub(r'\{(.+?)\}',num,x) for x in S.split('|'))
Q7=[("买衣服。","옷{을} 사요."),("衣服很漂亮。","옷{이} 예뻐요."),("没有男朋友。","남자 친구{가} 없어요."),("妈妈做菜。","엄마{가} 음식{을} 만들어요. / 엄마{가} 요리{를} 해요."),("谁来了？","누{가} 왔어요?")]
P(f'''<h2>연습 더 하기 ④ <em>이야기 완성하기</em></h2><div class="sub">{z("把故事填完，然后大声读一遍。")}</div><div class="g">
<div class="card"><h3>6단계. 이/가, 을/를을 넣으세요. {g("一共10个空")}</h3><p style="font-size:30px;line-height:1.95;margin:0">{story}</p></div>
<div class="card" style="padding:14px 28px 17px"><p class="sm" style="font-size:25px;line-height:1.6;margin:0">{z("天气很好。我见朋友。可是朋友不来。我喝咖啡。咖啡太贵了。现在没有钱了。朋友终于来了！朋友请我吃饭。朋友真好！")}<br><b>그런데</b> {z("可是")}　<b>이제</b> {z("现在")}　<b>드디어</b> {z("终于")}　<b>밥을 사다</b> {z("请吃饭")}　<b>저는</b> {z("我")}</p></div>
<div class="card tint"><h3>7단계. 한국어로 쓰세요. {g("翻译成韩语")}</h3>'''+''.join(f'<div style="display:flex;align-items:flex-end;gap:16px;height:58px;font-size:28px"><span class="nw">{i}. {z(a)}</span><span style="flex:1;border-bottom:3px solid #cfc8b8"></span></div>' for i,(a,_) in enumerate(Q7,1))+'''</div></div>''',4,'④ 이야기',z('故事'),1)
d.save(OUT+'/s.html')

t=Doc(T+' · 정답',2)
def A(h,L,cols=1):
    return f'<div class="card" style="padding:12px 28px 15px"><h3>{h}</h3><div style="display:grid;grid-template-columns:repeat({cols},auto);gap:0 18px;font-size:26px;line-height:1.6;font-weight:400">'+''.join(f'<span>{i}. {mark(x)}</span>' for i,x in enumerate(L,1))+'</div></div>'
t.P(f'''<h2>정답 <em>{z("答案")}</em></h2><div class="g">
{A("1단계",[x for _,_,x in Q1],4)}
{A("2단계",[a+' / '+c for a,_,c,_ in Q2],1)}
{A("3단계",[x for _,_,x in Q3],2)}
{A("4단계",[re.sub(r" [☕😭]","",a) for a,_ in Q4],2)}
</div>''',1,'정답','먼저 풀고 보세요',5)
t.P(f'''<h2>정답 <em>{z("答案")}</em></h2><div class="g">
{A("5단계",[x for _,_,x in Q5],1)}
{A("6단계",[x for x in re.findall(r'[가-힣]+\{.+?\}',S)],3)}
{A("7단계",[x for _,x in Q7])}</div>''',2,'정답','먼저 풀고 보세요',5)
t.save(OUT+'/t.html')
