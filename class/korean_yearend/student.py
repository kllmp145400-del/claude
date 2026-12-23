from base import *
d=Doc('한국의 연말과 새해 · 학생용',9);P=d.P
clock=lambda city,zh,day,t,c:f'<div style="flex:1;background:{c};border-radius:30px;padding:24px 30px 28px"><div style="font-size:31px;font-weight:700">{city} <span class="z" style="opacity:.75">{zh}</span></div><div style="font-size:112px;font-weight:900;line-height:1.1;letter-spacing:-3px;font-variant-numeric:tabular-nums">{t}</div><div style="font-size:33px;font-weight:700">{day}</div></div>'
P(f'''<div style="margin-top:10px;font-size:33px;font-weight:700;color:#ffd25e">주제 수업 · 중급 · 60분 · 문화 + 심리학</div>
<h1 style="font-size:126px;font-weight:900;line-height:1.1;margin-top:12px;letter-spacing:-5px">한국의<br>연말과 새해</h1>
<div style="font-size:42px;font-weight:700;margin-top:12px">그리고 그 속의 심리학 🧠</div><div class="z" style="font-size:31px;font-weight:500;margin-top:4px;color:#c9d3e6">韩国人怎么过年末和新年？背后有什么心理学？</div>
<div style="margin-top:34px;font-size:40px;font-weight:900;line-height:1.4">내년에 한국과 중국은 설날이 달라요.<br><span style="color:#ffd25e">딱 4분 때문에요.</span></div>
<div class="z" style="font-size:28px;color:#c9d3e6;margin-top:4px">明年韩国和中国的春节不在同一天，就因为4分钟。</div>
<div style="display:flex;gap:22px;margin-top:26px">{clock("베이징","北京","2027년 2월 6일 밤","23:56","#c8372d")}{clock("서울","首尔","2027년 2월 7일 새벽","00:56","#2f5fb3")}</div>
<div style="margin-top:auto;margin-bottom:22px;background:#22314f;border-radius:26px;padding:22px 30px 26px"><div style="font-size:28px;font-weight:900;color:#ffd25e">오늘 수업이 끝나면</div><div style="font-size:29px;line-height:1.62;margin-top:4px">· <b>-느라고</b>로 핑계를, <b>-기로 했어요</b>로 결심을 말할 수 있어요.<br>· 설날이 왜 다른지 한국어로 설명할 수 있어요.<br>· 작심삼일과 연말 외로움을 심리학으로 말할 수 있어요.<br>· 한국 친구와 송년회 약속을 잡을 수 있어요.</div></div>''',dk=True)

q=[("12월 25일에 학교도 회사도 쉬어요.","12月25日学校和公司都放假。"),("세뱃돈을 하얀 봉투에 넣어 줘도 괜찮아요.","压岁钱放在白色信封里也没关系。"),("새해 명절에 만두를 먹어요.","过年的时候吃饺子。"),("크리스마스이브에 사과를 선물해요.","平安夜送苹果。"),("\"언제 밥 한번 먹자!\" 하고 안 만나요.","说「改天一起吃饭」，然后没有然后了。"),("새해 결심이 3일밖에 안 가요.","新年计划只坚持了三天。")]
P('''<h2>어느 나라 <em>이야기</em>일까요?</h2><div class="sub">한국, 중국 대륙, 둘 다 중에서 고르고 <b>이유도 한 문장</b>으로 말해 보세요.</div><div class="g">'''+''.join(f'''<div class="card" style="display:flex;align-items:center;gap:22px"><div style="font-size:44px;font-weight:900;color:var(--c);width:36px">{i}</div><div style="flex:1"><h3>{a}</h3><div class="sm">{z(b)}</div></div><div class="nw" style="font-size:29px;font-weight:700;color:#8b8a84">🇰🇷　🇨🇳　둘 다</div></div>''' for i,(a,b) in enumerate(q,1))+f'''<div class="card tint"><h3>이렇게 말해요</h3><p>"이건 <b class="hl">한국</b> 이야기인 것 같아요. 왜냐하면 <span class="bl" style="min-width:120px"></span><b>기 때문이에요</b>."<br><span class="sm">{z("这个好像是韩国的，因为……")}</span></p></div></div>''',1,'① 워밍업','5분',0)

W=[("연말","年末","niánmò","year-end","<b>연말</b>이라서 모임이 많아요."),
("공휴일","法定节假日","fǎdìng jiéjiàrì","public holiday","크리스마스는 한국에서 <b>공휴일</b>이에요."),
("연휴","连休","liánxiū","long weekend","이번 <b>연휴</b>에는 집에서 쉴 거예요."),
("송년회","年末聚会","niánmò jùhuì","year-end party","어제 회사 <b>송년회</b>가 있었어요."),
("건배하다","干杯","gānbēi","to toast","다 같이 <b>건배합시다</b>!"),
("약속을 잡다","约时间","yuē shíjiān","to make plans","친구하고 저녁 <b>약속을 잡았어요</b>."),
("(예약이) 꽉 차다","订满了","dìngmǎn le","fully booked","이브에는 식당 <b>예약이 꽉 차요</b>."),
("외롭다","孤单","gūdān","lonely","혼자 있어도 <b>외롭지</b> 않아요."),
("연말정산","年末个税结算","niánmò gèshuì jiésuàn","tax settlement","<b>연말정산</b>을 했어요.")]
W2=[("종을 치다","敲钟","qiāo zhōng","to ring a bell","밤 12시에 <b>종을 쳐요</b>."),
("해돋이","日出","rìchū","sunrise","바다에 가서 <b>해돋이</b>를 봤어요."),
("소원을 빌다","许愿","xǔyuàn","to make a wish","해를 보면서 <b>소원을 빌었어요</b>."),
("음력 ↔ 양력","农历 ↔ 公历","nónglì ↔ gōnglì","lunar ↔ solar","설날은 <b>음력</b> 1월 1일이에요."),
("떡국","年糕汤","niángāo tāng","rice cake soup","설날에는 <b>떡국</b>을 먹어요."),
("나이를 먹다","长一岁","zhǎng yí suì","to get older","또 한 살 <b>나이를 먹었어요</b>."),
("세뱃돈","压岁钱","yāsuìqián","New Year's money","할머니께 <b>세뱃돈</b>을 받았어요."),
("결심하다","下决心","xià juéxīn","to resolve","매일 운동하겠다고 <b>결심했어요</b>."),
("작심삼일","三分钟热度","sān fēnzhōng rèdù","giving up quickly","이번에도 <b>작심삼일</b>이었어요.")]
tb=lambda W,n:'<table><tr><th>한국어</th><th>'+z("中文 · 拼音")+'</th><th>예문</th></tr>'+''.join(f'<tr><td class="nw" style="font-size:30px">{a}</td><td><b style="font-size:28px">{z(b)}</b><div class="sm nw">{c} · {e}</div></td><td>{x}</td></tr>' for a,b,c,e,x in W)+'</table>'
P(f'''<h2>핵심 단어 ① <em>연말</em></h2><div class="sub">한국어 → 뜻 → 예문. 예문은 <b>두 번씩</b> 따라 읽어요.</div><div class="g">{tb(W,0)}
<div class="go"><b class="hl">💰 금융 수업 복습</b>　한국 직장인들은 연말정산으로 돌려받는 돈을 "<b>13월의 월급</b>"이라고 불러요. 1년은 12월까지 있는데, 왜 13월일까요?</div></div>''',2,'② 단어','10분',1)
P(f'''<h2>핵심 단어 ② <em>새해</em></h2><div class="sub">다 읽으면 책을 덮고, 선생님이 말하는 중국어를 한국어로 바꿔 보세요.</div><div class="g">{tb(W2,0)}
<div class="go"><b class="hl">😂 작심삼일</b> = 作心三日. 마음먹은 것이 <b>3일</b>밖에 안 가요. 중국어로는 {z("三分钟热度")}, 3분! 한국 사람이 조금 더 오래 참네요.</div></div>''',2,'② 단어','10분',1)

pr=[("설날","설랄","ㄴ在ㄹ后面，变成ㄹ"),("작년","장년","ㄱ在ㄴ前面，变成ㅇ"),("첫눈","천눈","ㅅ收音在ㄴ前面，变成ㄴ"),("십이월","시비월","收音连到后面的ㅇ"),("많이","마니","ㅎ不发音，ㄴ连过去"),("떡국","떡꾹","ㄱ收音后面的ㄱ变紧音"),("받으세요","바드세요","收音ㄷ连到后面")]
P(f'''<h2>쓰는 것과 <em>소리</em>가 달라요</h2><div class="sub">연말에 제일 많이 쓰는 말들인데, 글자 그대로 읽으면 어색해요.</div><div class="g">
<table><tr><th>글자</th><th>진짜 소리</th><th>{z("为什么")}</th></tr>'''+''.join(f'<tr><td style="font-size:33px">{a}</td><td style="font-size:33px;font-weight:900;color:var(--c)">[{b}]</td><td>{z(c)}</td></tr>' for a,b,c in pr)+f'''</table>
<div class="card ink"><h3>한 번에 읽기 도전 🔥</h3><p style="font-size:36px;font-weight:900;line-height:1.5">새해 복 많이 받으세요!</p><p style="font-size:33px;color:#ffd25e;font-weight:700">[새해 봉 마니 바드세요]</p><p class="sm" style="color:#c9d3e6">{z("「복」的ㄱ遇到后面的ㅁ，也变成ㅇ。")}</p></div>
<div class="go"><b class="hl">받아쓰기</b>　선생님이 읽는 문장을 써 보세요. 소리가 아니라 <b>글자</b>로!<br>1. <span class="bl" style="min-width:700px"></span><br>2. <span class="bl" style="min-width:700px"></span></div></div>''',2,'② 발음','단어 시간에 같이',1)

P(f'''<h2>읽기 ① <em>크리스마스</em></h2><div class="sub">한 문단씩 소리 내어 읽고, <b class="hl">색깔 단어</b>의 뜻을 말해 보세요.</div><div class="g">
<div class="card read"><p>한국에서 크리스마스는 <u>공휴일</u>이에요. 올해는 12월 25일이 금요일이라서 사흘 동안 쉴 수 있어요. 가족과 보내는 사람도 있지만, 연인이나 친구와 보내는 사람도 많아요. 그래서 크리스마스이브 저녁에는 인기 있는 식당마다 <u>예약이 꽉 차요</u>.</p>
<p>요즘은 케이크도 화제예요. 올해 서울의 한 호텔에서는 <u>60만 원짜리</u> 케이크가 나왔어요. 그런데 마트에 가면 만 원대 케이크도 있어요. 비싼 차나 집은 못 사지만, 특별한 날에 작은 사치는 하고 싶은 마음을 "<u>스몰 럭셔리</u>"라고 해요.</p>
<p>혼자 보내는 사람들은 이런 농담을 해요. "올해도 <u>케빈</u>이랑 보내요." 케빈은 영화 〈나 홀로 집에〉의 주인공이에요. 크리스마스 때마다 텔레비전에 자주 나와서 이런 농담이 생겼어요.</p></div>
<div class="card" style="padding:12px 28px 15px"><p class="sm" style="line-height:1.7"><b>사흘</b> {z("三天（不是四天！）")}　<b>연인</b> {z("恋人")}　<b>화제</b> {z("热门话题")}　<b>-짜리</b> {z("价值…的")}<br><b>사치</b> {z("奢侈")}　<b>농담</b> {z("玩笑")}　<b>주인공</b> {z("主角")}　<b>〈나 홀로 집에〉</b> {z("《小鬼当家》")}</p></div>
<div class="card tint"><h3>이해 확인</h3><p>1. 올해 크리스마스 연휴는 며칠이에요? 왜요?<br>2. "스몰 럭셔리"를 자기 말로 설명해 보세요.<br>3. "올해도 케빈이랑 보내요."는 무슨 뜻이에요?</p></div></div>''',3,'③ 읽기','10분 중 5분',2)

P(f'''<h2>읽기 ② <em>송년회부터 떡국까지</em></h2><div class="sub">숫자가 나오면 크게 읽으세요. <b>33번</b>은 "서른세 번"이에요.</div><div class="g">
<div class="card read"><p>12월이 되면 "올해 가기 전에 한번 보자!"라는 말을 많이 해요. 한 해를 보내면서 모이는 것이 <u>송년회</u>예요. 송년회에서는 <u>건배</u>하면서 짧은 말을 해요. 유명한 말 중 하나가 "<u>청바지!</u>"예요. "<b>청</b>춘은 <b>바</b>로 <b>지</b>금부터"를 줄인 말이에요.</p>
<p>12월 31일 밤에는 서울 <u>보신각</u>에 사람들이 모여요. 밤 12시에 새해가 되면 <u>종을 33번</u> 쳐요. 조선 시대에는 새벽에 종을 33번 치고 성문을 열었는데, 거기에서 온 숫자라고 해요. 1월 1일 새벽에는 바다나 산에서 <u>해돋이</u>를 보면서 소원을 빌어요.</p>
<p>설날에는 <u>떡국</u>을 먹어요. 떡국을 먹으면 한 살 더 먹는다고 해요. 그래서 "떡국 몇 그릇 먹었어요?"는 <u>나이</u>를 묻는 농담이에요.</p></div>
<div class="card" style="padding:12px 28px 15px"><p class="sm" style="line-height:1.7"><b>청바지</b> {z("牛仔裤")}　<b>청춘</b> {z("青春")}　<b>줄이다</b> {z("缩短")}　<b>조선 시대</b> {z("朝鲜王朝时期")}<br><b>성문</b> {z("城门")}　<b>새벽</b> {z("凌晨")}　<b>그릇</b> {z("碗")}</p></div>
<div class="card tint"><h3>이해 확인</h3><p>4. "청바지!"는 무슨 말을 줄인 거예요?<br>5. 왜 종을 33번 쳐요?<br>6. "저는 떡국 스물여섯 그릇 먹었어요."는 무슨 뜻이에요?</p></div>
<div class="go"><b class="hl">🎂 나이 이야기</b>　옛날 방식으로는 12월 31일에 태어난 아기가 다음 날 바로 <b>2살</b>이 됐어요. 그래서 헷갈렸지요. 2023년 6월부터는 법으로 <b>만 나이</b>({z("周岁")})를 써요.</div></div>''',3,'③ 읽기','10분 중 5분',2)

P(f'''<h2>문법 ① <em>-느라고</em></h2><div class="sub">{z("忙着做A，结果B没做成 / 出了问题。常常是「解释」和「找借口」😂")}</div><div class="g">
<div class="card ink"><p style="font-size:33px;font-weight:900;line-height:1.55;margin:0"><span class="hl">송년회에 다니느라고</span> 돈을 다 썼어요.</p><p style="color:#c9d3e6;margin:0">{z("光顾着参加年末聚会，钱都花光了。")}</p><p style="font-size:33px;font-weight:900;line-height:1.55;margin-top:8px"><span class="hl">해돋이를 보느라고</span> 한숨도 못 잤어요.</p><p style="color:#c9d3e6;margin:0">{z("为了看日出，一点都没睡。")}</p></div>
<table><tr><th>{z("3个规则")}</th><th>틀린 문장 ✕</th><th>맞는 문장 ○</th></tr>
<tr><td>{z("前后是同一个人")}</td><td>친구가 자느라고 제가 못 들었어요.</td><td><b>제가</b> 자느라고 못 들었어요.</td></tr>
<tr><td>{z("必须是自己做的动作")}</td><td>비가 오느라고 늦었어요.</td><td>비가 <b>와서</b> 늦었어요.</td></tr>
<tr><td>{z("前面不加过去时")}</td><td>놀<b>았</b>느라고 숙제를 못 했어요.</td><td><b>노느라고</b> 숙제를 못 했어요.</td></tr></table>
<div class="card tint"><h3>변명 왕 대회 🏆 <span class="sm">-느라고로 핑계({z("借口")})를 대세요</span></h3><p>1. 왜 어제 전화 안 받았어요?<br>　→ <span class="bl" style="min-width:380px"></span>느라고 <span class="bl" style="min-width:250px"></span><br>2. 왜 숙제를 안 했어요?<br>　→ <span class="bl" style="min-width:380px"></span>느라고 <span class="bl" style="min-width:250px"></span><br>3. 왜 월급이 벌써 없어요?<br>　→ <span class="bl" style="min-width:380px"></span>느라고 <span class="bl" style="min-width:250px"></span></p></div>
<div class="go"><b class="hl">만들기</b>　동사에서 "다"를 빼고 +느라고　자다 → <b>자느라고</b>　먹다 → <b>먹느라고</b><br>놀다 → <b>노느라고</b> <span class="sm">{z("（ㄹ收音要去掉）")}</span></div></div>''',4,'④ 문법','9분 중 5분',3)

P(f'''<h2>문법 ② <em>-기로 했어요</em></h2><div class="sub">{z("已经决定了 / 和别人约好了")}</div><div class="g">
<div class="card ink"><p style="font-size:33px;font-weight:900;line-height:1.55;margin:0">새해부터 매일 <span class="hl">운동하기로 했어요</span>.</p><p style="color:#c9d3e6;margin:0">{z("我决定从新年开始每天运动。（自己决定）")}</p><p style="font-size:33px;font-weight:900;line-height:1.55;margin-top:8px">친구하고 해돋이를 <span class="hl">보기로 했어요</span>.</p><p style="color:#c9d3e6;margin:0">{z("我跟朋友约好了一起看日出。（两个人约好）")}</p><p style="font-size:33px;font-weight:900;line-height:1.55;margin-top:8px">밤에 야식을 <span class="hl">안 먹기로 했어요</span>.</p><p style="color:#c9d3e6;margin:0">{z("我决定晚上不吃夜宵了。（决定不做）")}</p></div>
<table><tr><th>말</th><th>마음</th><th>{z("中文")}</th></tr><tr><td>운동하고 싶어요</td><td>생각만 있어요 💭</td><td>{z("想")}</td></tr><tr><td>운동하려고 해요</td><td>계획이 있어요 📝</td><td>{z("打算")}</td></tr><tr><td>운동하기로 했어요</td><td>이미 정했어요 ✅</td><td>{z("决定了 / 约好了")}</td></tr></table>
<div class="card tint"><h3>바꿔 보세요</h3><p>1. 새해부터 / 한국어로 일기를 쓰다 → <span class="bl" style="min-width:320px"></span><br>2. 동생 / 떡국을 만들다 → <span class="bl" style="min-width:440px"></span><br>3. 새해부터 / 커피를 줄이다 → <span class="bl" style="min-width:400px"></span></p></div>
<div class="go"><b class="hl">두 문법을 한 문장에!</b><br>"밤마다 드라마를 보<b>느라고</b> 늦게 자서, 새해부터 일찍 자<b>기로 했어요</b>."</div></div>''',4,'④ 문법','9분 중 4분',3)

P(f'''<h2><em>4분</em>의 비밀</h2><div class="sub">2027년 설날: 중국은 2월 6일(토), 한국은 2월 7일(일). 왜 다를까요?</div><div class="g">
<div class="card" style="padding:22px 28px 24px"><h3>🌑 같은 순간, 다른 날짜</h3>
<div style="display:flex;gap:18px;margin-top:12px"><div style="flex:1;background:#c8372d;color:#fff;border-radius:20px;padding:14px 22px 18px"><b style="font-size:27px">베이징 시간</b><div style="font-size:60px;font-weight:900;line-height:1.15">23:56</div><div style="font-size:27px">아직 <b>2월 6일</b></div></div><div style="flex:1;background:#2f5fb3;color:#fff;border-radius:20px;padding:14px 22px 18px"><b style="font-size:27px">서울 시간</b><div style="font-size:60px;font-weight:900;line-height:1.15">00:56</div><div style="font-size:27px">벌써 <b>2월 7일</b></div></div></div></div>
<div class="card read"><p>음력에서는 달이 안 보이는 순간({z("朔")})이 있는 날이 <u>그 달의 1일</u>이에요. 2027년 음력 1월의 그 순간은 베이징 시간으로 2월 6일 밤 11시 56분이에요. 그래서 중국은 2월 6일이 설날이에요.</p><p>그런데 서울은 베이징보다 <u>한 시간 빨라요</u>. 같은 순간이 서울에서는 2월 7일 0시 56분이에요. 그래서 한국은 2월 7일이 설날이에요. 그 순간이 <u>4분만 늦었으면</u> 두 나라의 설날은 같은 날이었을 거예요.</p></div>
<div class="card tint"><h3>선생님이 되어 보세요 👩‍🏫</h3><p>네 단어를 모두 써서 친구에게 설명해 보세요.<br><span class="s">음력</span>　<span class="s">한 시간</span>　<span class="s">4분</span>　<span class="s">그래서</span></p><p>"음력에서는 달이 안 보이는 순간이 있는 날이 1일이에요. 그런데…"</p></div>
<div class="go"><b class="hl">생각해 보기</b>　새벽 0시 30분에 서울에서 베이징에 있는 친구에게 전화하면, 두 사람은 같은 날에 있어요?</div></div>''',5,'⑤ 문화','5분',4)

def psy(e,q,body,name,zh,ex): return f'''<div class="card" style="padding:16px 28px 18px"><h3>{e} {q}</h3><p style="font-size:28px;line-height:1.6">{body}</p><p><span class="s" style="font-weight:900">{name}</span> {z(zh)} <span class="sm">{ex}</span></p></div>'''
P(f'''<h2>읽기 ③ <em>연말의 심리학</em></h2><div class="sub">질문만 먼저 보고 <b>자기 생각</b>을 말한 다음, 아래 글을 읽어 보세요.</div><div class="g">
{psy("📅","왜 꼭 1월 1일에 결심할까요?","사람들은 새해, 생일, 월요일처럼 <b>새로 시작하는 날</b>에 결심을 많이 해요. 지난날의 나와 헤어지고 새 사람이 된 것 같은 느낌이 들기 때문이에요.","새 출발 효과","新起点效应","fresh start effect")}
{psy("🎄","왜 크리스마스에 혼자 있으면 더 외로울까요?","평소에는 혼자도 괜찮아요. 그런데 그날 SNS(<span class='z'>朋友圈</span>)를 보면 나만 빼고 다 행복해 보여요. 남하고 나를 <b>비교하기</b> 때문이에요. 하지만 사람들은 보통 제일 좋은 사진만 올려요.","사회 비교","社会比较","social comparison")}
{psy("💪","작심삼일, 어떻게 이길까요?","\"운동을 열심히 할 거예요\"보다 \"저녁을 먹으면 공원에서 20분 걸을 거예요\"가 더 지키기 쉬워요. <b>언제, 어디서, 무엇을</b> 할지 정했기 때문이에요.","실행 의도","执行意图","implementation intention")}
<div class="card" style="padding:11px 28px 14px"><p class="sm" style="line-height:1.6"><b>지난날</b> {z("过去")}　<b>느낌이 들다</b> {z("有……的感觉")}　<b>나만 빼고</b> {z("除了我")}　<b>지키다</b> {z("遵守、坚持")}</p></div>
<div class="card tint"><h3>결심을 고쳐 주세요 🔧</h3><p>"한국어를 열심히 공부하기로 했어요." → 언제? 어디서? 무엇을?<br>→ "<span class="bl" style="min-width:160px"></span>(으)면 <span class="bl" style="min-width:160px"></span>에서 <span class="bl" style="min-width:160px"></span>기로 했어요."</p></div></div>''',6,'⑥ 심리학','9분 중 5분',4)

T4=[("12월 31일 밤, 뭐 하고 싶어요?","친구들하고 다 같이 카운트다운!","이불 속에서 드라마 보기","내년 계획표 만들기"),
("약속이 갑자기 취소됐어요.","다른 친구한테 바로 전화해요.","사실 조금 기뻐요.","그 시간에 할 일을 다시 정해요."),
("60만 원이 생겼어요!","친구들한테 한턱내요.","좋은 이불하고 맛있는 걸 사요.","저축하거나 투자해요."),
("새해 결심은요?","새 친구를 많이 사귀기로 했어요.","무리하지 않기로 했어요.","매일 30분 공부하기로 했어요.")]
P(f'''<h2>나는 어떤 <em>연말 타입</em>?</h2><div class="sub">재미로 하는 테스트예요. 고른 답을 <b>소리 내어</b> 말하고, 이유도 말해 보세요.</div><div class="g">'''+''.join(f'''<div class="card" style="padding:13px 28px 15px"><h3>{i}. {a}</h3><p style="line-height:1.55"><b class="hl">A</b>　{b}<br><b class="hl">B</b>　{c}<br><b class="hl">C</b>　{e}</p></div>''' for i,(a,b,c,e) in enumerate(T4,1))+f'''
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px">'''+''.join(f'''<div style="background:{k};color:#fff;border-radius:22px;padding:14px 20px 18px"><div style="font-size:23px;font-weight:700;opacity:.85">{l}가 많으면</div><div style="font-size:32px;font-weight:900">{n}</div><div style="font-size:25px">{z(zh)}</div><div style="font-size:24px;line-height:1.45;margin-top:6px">{t}</div></div>''' for l,n,zh,t,k in [("A","🎉 인싸형","社牛","사람을 만나면 힘이 나요. 1월 카드값 조심!","#c8372d"),("B","🛋️ 집콕형","宅家派","혼자 쉬면 힘이 나요. 배달 음식 조심!","#1d6b57"),("C","📝 계획형","计划控","정해 놓으면 마음이 편해요. 계획만 세우는 것 조심!","#2f5fb3")])+f'''</div>
<div class="go"><b class="hl">말하기</b>　"저는 <span class="bl" style="min-width:100px"></span>형이 나왔어요. 저하고 (잘 맞는 / 안 맞는) 것 같아요. 왜냐하면…"<br><span class="sm"><b>한턱내다</b> {z("请客")}　<b>무리하다</b> {z("勉强自己")}　<b>인싸</b> {z("社交达人（insider）")}　<b>카드값</b> {z("信用卡账单")}</span></div></div>''',6,'⑥ 심리 테스트','9분 중 4분',4)

P(f'''<h2>역할극 <em>약속 잡기</em></h2><div class="sub">① 같이 읽기 → ② 역할 바꾸기 → ③ <span class="s">노란 부분</span>을 자기 이야기로 바꾸기</div><div class="g">
<div style="display:flex;flex-direction:column;gap:12px">
<div class="a">올해 가기 전에 얼굴 한번 봐야지!</div>
<div class="b">좋지! 근데 이번 주는 <span class="s">송년회 다니느라고</span> 정신이 없어.</div>
<div class="a">그럼 <span class="s">31일</span>은 어때?</div>
<div class="b">그날은 <span class="s">가족하고 해돋이 보러 가기로</span> 했어.</div>
<div class="a">바쁘네! 그럼 <span class="s">30일 저녁</span>은? 식당은 내가 예약할게.</div>
<div class="b">요즘 예약이 꽉 찼을 텐데 괜찮을까?</div>
<div class="a">안 되면 우리 집에서 <span class="s">치킨</span> 시켜 먹자.</div>
<div class="b">그게 더 좋다! 그날 봐!</div></div>
<div class="card" style="padding:12px 28px 15px"><p class="sm" style="line-height:1.7"><b>얼굴 보다</b> {z("见个面")}　<b>근데</b> {z("但是（口语）")}　<b>정신이 없다</b> {z("忙得晕头转向")}　<b><span class="nw">-(으)ㄹ 텐데</span></b> {z("应该会……吧")}　<b>시켜 먹다</b> {z("点外卖吃")}</p></div>
<div class="card tint"><h3>진짜 약속일까요, 인사일까요? 🤔</h3><p>A. "언제 밥 한번 먹자!"　　B. "금요일 7시에 강남역에서 보자!"<br><b class="hl">날짜와 장소</b>가 없으면 인사일 때가 많아요. 중국어 {z("「改天请你吃饭」")}하고 똑같죠? 진짜 만나고 싶으면 "<b>언제가 좋아?</b>" 하고 바로 물어보세요.</p></div></div>''',7,'⑦ 말하기','5분',0)

P(f'''<h2>새해 인사, <em>누구한테</em> 보내요?</h2><div class="sub">한국에서는 1월 1일에도, 설날에도 "새해 복 많이 받으세요"라고 해요.</div><div class="g">
<table><tr><th>누구에게</th><th>메시지</th><th>{z("意思")}</th></tr>
<tr><td class="nw">친한 친구</td><td>새해 복 많이 받아! 내년에도 잘 놀자 ㅋㅋ</td><td>{z("新年快乐！明年也一起好好玩")}</td></tr>
<tr><td class="nw">선생님</td><td>선생님, 올 한 해 정말 감사했습니다. 새해 복 많이 받으세요.</td><td>{z("老师，这一年非常感谢您。新年快乐")}</td></tr>
<tr><td class="nw">회사 상사</td><td>올 한 해 많이 배웠습니다. 새해에도 건강하시기 바랍니다.</td><td>{z("这一年学到了很多。祝您新年身体健康")}</td></tr></table>
<div class="card tint"><h3>✉️ 봉투 색깔, 조심!</h3><p>중국에서는 {z("红包")}, 빨간 봉투죠? 한국에서는 세뱃돈도 결혼 축하 돈도 <b class="hl">하얀 봉투</b>에 넣는 사람이 많아요. 하얀 봉투를 받아도 놀라지 마세요. 축하하는 거예요!</p></div>
<div class="card"><h3>📱 지금 써 보기</h3><p>한국인 친구나 선생님에게 보낼 메시지를 3문장으로 쓰세요.<br>감사한 일 1개 + 새해 인사 + 내년에 같이 하고 싶은 일</p><div style="height:46px;border-bottom:3px solid #cfc8b8"></div><div style="height:58px;border-bottom:3px solid #cfc8b8"></div><div style="height:58px;border-bottom:3px solid #cfc8b8"></div></div></div>''',7,'⑦ 쓰기','시간이 남으면 · 아니면 숙제',0)

P(f'''<h2>거짓말을 <em>찾아라!</em></h2><div class="sub">새해 결심 3개를 말해요. 2개는 진짜, 1개는 거짓말. 상대방이 맞히면 1점!</div><div class="g">
<div class="card ink"><h3>예시</h3><p style="font-size:29px;line-height:1.6">① 새해부터 매일 아침 6시에 <span class="hl">일어나기로 했어요</span>.<br>② 새해부터 라면을 일주일에 한 번만 <span class="hl">먹기로 했어요</span>.<br>③ 새해에는 한국 친구를 세 명 <span class="hl">사귀기로 했어요</span>.</p><p style="color:#ffd25e;font-weight:700">뭐가 거짓말일까요? 질문은 2개만 할 수 있어요!</p></div>
<div class="card"><h3>나의 새해 결심</h3><p style="line-height:2.1">① <span class="bl" style="min-width:560px"></span>기로 했어요.<br>② <span class="bl" style="min-width:560px"></span>기로 했어요.<br>③ <span class="bl" style="min-width:560px"></span>기로 했어요.</p></div>
<div class="card tint"><h3>💬 생각을 말해 보세요 <span class="sm">하나를 골라서 3문장 이상</span></h3><p>1. 💰 <b>금융</b>　60만 원이 생기면 케이크를 살 거예요, 저축할 거예요, 투자할 거예요?<br>2. 🌏 <b>문화</b>　중국 사람은 언제 "한 해가 끝났다"고 느껴요? 12월 31일? 음력 설 전날?<br>3. 🧠 <b>심리학</b>　결심을 친구들에게 말하는 게 좋아요, 비밀로 하는 게 좋아요?</p></div>
<div class="go"><b class="hl">문장 틀</b>　저는 <span class="bl" style="min-width:130px"></span>(이)라고 생각해요. 왜냐하면 <span class="bl" style="min-width:130px"></span>기 때문이에요. 예를 들면 <span class="bl" style="min-width:130px"></span></div></div>''',8,'⑧ 게임 · 토론','5분',2)

P(f'''<h2>오늘의 <em>정리</em></h2><div class="sub">책을 보지 말고 말해 보세요. 다 되면 ✔ 하세요.</div><div class="g">
<div class="card"><p style="font-size:29px;line-height:1.85;margin:0">☐ 나는 <b>-느라고</b>로 변명할 수 있어요.<br>☐ 나는 <b>-기로 했어요</b>로 결심을 말할 수 있어요.<br>☐ "새해 복 많이 받으세요"를 자연스럽게 발음할 수 있어요.<br>☐ 설날이 왜 다른지 한국어로 설명할 수 있어요.<br>☐ 새 출발 효과, 사회 비교를 예를 들어 말할 수 있어요.<br>☐ 친구와 송년회 약속을 잡을 수 있어요.</p></div>
<table><tr><th colspan="2">오늘 꼭 가져갈 5문장</th></tr>
<tr><td>올해 가기 전에 한번 보자!</td><td>{z("今年结束之前见一面吧！")}</td></tr><tr><td>노느라고 숙제를 못 했어요.</td><td>{z("光顾着玩，没写作业。")}</td></tr><tr><td>매일 운동하기로 했어요.</td><td>{z("我决定每天运动。")}</td></tr><tr><td>이번에도 작심삼일이었어요.</td><td>{z("这次又是三分钟热度。")}</td></tr><tr><td>새해 복 많이 받으세요!</td><td>{z("新年快乐！")}</td></tr></table>
<div class="card tint"><h3>📚 숙제</h3><p>1. <b>-느라고</b> 2문장, <b>-기로 했어요</b> 2문장 쓰기<br>2. 새해 메시지 3문장을 한국어로 써서 선생님에게 보내기<br>3. 결심 하나를 <b>3일 동안</b> 하고, 매일 한국어 한 문장으로 기록하기<br>　 <span class="sm">3일을 넘기면 작심삼일 탈출! 🎉</span></p></div>
<div class="card ink" style="text-align:center"><h3 style="font-size:38px">청바지! 🥂</h3><p>청춘은 바로 지금부터 <span class="z" style="color:#c9d3e6">青春，就从现在开始</span></p></div></div>''',9,'⑨ 정리 · 숙제','2분',1)
d.save('s.html')
