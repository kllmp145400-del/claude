import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'korean_yearend'))
from base import *
OUT = sys.argv[1]
c=lambda k:(lambda s:f'<b style="color:{k}">{s}</b>')
R,B,N=c('#c8372d'),c('#2f5fb3'),c('#1d7a55')
RY,BY,NY=c('#ff9d8f'),c('#9cc4ff'),c('#86e3b4')
sm=lambda s:f'<div class="sm" style="font-size:26px">{z(s)}</div>'
g=lambda s,k=24:f'<span class="sm" style="font-size:{k}px">{z(s)}</span>'
BL='<span class="bl" style="min-width:74px;border-color:#8b8a84"></span>'
def ex(a,b): return f'<div class="card" style="padding:12px 28px 15px"><p style="font-size:33px;font-weight:700;line-height:1.4;margin:0">{a}</p>{sm(b)}</div>'
def two(l,r): return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">{l}{r}</div>'
def h3(a,b): return f'<h3 style="font-size:32px">{a} {g(b,27)}</h3>'
T='은/는 쉬운 문법'
d=Doc(T,7);P=d.P

P(f'''<h2>은/는, <em>무슨 뜻이에요?</em></h2><div class="sub">{z("先告诉别人「我要说谁、说什么」，然后再说明。")}</div><div class="g">
<div style="background:#1d7a55;color:#fff;border-radius:26px;padding:20px 30px 26px;display:flex;align-items:center;gap:34px"><div style="font-size:88px;font-weight:900;white-space:nowrap">은 / 는</div><div><div style="font-size:31px;font-weight:700">이야기의 주제</div><div style="font-size:28px">{z("话题：「说到……」「……呢」")}</div></div></div>
<div class="card ink" style="text-align:center;padding:24px 28px 28px"><p style="font-size:46px;font-weight:900;margin:0">저{NY("는")} 학생이에요.</p><p style="font-size:29px;color:#c9d3e6">{z("我是学生。（说到我呢——是学生。）")}</p></div>
<table><tr><th>주제 {z("说谁、说什么？")}</th><th>설명 {z("怎么样？")}</th><th>{z("中文")}</th></tr>
<tr><td><b>저{N("는")}</b></td><td>중국 사람이에요.</td><td>{z("我是中国人。")}</td></tr>
<tr><td><b>제 취미{N("는")}</b></td><td>요리예요.</td><td>{z("我的爱好是做饭。")}</td></tr>
<tr><td><b>오늘{N("은")}</b></td><td>월요일이에요.</td><td>{z("今天是星期一。")}</td></tr></table>
<div class="card tint"><h3>세 가지를 기억하세요 {z("三个小标签")}</h3><p>{R("이/가")} = 누가? 뭐가? {z("主语")}<br>{B("을/를")} = 누구를? 뭐를? {z("宾语")}<br>{N("은/는")} = 지금 이 이야기를 해요 {z("话题：现在说的是这个")}</p></div></div>''',1,'① 뜻',z('意思'),1)

P(f'''<h2>받침이 있으면 <em>은</em>, 없으면 <em>는</em></h2><div class="sub">{z("方法和 이/가、을/를 一样：看最后一个字有没有收音。")}</div><div class="g">
{two(f'<div class="card" style="text-align:center"><div style="font-size:84px;font-weight:900;line-height:1.2">책{N("은")}</div><p><b>받침이 있어요 ○</b></p>{sm("有收音ㄱ → 은")}</div>',f'<div class="card" style="text-align:center"><div style="font-size:84px;font-weight:900;line-height:1.2">커피{N("는")}</div><p><b>받침이 없어요 ✕</b></p>{sm("没有收音 → 는")}</div>')}
<table><tr><th></th><th>{z("主语")}</th><th>{z("宾语")}</th><th>{z("话题")}</th></tr>
<tr><td class="nw">받침 ○</td><td style="font-size:36px">책{R("이")}</td><td style="font-size:36px">책{B("을")}</td><td style="font-size:36px">책{N("은")}</td></tr>
<tr><td class="nw">받침 ✕</td><td style="font-size:36px">커피{R("가")}</td><td style="font-size:36px">커피{B("를")}</td><td style="font-size:36px">커피{N("는")}</td></tr></table>
<div class="card"><h3>이어서 읽어요 {z("连起来读")}</h3><p style="font-size:30px">책은 [채근]　옷은 [오슨]　밥은 [바븐]　이름은 [이르믄]</p></div>
<div class="card tint"><h3>⚠️ 나, 저, 너 {z("这次不变！")}</h3><p style="font-size:30px">나{N("는")}　저{N("는")}　너{N("는")}　{g("말할 때",25).replace("말할 때","说话时常缩短：")} 난, 전, 넌</p><p style="font-size:30px"><span class="x">✕</span> 제는　→　<span class="o">○</span> 저{N("는")}　{g("제가（我＋가）、제 이름（我的名字）才用「제」",25)}</p></div>
<div class="card ink"><p style="margin:0">누구, 뭐에는 은/는을 안 써요. → 누{RY("가")}, 뭐{RY("가")}</p><p style="color:#c9d3e6">{z("问「谁」「什么」的时候还不知道是谁，所以不能当话题。")}</p></div></div>''',2,'② 모양',z('怎么选'),1)

P(f'''<h2><em>은/는</em>은 언제 써요?</h2><div class="sub">{z("先记住这3种情况就够了。")}</div><div class="g">
{h3("1. 소개해요, 설명해요","介绍、说明")}
{two(ex(f"저{N('는')} 중국 사람이에요.","我是中国人。"),ex(f"제 이름{N('은')} 민수예요.","我的名字是民秀。"))}
{h3("2. 두 개를 비교해요","对比：A……，B……")}
{two(ex(f"커피{N('는')} 좋아해요.","咖啡嘛，喜欢。"),ex(f"술{N('은')} 안 좋아해요.","酒嘛，不喜欢。"))}
{h3("3. 다시 물어봐요","反问：……呢？")}
{two(ex(f"저{N('는')} 학생이에요.","我是学生。"),ex(f"민수 씨{N('는')}요?","民秀你呢？"))}
<div class="card tint"><h3>💡 {z("最好用的一句")} : …은요? …는요?</h3><p style="font-size:30px">선생님{N("은")}요? {g("老师您呢？",26)}　내일{N("은")}요? {g("明天呢？",26)}</p>{sm("对方问完你，加上 은요/는요 就能反问，对话不会冷场。")}</div></div>''',3,'③ 쓰임',z('什么时候用'),1)

P(f'''<h2>은/는에는 <em>숨은 뜻</em>이 있어요</h2><div class="sub">{z("用 은/는 做对比的时候，常常藏着一句「别的就不一样了」。")}</div><div class="g">
<div class="card ink" style="padding:22px 30px 26px"><p style="font-size:36px;font-weight:700;margin:0;line-height:1.6">😊 오늘 예뻐요. <span style="font-size:27px;color:#c9d3e6;font-weight:400">{z("你今天很漂亮。")}</span><br>😡 오늘{NY("은")} 예뻐요. <span style="font-size:27px;color:#c9d3e6;font-weight:400">{z("你今天倒是挺漂亮。")}</span></p><p style="color:#ffd35c;font-size:28px">{z("→ 听的人：那昨天呢？？？")}</p></div>
<table><tr><th>그냥 말해요 {z("普通说法")}</th><th>은/는으로 바꿔요</th><th>{z("藏着的意思")}</th></tr>
<tr><td>날씨{R("가")} 좋아요.</td><td><b>날씨{N("는")} 좋아요.</b></td><td>{z("天气是好，但是……")}</td></tr>
<tr><td>커피{B("를")} 마셔요.</td><td><b>커피{N("는")} 마셔요.</b></td><td>{z("咖啡喝，别的不喝")}</td></tr>
<tr><td>술{B("을")} 안 마셔요.</td><td><b>술{N("은")} 안 마셔요.</b></td><td>{z("酒不喝，别的可以")}</td></tr></table>
<div class="card"><h3>같이 쓰지 않아요 {z("不能叠在一起")}</h3><p style="font-size:30px">은/는이 오면 이/가, 을/를은 <b>없어져요</b>.</p>{sm("은/는 会代替 이/가、을/를。")}
<p style="font-size:31px"><span class="x">✕</span> 커피를는　<span class="x">✕</span> 친구가는<br><span class="o">○</span> 커피{N("는")}　　<span class="o">○</span> 친구{N("는")}</p></div>
<div class="card tint"><p style="margin:0;font-size:29px">하지만 <b>에, 에서</b>는 그대로 있어요: 집에{N("는")}, 학교에서{N("는")}</p>{sm("에、에서 后面可以直接加 는。（在家里呢…… / 在学校呢……）")}</div></div>''',4,'④ 숨은 뜻',z('隐藏的意思'),1)

def cmp(t,s,l,lz,r,rz): return f'<div class="card" style="padding:14px 28px 17px"><h3>{t} {g(s,25)}</h3><div style="display:flex;gap:20px;font-size:31px;font-weight:700"><div style="flex:1">{l}{sm(lz)}</div><div style="flex:1">{r}{sm(rz)}</div></div></div>'
P(f'''<h2>이/가예요, <em>은/는</em>이에요?</h2><div class="sub">{z("最难的地方！先记住这3点。")}</div><div class="g">
{cmp("처음 나와요 → 다시 말해요","第一次出现 → 再说一次",f"고양이{R('가')} 있어요.","有一只猫。（新信息）",f"고양이{N('는')} 귀여워요.","那只猫很可爱。（已经知道）")}
{cmp("누가? 의 답 / 소개","回答「谁？」/ 自我介绍",f"{R('제가')} 학생이에요.","（谁是学生？）我是学生。",f"저{N('는')} 학생이에요.","（介绍自己）我是学生。")}
<div class="card ink"><h3>한 문장에 같이 써요 {z("一句话里一起用")}</h3><p style="font-size:33px;font-weight:700;line-height:1.55">저{NY("는")} 시간{RY("이")} 없어요. <span style="font-size:26px;color:#c9d3e6;font-weight:400">{z("我没有时间。")}</span><br>저{NY("는")} 커피{BY("를")} 좋아해요. <span style="font-size:26px;color:#c9d3e6;font-weight:400">{z("我喜欢咖啡。")}</span></p><p style="color:#c9d3e6">{z("先说话题（은/는），后面再放 이/가 或 을/를。")}</p></div>
<table><tr><th>틀려요 ✕</th><th>맞아요 ○</th><th>{z("为什么")}</th></tr>
<tr><td>제는 학생이에요.</td><td><b>저{N("는")} 학생이에요.</b></td><td>{z("저＋는 → 저는")}</td></tr>
<tr><td>누구는 왔어요?</td><td><b>누{R("가")} 왔어요?</b></td><td>{z("问「谁」用 누가")}</td></tr>
<tr><td>이름는 뭐예요?</td><td><b>이름{N("은")} 뭐예요?</b></td><td>{z("「름」有收音ㅁ")}</td></tr></table></div>''',5,'⑤ 비교',z('对比'),4)

def row(L): return '<div style="display:grid;grid-template-columns:1fr 1fr;gap:4px 26px;margin-top:6px">'+''.join(f'<div style="font-size:30px;line-height:1.7;white-space:nowrap">{i}. {x}</div>' for i,x in enumerate(L,1))+'</div>'
def lines(L,k=1.7): return ''.join(f'<p style="font-size:29px;line-height:{k};margin:0">{i}. {a} {g(t)}</p>' for i,(a,t) in enumerate(L,1))
voc=[("언니","姐姐"),("형","哥哥"),("키","个子"),("크다","大、高"),("작다","小、矮"),("여름","夏天"),("겨울","冬天"),("덥다","热"),("춥다","冷"),("싫다","讨厌"),("취미","爱好")]
P(f'''<h2>연습해요 ① <em>고르기</em></h2><div class="sub">{z("先看收音，再看意思。")}</div><div class="g">
<div class="card"><h3>1단계. {N("은")}일까요, {N("는")}일까요? {g("只看收音")}</h3>{row([w+BL for w in ["저","이름","오늘","언니","취미","한국","선생님","날씨"]])}</div>
<div class="card"><h3>2단계. 비교해서 말해요. {g("填 은 或 는")}</h3>{lines([(f"형{BL} 키가 커요. 저{BL} 키가 작아요.","哥哥高，我矮"),(f"여름{BL} 더워요. 겨울{BL} 추워요.","夏天热，冬天冷"),(f"커피{BL} 좋아요. 술{BL} 싫어요.","咖啡喜欢，酒讨厌")])}</div>
<div class="card tint"><h3>3단계. 더 자연스러운 것에 ○ 하세요. {g("圈出更自然的")}</h3>{lines([("저( 는 / 가 ) 학생이에요.","我是学生"),("누( 는 / 가 ) 왔어요?","谁来了？"),("저는 학생이에요. 선생님( 은요 / 이요 )?","老师您呢？"),("가: 누가 했어요?　나: 제( 는 / 가 ) 했어요.","是我做的"),("봄은 따뜻해요. 여름( 은 / 이 ) 더워요.","春天暖和，夏天热"),("뭐( 는 / 가 ) 맛있어요?","什么好吃？")])}</div>
<div class="card" style="padding:12px 28px 15px"><p class="sm" style="font-size:25px;line-height:1.6">'''+'　'.join(f'<span class="nw"><b>{a}</b> {z(b)}</span>' for a,b in voc)+'''</p></div></div>''',6,'⑥ 연습',z('练习'),1)

def wl(L): return ''.join(f'<div style="display:flex;align-items:flex-end;gap:16px;height:54px;font-size:28px"><span class="nw">{i}. {z(a)}</span><span style="flex:1;border-bottom:3px solid #cfc8b8"></span></div>' for i,a in enumerate(L,1))
P(f'''<h2>연습해요 ② <em>쓰기</em></h2><div class="sub">{z("三个小标签一起用！")}</div><div class="g">
<div class="card"><h3>4단계. 두 칸을 다 채우세요.</h3>{sm("第1个空填 은/는，第2个空填 이/가 或 을/를。")}{lines([(f"저{BL} 커피{BL} 좋아해요.","我喜欢咖啡"),(f"저{BL} 시간{BL} 없어요.","我没有时间"),(f"오늘{BL} 날씨{BL} 좋아요.","今天天气很好"),(f"동생{BL} 빵{BL} 먹어요.","弟弟吃面包"),(f"제 친구{BL} 눈{BL} 커요.","我朋友眼睛很大")])}</div>
<div class="card"><h3>5단계. 틀린 곳을 고치세요. {g("每句有一个错")}</h3>'''+''.join(f'<p style="font-size:29px;line-height:1.7;margin:0">{i}. {a} {g(t)} → <span class="bl" style="min-width:310px"></span></p>' for i,(a,t) in enumerate([("제는 학생이에요.","我是学生"),("이름는 민수예요.","名字是民秀"),("누구는 왔어요?","谁来了？"),("커피를는 안 마셔요.","咖啡我不喝")],1))+f'''</div>
<div class="card"><h3>6단계. 한국어로 쓰세요. {g("翻译成韩语")}</h3>{wl(["我是中国人。","老师您呢？","今天没有时间。","咖啡喜欢，酒不喜欢。"])}</div>
<div class="card tint"><h3>7단계. 나를 소개해요! 🙋 {g("介绍自己，大声说3遍")}</h3><p style="font-size:30px;line-height:1.75;margin:0">저{BL} <span class="bl" style="min-width:200px"></span> 사람이에요. 제 취미{BL} <span class="bl" style="min-width:200px"></span>.</p></div></div>''',7,'⑦ 연습',z('练习'),1)
d.save(OUT+'/s.html')

t=Doc(T+' · 정답',0)
A=lambda h,s:f'<div class="card" style="padding:12px 28px 15px"><h3>{h}</h3><p style="font-size:28px;line-height:1.6">{s}</p></div>'
t.P(f'''<h2>정답 <em>{z("答案")}</em></h2><div class="g">
{A("1단계",f"1 저{N('는')}　2 이름{N('은')}　3 오늘{N('은')}　4 언니{N('는')}<br>5 취미{N('는')}　6 한국{N('은')}　7 선생님{N('은')}　8 날씨{N('는')}")}
{A("2단계",f"1 형{N('은')} 키가 커요. 저{N('는')} 키가 작아요.<br>2 여름{N('은')} 더워요. 겨울{N('은')} 추워요.<br>3 커피{N('는')} 좋아요. 술{N('은')} 싫어요.")}
{A("3단계",f"1 저{N('는')}　2 누{R('가')}　3 선생님{N('은')}요?　4 {R('제가')}　5 여름{N('은')}　6 뭐{R('가')}")}
{A("4단계",f"1 저{N('는')} 커피{B('를')} 좋아해요.　2 저{N('는')} 시간{R('이')} 없어요.<br>3 오늘{N('은')} 날씨{R('가')} 좋아요.　4 동생{N('은')} 빵{B('을')} 먹어요.<br>5 제 친구{N('는')} 눈{R('이')} 커요.")}
{A("5단계",f"1 저{N('는')} 학생이에요.　2 이름{N('은')} 민수예요.<br>3 누{R('가')} 왔어요?　4 커피{N('는')} 안 마셔요.")}
{A("6단계",f"1 저{N('는')} 중국 사람이에요.　2 선생님{N('은')}요?<br>3 오늘{N('은')} 시간{R('이')} 없어요.<br>4 커피{N('는')} 좋아해요. 술{N('은')} 안 좋아해요. (좋아요 / 싫어요도 맞아요)")}
{A("7단계 (예시)",f"저{N('는')} 중국 사람이에요. 제 취미{N('는')} 요리예요.")}</div>''',0,'정답','먼저 풀고 보세요',5)
t.save(OUT+'/t.html')
