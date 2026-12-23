import re, sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'korean_yearend'))
from base import *
OUT = sys.argv[1]
R=lambda s:f'<b style="color:#c8372d">{s}</b>'
B=lambda s:f'<b style="color:#2f5fb3">{s}</b>'
RY=lambda s:f'<b style="color:#ff9d8f">{s}</b>'
BY=lambda s:f'<b style="color:#9cc4ff">{s}</b>'
sm=lambda s:f'<div class="sm" style="font-size:26px">{z(s)}</div>'
BL='<span class="bl" style="min-width:74px;border-color:#8b8a84"></span>'
big='style="font-size:34px;font-weight:700;line-height:1.4;margin:0"'
d=Doc('이/가 · 을/를 쉬운 문법',7);P=d.P
def ex(a,b): return f'<div class="card" style="padding:12px 28px 15px"><p {big}>{a}</p>{sm(b)}</div>'
def two(l,r): return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">{l}{r}</div>'
def h3(a,b): return f'<h3 style="font-size:32px">{a} <span class="sm" style="font-size:27px">{z(b)}</span></h3>'
def tag(c,a,b,e): return f'<div style="background:{c};color:#fff;border-radius:26px;padding:20px 28px 24px"><div style="font-size:76px;font-weight:900;line-height:1.15">{a}</div><div style="font-size:31px;font-weight:700">{b}</div><div style="font-size:28px">{z(e)}</div></div>'

P(f'''<h2>이/가와 을/를, <em>뭐가 달라요?</em></h2><div class="sub">{z("韩语的名词后面，要贴一个「小标签」。")}</div><div class="g">
{two(tag("#c8372d","이 / 가","누가? 뭐가?","谁？什么？（主语）"),tag("#2f5fb3","을 / 를","누구를? 뭐를?","动作的对象是谁、是什么？（宾语）"))}
<div class="card ink" style="text-align:center;padding:24px 28px 28px"><p style="font-size:46px;font-weight:900;margin:0">친구{RY("가")} 사과{BY("를")} 먹어요.</p><p style="font-size:29px;color:#c9d3e6">{z("朋友吃苹果。")}</p></div>
<div class="card"><h3>중국어하고 순서가 달라요 {z("语序不一样")}</h3>
<table style="margin-top:10px;border:2px solid #eee8db"><tr><td>{z("中文")}</td><td>{z("朋友")}</td><td>{z("<b>吃</b>")}</td><td>{z("苹果")}</td></tr><tr><td>한국어</td><td>친구{R("가")}</td><td>사과{B("를")}</td><td><b>먹어요</b></td></tr></table>
<p>한국어는 <b>동사가 맨 뒤</b>에 와요.</p>{sm("韩语的动词放在最后。中文看顺序，韩语看小标签。")}</div>
<div class="card tint"><h3>기억하세요 {z("记住")}</h3><p>{R("이/가")} = 하는 사람, 어떤 것 {z("做动作的人、被描述的东西")}<br>{B("을/를")} = 동작을 받는 것 {z("动作的对象")}</p></div></div>''',1,'① 뜻',z('意思'),0)

P(f'''<h2>받침이 <em>있어요? 없어요?</em></h2><div class="sub">{z("看最后一个字，下面有没有收音（받침）。")}</div><div class="g">
{two(f'<div class="card" style="text-align:center"><div style="font-size:92px;font-weight:900;line-height:1.2">책</div><p><b>받침이 있어요 ○</b></p>{sm("下面有收音ㄱ")}</div>',f'<div class="card" style="text-align:center"><div style="font-size:92px;font-weight:900;line-height:1.2">커피</div><p><b>받침이 없어요 ✕</b></p>{sm("最后的「피」下面没有收音")}</div>')}
<table><tr><th></th><th>받침 ○ {z("有收音")}</th><th>받침 ✕ {z("没有收音")}</th></tr><tr><td class="nw">{z("主语")}</td><td style="font-size:36px">책{R("이")}　가방{R("이")}</td><td style="font-size:36px">커피{R("가")}　친구{R("가")}</td></tr><tr><td class="nw">{z("宾语")}</td><td style="font-size:36px">책{B("을")}　가방{B("을")}</td><td style="font-size:36px">커피{B("를")}　친구{B("를")}</td></tr></table>
<div class="card ink"><h3>쉽게 외우기 {z("记忆方法")}</h3><p>받침이 있으면 <b class="hl">이, 을</b> <span style="color:#c9d3e6">{z("（ㅇ开头，可以跟收音连起来读）")}</span><br>받침이 없으면 <b class="hl">가, 를</b> <span style="color:#c9d3e6">{z("（ㄱ、ㄹ开头）")}</span></p></div>
<div class="card"><h3>이어서 읽어요 {z("连起来读")}</h3><p style="font-size:30px">책이 [채기]　책을 [채글]　옷이 [오시]　밥을 [바블]</p></div>
<div class="card tint"><h3>⚠️ 모양이 바뀌는 말 {z("4个特别的词")}</h3><p style="font-size:30px">나 → {R("내가")}　저 → {R("제가")}　너 → {R("네가")}　누구 → {R("누가")}</p>{sm("我、我（礼貌）、你、谁。不能说「저가」「누구가」。")}</div></div>''',2,'② 모양',z('怎么选'),1)

P(f'''<h2><em>이/가</em>는 언제 써요?</h2><div class="sub">{z("先记住这3种情况就够了。")}</div><div class="g">
{h3("1. 누가 해요?","谁做这个动作？")}
{two(ex(f"동생{R('이')} 자요.","弟弟（妹妹）在睡觉。"),ex(f"친구{R('가')} 와요.","朋友要来。"))}
{h3("2. 뭐가 어때요?","什么东西怎么样？（形容词）")}
{two(ex(f"날씨{R('가')} 좋아요.","天气很好。"),ex(f"가방{R('이')} 비싸요.","包很贵。"))}
{h3("3. 뭐가 있어요? 뭐가 없어요?","有什么？没有什么？")}
{two(ex(f"시간{R('이')} 있어요.","有时间。"),ex(f"돈{R('이')} 없어요.","没有钱。"))}
<div class="card tint"><h3>💡 중국 학생이 자주 틀려요 {z("最容易错")}</h3>{sm("中文「有钱」的「钱」像宾语，但是韩语的 있어요、없어요 前面要用 이/가。")}<p style="font-size:31px"><span class="x">✕</span> 돈을 있어요　→　<span class="o">○</span> 돈{R("이")} 있어요</p></div></div>''',3,'③ 이/가',z('主语'),0)

V=[("먹다",f"밥{B('을')} 먹어요.","吃饭"),("마시다",f"물{B('을')} 마셔요.","喝水"),("보다",f"영화{B('를')} 봐요.","看电影"),("사다",f"옷{B('을')} 사요.","买衣服"),("배우다",f"한국어{B('를')} 배워요.","学韩语"),("좋아하다",f"고양이{B('를')} 좋아해요.","喜欢猫"),("만나다",f"친구{B('를')} 만나요.","见朋友"),("타다",f"버스{B('를')} 타요.","坐公交车")]
P(f'''<h2><em>을/를</em>은 언제 써요?</h2><div class="sub">{z("在中文动词的后面问「什么？谁？」（吃什么？见谁？），答案就贴 을/를。")}</div><div class="g">
<div class="card ink"><p style="font-size:33px;font-weight:700;line-height:1.6;margin:0">먹어요. → <span class="hl">뭐를</span> 먹어요? → 밥{BY("을")} 먹어요.</p><p style="color:#c9d3e6">{z("吃。→ 吃什么？→ 吃饭。")}</p></div>
<table><tr><th>동사 {z("动词")}</th><th>예문 {z("例句")}</th><th>{z("中文")}</th></tr>'''+''.join(f'<tr><td class="nw" style="font-size:29px">{a}</td><td class="nw" style="font-size:31px;font-weight:700">{b}</td><td>{z(c)}</td></tr>' for a,b,c in V)+f'''</table>
<div class="card tint"><h3>💡 을/를이 필요 없는 동사 {z("这些动词没有宾语")}</h3><p style="font-size:30px">자다 {z("睡觉")}　오다 {z("来")}　울다 {z("哭")}　웃다 {z("笑")}</p><p style="font-size:30px"><b>동생{R("이")} 자요.　친구{R("가")} 와요.</b></p>{sm("「睡什么？」「来什么？」很奇怪，所以不用 을/를。")}</div></div>''',4,'④ 을/를',z('宾语'),2)

M=[(f"커피{R('가')} 좋아요.",f"커피{B('를')} 좋아해요.","我觉得咖啡很好。<br>좋다＝形容词|我喜欢咖啡。<br>좋아하다＝动词"),(f"한국어{R('가')} 어려워요.",f"한국어{B('를')} 배워요.","韩语很难。<br>어렵다＝形容词|学韩语。<br>배우다＝动词"),(f"영화{R('가')} 재미있어요.",f"영화{B('를')} 봐요.","电影很有意思。<br>재미있다＝形容词|看电影。<br>보다＝动词")]
P(f'''<h2>헷갈려요? <em>비교해 보세요</em></h2><div class="sub">{z("形容词 → 이/가。能问「…什么？」的动词，它的对象 → 을/를。")}</div><div class="g">
'''+''.join(f'<div class="card" style="padding:14px 28px 17px"><div style="display:flex;font-size:34px;font-weight:700"><div style="flex:1">{a}{sm(c.split("|")[0])}</div><div style="flex:1">{b}{sm(c.split("|")[1])}</div></div></div>' for a,b,c in M)+f'''
<table><tr><th>틀려요 ✕</th><th>맞아요 ○</th><th>{z("为什么")}</th></tr>
<tr><td>저가 했어요.</td><td><b>{R("제가")} 했어요.</b></td><td>{z("저＋가 → 제가")}</td></tr>
<tr><td>책을 있어요.</td><td><b>책{R("이")} 있어요.</b></td><td>{z("있어요 前面用 이/가")}</td></tr>
<tr><td>옷가 예뻐요.</td><td><b>옷{R("이")} 예뻐요.</b></td><td>{z("「옷」有收音ㅅ")}</td></tr>
<tr><td>저는 친구가 만나요.</td><td><b>저는 친구{B("를")} 만나요.</b></td><td>{z("朋友是我见的人")}</td></tr></table>
<div class="go"><b class="hl">말할 때는</b>　"밥 먹었어요?"처럼 을/를을 자주 빼요.<br><span class="sm" style="font-size:25px">{z("口语里常常省略，但是写作文、考试的时候要写。")}</span></div></div>''',5,'⑤ 비교',z('对比'),4)

def row(L): return '<div style="display:grid;grid-template-columns:1fr 1fr;gap:4px 26px;margin-top:6px">'+''.join(f'<div style="font-size:30px;line-height:1.75;white-space:nowrap">{i}. {x}</div>' for i,x in enumerate(L,1))+'</div>'
G=lambda w,a,b,v:f'{w}( {a} / {b} ) {v}'
P(f'''<h2>연습해요 ① <em>고르기</em></h2><div class="sub">{z("先看收音，再看意思。")}</div><div class="g">
<div class="card"><h3>1단계. {R("이")}일까요, {R("가")}일까요? <span class="sm">{z("只看收音")}</span></h3>{row([w+BL for w in ["학교","선생님","물","의자","한국","언니","사람","비"]])}</div>
<div class="card"><h3>2단계. {B("을")}일까요, {B("를")}일까요? <span class="sm">{z("只看收音")}</span></h3>{row([w+BL for w in ["빵","우유","노래","사진","숙제","음악"]])}</div>
<div class="card tint"><h3>3단계. 맞는 것에 ○ 하세요. <span class="sm">{z("看意思，圈出对的")}</span></h3>{row([G("비","가","를","와요."),G("책","이","을","읽어요."),G("시간","이","을","없어요."),G("영화","가","를","봐요."),G("날씨","가","를","추워요."),G("물","이","을","마셔요."),G("동생","이","을","울어요."),G("김치","가","를","매워요.")])}</div>
<div class="card" style="padding:12px 28px 15px"><p class="sm" style="font-size:25px;line-height:1.6"><span class="nw"><b>비</b> {z("雨")}</span>　<span class="nw"><b>읽다</b> {z("读")}</span>　<span class="nw"><b>춥다</b> {z("冷")}</span>　<span class="nw"><b>맵다</b> {z("辣")}</span>　<span class="nw"><b>울다</b> {z("哭")}</span>　<span class="nw"><b>노래</b> {z("歌")}</span>　<span class="nw"><b>숙제</b> {z("作业")}</span>　<span class="nw"><b>의자</b> {z("椅子")}</span>　<span class="nw"><b>사진</b> {z("照片")}</span></p></div></div>''',6,'⑥ 연습',z('练习'),1)

P(f'''<h2>연습해요 ② <em>쓰기</em></h2><div class="sub">{z("4단계：一句话里两个标签都要用！").replace("4단계：","")}</div><div class="g">
<div class="card"><h3>4단계. 두 칸을 다 채우세요. <span class="sm">{z("两个空都要填")}</span></h3>'''+''.join(f'<p style="font-size:30px;line-height:1.75;margin:0">{i}. {a}{BL} {b}{BL} {c} <span class="sm" style="font-size:24px">{z(t)}</span></p>' for i,(a,b,c,t) in enumerate([("엄마","김밥","만들어요.","妈妈做紫菜包饭"),("친구","음악","들어요.","朋友听音乐"),("선생님","한국어","가르쳐요.","老师教韩语"),("고양이","우유","마셔요.","猫喝牛奶"),("누","제 빵","먹었어요? 😡","谁吃了我的面包？")],1))+f'''</div>
<div class="card tint"><h3>5단계. 틀린 곳을 고치세요. <span class="sm">{z("每句有一个错")}</span></h3>'''+''.join(f'<p style="font-size:30px;line-height:1.75;margin:0">{i}. {a} <span class="sm" style="font-size:24px">{z(t)}</span> → <span class="bl" style="min-width:330px"></span></p>' for i,(a,t) in enumerate([("저가 할게요.","我来做"),("돈을 없어요.","没有钱"),("저는 지하철이 타요.","我坐地铁"),("가방가 커요.","包很大")],1))+f'''</div>
<div class="card"><h3>6단계. 한국어로 쓰세요. <span class="sm">{z("翻译成韩语")}</span></h3>'''+''.join(f'<div style="display:flex;align-items:flex-end;gap:16px;height:56px;font-size:28px"><span class="nw">{i}. {z(a)}</span><span style="flex:1;border-bottom:3px solid #cfc8b8"></span></div>' for i,a in enumerate(["天气很好。","有时间。","朋友喝咖啡。","弟弟看电影。"],1))+'''</div></div>''',7,'⑦ 연습',z('练习'),2)
d.save(OUT+'/s.html')

t=Doc('이/가 · 을/를 쉬운 문법 · 정답',0)
A=lambda h,s:f'<div class="card" style="padding:13px 28px 17px"><h3>{h}</h3><p style="font-size:29px;line-height:1.65">{s}</p></div>'
t.P(f'''<h2>정답 <em>{z("答案")}</em></h2><div class="g">
{A("1단계",f"1 학교{R('가')}　2 선생님{R('이')}　3 물{R('이')}　4 의자{R('가')}<br>5 한국{R('이')}　6 언니{R('가')}　7 사람{R('이')}　8 비{R('가')}")}
{A("2단계",f"1 빵{B('을')}　2 우유{B('를')}　3 노래{B('를')}<br>4 사진{B('을')}　5 숙제{B('를')}　6 음악{B('을')}")}
{A("3단계",f"1 비{R('가')} 와요　2 책{B('을')} 읽어요　3 시간{R('이')} 없어요　4 영화{B('를')} 봐요<br>5 날씨{R('가')} 추워요　6 물{B('을')} 마셔요　7 동생{R('이')} 울어요　8 김치{R('가')} 매워요")}
{A("4단계",f"1 엄마{R('가')} 김밥{B('을')} 만들어요.<br>2 친구{R('가')} 음악{B('을')} 들어요.<br>3 선생님{R('이')} 한국어{B('를')} 가르쳐요.<br>4 고양이{R('가')} 우유{B('를')} 마셔요.<br>5 누{R('가')} 제 빵{B('을')} 먹었어요?")}
{A("5단계",f"1 {R('제가')} 할게요.　2 돈{R('이')} 없어요.<br>3 저는 지하철{B('을')} 타요.　4 가방{R('이')} 커요.")}
{A("6단계",f"1 날씨{R('가')} 좋아요.　2 시간{R('이')} 있어요.<br>3 친구{R('가')} 커피{B('를')} 마셔요.　4 (남)동생{R('이')} 영화{B('를')} 봐요.")}</div>''',0,'정답','먼저 풀고 보세요',5)
t.save(OUT+'/t.html')
