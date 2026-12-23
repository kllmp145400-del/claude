import subprocess
CSS='''<meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700;900&family=Noto+Sans+KR:wght@400;500;700;900&family=ZCOOL+KuaiLe&display=block" rel="stylesheet"><style>
@page{size:1080px 1440px;margin:0}*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"Noto Sans SC","Noto Sans KR","Noto Color Emoji";color:#22252e;width:1080px}
.p{--c:#d9572f;--t:#fde9df;width:1080px;height:1440px;padding:58px 64px 84px;position:relative;overflow:hidden;background:#fbf7f0;page-break-after:always;display:flex;flex-direction:column}
.p:last-child{page-break-after:auto}.dk{background:#22252e;color:#fff}
.ft{position:absolute;left:64px;right:64px;bottom:26px;font-size:22px;color:#8d8778;display:flex;justify-content:space-between}
.lv{display:flex;align-items:center;gap:18px}.lv b{background:var(--c);color:#fff;font-size:32px;font-weight:900;border-radius:14px;padding:4px 20px 7px;white-space:nowrap}.lv i{font-style:normal;font-size:25px;color:#8d8778;margin-left:auto;white-space:nowrap}
.bar{display:flex;gap:7px;flex:0 0 300px}.bar u{height:14px;flex:1;border-radius:7px;background:#e6dfd2}.bar u.on{background:var(--c)}
h2{font-size:58px;font-weight:900;line-height:1.15;margin-top:14px}h2 em,.hl{font-style:normal;color:var(--c)}
.sub{font-size:29px;line-height:1.4;margin-top:5px;color:#4d4f58;font-weight:500}
.g{flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:13px;margin-top:16px}
.card{background:#fff;border-radius:26px;padding:16px 28px 18px}.card h3{font-size:32px;font-weight:900;line-height:1.35}.card p{font-size:27.5px;line-height:1.43;margin-top:2px}
.tint{background:var(--t)}.ink{background:#22252e;color:#fff}.ink .hl{color:#ffd75e}
.me,.ai{max-width:850px;font-size:28px;line-height:1.42;padding:13px 24px 15px;border-radius:26px;width:fit-content}
.me{background:var(--c);color:#fff;border-bottom-right-radius:6px;margin-left:auto}.ai{background:#fff;border:3px solid #ebe3d5;border-bottom-left-radius:6px}
.chat{display:flex;flex-direction:column;gap:13px}.lab{font-size:27px;font-weight:900;color:#6c675c}.lab b{color:var(--c)}
.go{border:3px dashed var(--c);border-radius:24px;padding:13px 26px 15px;font-size:27.5px;line-height:1.42}.go b:first-child{color:var(--c)}
.en{font-family:Inter,"Noto Sans SC";font-weight:700;background:#efe9dc;border-radius:9px;padding:1px 10px 3px;font-size:.88em;white-space:nowrap;color:#22252e}
table{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border-radius:26px;overflow:hidden}td,th{padding:11px 22px;font-size:27.5px;line-height:1.36;border-bottom:2px solid #f1eadd;text-align:left;vertical-align:middle}tr:last-child td{border:0}th{background:var(--c);color:#fff;font-size:27px;font-weight:900}td:first-child{font-weight:900}
.nw{white-space:nowrap}.sm{font-size:25px;color:#75705f;font-weight:500}.pay{background:#ffe08a;color:#5b4300;font-size:22px;font-weight:900;border-radius:8px;padding:2px 10px 4px;white-space:nowrap}.free{background:#cfeedd;color:#0e5a37;font-size:22px;font-weight:900;border-radius:8px;padding:2px 10px 4px;white-space:nowrap}
.tp{background:#fff;border-radius:24px;padding:14px 26px 16px}.tp h3{font-size:31px;font-weight:900;color:var(--c)}.tp p{font-size:27px;line-height:1.46}.tp s{text-decoration:none;background:#fff0b8;border-radius:7px;padding:0 6px}
.k{color:#fff;border-radius:9px;padding:0 10px 3px;font-weight:900;font-size:.9em;white-space:nowrap}
.fun{font-family:"ZCOOL KuaiLe","Noto Color Emoji"}
</style>'''
C={0:('#d9572f','#fde9df'),1:('#e0662b','#fdeadd'),2:('#c98a00','#fdf1cf'),3:('#3f8f4f','#e2f2e2'),4:('#1c8a8a','#dbf1f0'),5:('#2f6fd0','#e0eafb'),6:('#6a55c9','#eae5fb'),7:('#b0479f','#f8e2f4'),8:('#d23c5c','#fde1e7')}
pg=[]
def P(h,lv=None,dk=False,ko='',tag=None):
    c,t=C[lv or 0];top=''
    if lv: top=f'<div class="lv"><b>第{lv}关</b><div class="bar">'+''.join(f'<u class="{"on" if i<lv else ""}"></u>' for i in range(8))+f'</div><i>{ko}</i></div>'
    elif tag: top=f'<div class="lv"><b>{tag}</b><i>{ko}</i></div>'
    pg.append(f'<div class="p{" dk" if dk else ""}" style="--c:{c};--t:{t}">{top}{h}')
me=lambda s:f'<div class="me">{s}</div>'
ai=lambda s:f'<div class="ai">{s}</div>'
en=lambda s:f'<span class="en">{s}</span>'
PAY='<span class="pay">付费</span>';FREE='<span class="free">免费</span>'

# 1 封面
P(f'''<div style="margin-top:70px;font-size:36px;font-weight:700;color:#ffb48f">认识一下 Claude · 第2本</div>
<h1 style="font-size:158px;font-weight:900;line-height:1.08;margin-top:14px">Claude<br>通关攻略</h1>
<div style="font-size:44px;font-weight:700;margin-top:26px;line-height:1.45">从第一句话，到自己做技能</div>
<div style="font-size:29px;color:#aaa595;margin-top:6px">클로드 사용법: 첫 질문부터 나만의 스킬까지</div>
<div class="chat" style="margin-top:90px;zoom:1.12;--c:#d9572f">{me("我是新手，教教我怎么用你！")}<div class="ai" style="color:#22252e">好！我们一关一关来 👇</div></div>
<div style="margin-top:auto;margin-bottom:26px;display:grid;grid-template-columns:repeat(8,1fr);gap:12px">'''+''.join(f'<div style="background:{C[i][0]};border-radius:18px;text-align:center;padding:14px 0 16px"><div style="font-size:44px">{e}</div><div style="font-size:27px;font-weight:900">{i}</div></div>' for i,e in enumerate("💬 🔁 📷 🔍 🎁 🧠 ⚙️ 🛠️".split(),1))+'''</div><div style="font-size:31px;font-weight:700;margin-bottom:10px">8 关，学会 8 个本领</div>''',dk=True)

# 2 地图
rows=[("💬","把话说清楚","同一个问题，答案差很多",FREE),("🔁","不满意就让它改","6句万能修改话",FREE),("📷","给它看照片和文件","拍照片、传讲义",FREE),("🔍","让它上网查","简单查 / 深度研究",FREE+' '+PAY),("🎁","让它做成品","PPT、表格、小游戏",FREE),("🧠","让它记住你","不用每次重新介绍自己",FREE),("⚙️","选模型、省额度","快的、强的，怎么选",FREE+' '+PAY),("🛠️","自己做一个技能","把好方法存下来",FREE)]
P('''<h2>通关地图</h2><div class="sub">一共8关，从最简单的开始。每过一关，它就能多帮你一点。</div><div class="g">'''+''.join(f'<div class="card" style="display:flex;align-items:center;gap:22px;padding:11px 26px;border-left:14px solid {C[i][0]}"><div style="font-size:50px">{e}</div><div><h3>{i}　{a}</h3><p style="margin:0;color:#6c675c;font-size:27px">{b}</p></div><div style="margin-left:auto;white-space:nowrap">{f}</div></div>' for i,(e,a,b,f) in enumerate(rows,1))+'''<div class="card ink"><h3>👾 最后的 BOSS：抓出它的错</h3><p>它会很自信地说错话。能抓到，才算真的会用。</p></div></div>''',tag='地图',ko='전체 지도')

# 3 准备
dot=lambda n:f'<span style="background:#d9572f;color:#fff;border-radius:50%;width:42px;height:42px;display:inline-flex;align-items:center;justify-content:center;font-size:25px;font-weight:900;flex:none">{n}</span>'
P(f'''<h2>先认识这个<em>输入框</em></h2><div class="sub">网页、手机、电脑都能用，聊天记录会同步。画面不一样？看第18页。</div><div class="g">
<div class="card" style="border:4px solid #22252e;padding:26px 30px"><div style="font-size:33px;color:#a39d8e">How can I help you today?　<span style="font-size:26px">（想聊什么，写在这里）</span></div>
<div style="display:flex;align-items:center;gap:14px;margin-top:60px"><div style="font-size:50px;font-weight:500;line-height:1">＋</div>{dot(1)}<div style="margin-left:auto;font-size:29px;font-weight:700;background:#f1ebdf;border-radius:12px;padding:6px 18px">模型名字 ▾</div>{dot(2)}<div style="font-size:42px">🎙️</div>{dot(3)}<div style="font-size:30px;background:#22252e;color:#fff;border-radius:50%;width:58px;height:58px;display:flex;align-items:center;justify-content:center">▮▮▮</div>{dot(4)}</div></div>
<table><tr><td class="nw">① ＋</td><td>加照片、文件，打开上网搜索</td></tr><tr><td class="nw">② 模型名字</td><td>换模型，调「用多少力气」</td></tr><tr><td class="nw">③ 麦克风</td><td>你说话，它帮你打字</td></tr><tr><td class="nw">④ 声波</td><td>像打电话一样聊天，可以说中文</td></tr></table>
<div class="card tint"><h3>没有中文菜单，怎么办？</h3><p>菜单目前没有中文，但是<b class="hl">聊天可以全程用中文</b>。先记这4个词：</p><p style="line-height:1.75">{en("New chat")} 新对话　{en("Settings")} 设置<br>{en("Projects")} 项目　　{en("Skills")} 技能（常在 {en("Plugins")} 里）</p></div>
<div class="card ink"><h3>开始之前要知道</h3><p>· 官方要求<b class="hl">年满18岁</b>才能注册。<br>· 官方支持地区里<b class="hl">没有中国大陆</b>。上课时看老师演示就行；<br>　第1、2关和 BOSS 的方法，用豆包、DeepSeek 也能练。</p></div></div>''',tag='准备',ko='시작 전 준비')

# 4 L1
P(f'''<h2>把话<em>说清楚</em></h2><div class="sub">它很聪明，但是<b>不认识你</b>。你不说，它只能猜。</div><div class="g">
<div class="chat"><div class="lab">😐 这样问</div>{me("帮我写一段自我介绍。")}{ai("大家好，我性格开朗，热爱学习，希望和大家成为朋友。<br><span class='sm'>没说错，但是谁都能用，等于没说。</span>")}</div>
<div class="chat"><div class="lab"><b>😎 这样问</b></div>{me("我是大一新生，明天社团第一次见面，要说30秒。<br>我有点社恐，喜欢猫和做饭，但是做饭很难吃。<br>写得好笑一点，不要用「性格开朗」这种话。")}{ai("大家好，我是大一的，现在非常紧张。<br>我的爱好是做饭，但目前只有我家猫敢坐在旁边看，<br>而且它从来不吃。如果你也社恐，我们可以坐在一起，<br>安静地不说话。谢谢大家！")}</div>
<div class="card tint"><h3>差在哪里？</h3><p>第二次它知道了：<b class="hl">你是谁、说给谁听、什么语气、不要什么</b>。</p></div>
<div class="go"><b>✋ 试一试</b>　把「帮我减肥」改成好问题，至少加3个信息！</div></div>''',1,ko='자세히 말하기')

# 5 L1b
k=lambda c,s:f'<span class="k" style="background:{c}">{s}</span>'
c5=['#d23c5c','#2f6fd0','#e0662b','#3f8f4f','#6a55c9']
P(f'''<h2>万能公式：<em>5块积木</em></h2><div class="sub">不用每次都放5块。先放前三块，答案就会好很多。</div><div class="g">
<table>'''+''.join(f'<tr><td class="nw">{k(c5[i],a)}</td><td>{b}<div class="sm">{d}</div></td></tr>' for i,(a,b,d) in enumerate([("我是谁","「我是大二学生，第一次做演讲」","배경 · 它才知道该说多深、多浅"),("做什么","「写一份3分钟的演讲稿」","할 일 · 用动词：写、改、翻译、比较、解释"),("要什么样","「600字左右，开头要有一个问题」","조건 · 长度、语气、格式"),("不要什么","「不要像念课文，不要用成语」","빼고 싶은 것 · 很多人忘了这块"),("给个例子","「开头像这样：你今天看了几次手机？」","예시 · 说不清楚的时候，例子最快")]))+f'''</table>
<div><div class="lab" style="margin-bottom:10px">放在一起，就是这样：</div><div class="card" style="font-size:30px;line-height:1.7;border:4px solid #22252e">{k(c5[0],"我是谁")} 我是大二学生，下周第一次在全班面前演讲。{k(c5[1],"做什么")} 帮我写一份3分钟的演讲稿，题目是「少看手机」。{k(c5[2],"要什么样")} 600字左右，开头要有一个问题。{k(c5[3],"不要什么")} 不要像念课文，不要用成语。{k(c5[4],"给个例子")} 开头像这样：「你今天看了几次手机？」</div></div>
<div class="card tint"><h3>🪄 懒人绝招</h3><p>不知道该说什么？最后加一句：<br><b class="hl">「开始之前，先问我3个问题。」</b>它会自己来问你缺什么。</p></div></div>''',1,ko='질문 공식')

# 6 L2
P(f'''<h2>不满意？<em>让它改！</em></h2><div class="sub">第一个答案只是<b>草稿</b>。会用的人，都会多说两三句。</div><div class="g">
<div class="chat">{ai("（写了一篇很长的「怎样早起」……）")}{me("太长了，只留最重要的3条。")}{ai("1. 手机放远一点　2. 每天早睡15分钟<br>3. 起床后马上开灯")}{me("再有趣一点，像朋友发微信那样。")}{ai("姐妹听我的！！手机放到厕所去，闹钟一响你不得不起来😭<br>起来马上开灯，不然你一定会躺回去，别问我怎么知道的")}</div>
<table><tr><th>万能修改话</th><th>什么时候用</th></tr><tr><td>太长了，只留最重要的3条</td><td class="nw">太啰嗦</td></tr><tr><td>用小学生也能懂的话再说一遍</td><td class="nw">看不懂</td></tr><tr><td>给我3个完全不同的版本</td><td class="nw">没感觉</td></tr><tr><td>第2条很好，其他的照这样改</td><td class="nw">有一点喜欢</td></tr><tr><td>别夸我，直接说哪里不好</td><td class="nw">想听真话</td></tr><tr><td>你为什么这样建议？</td><td class="nw">不太相信</td></tr></table>
<div class="card tint"><h3>⚠️ 越聊越乱，就开新对话</h3><p>换话题的时候，点 {en("New chat")} 重新开始。旧话题混在一起，容易跑偏，<br>也更费额度。</p></div></div>''',2,ko='고쳐 달라고 하기')

# 7 L3
P(f'''<h2>别打字了，<em>给它看</em></h2><div class="sub">点 <b>＋</b>，选照片或文件。截图也可以直接粘贴。</div><div class="g">
<div class="chat"><div class="me" style="padding:14px 20px 16px"><div style="background:#fff;color:#22252e;border-radius:16px;padding:12px 26px;margin-bottom:10px;font-size:27px">📷 冰箱照片<div style="font-size:54px;letter-spacing:14px;line-height:1.3">🥚🍅🧅🥔🧀</div></div>宿舍冰箱只剩这些了。我只有一个电煮锅，能做什么？</div>{ai("我看到了鸡蛋、番茄、洋葱、土豆和奶酪 👀<br>① <b>番茄鸡蛋汤</b>：最稳，10分钟<br>② <b>洋葱土豆浓汤</b>：最后放奶酪，像餐厅的味道<br>哪个食材快过期了？先用那个。")}</div>
<table><tr><th>给它看</th><th>然后说</th></tr><tr><td class="nw">📖 课本照片</td><td>把这一页的重点做成表格</td></tr><tr><td class="nw">📄 老师的 PDF</td><td>考试前帮我画重点，再出5道题</td></tr><tr><td class="nw">✍️ 我的作文</td><td>别直接改，先告诉我错在哪里、为什么</td></tr><tr><td class="nw">📊 Excel 表格</td><td>这个月我的钱都花到哪里去了？</td></tr></table>
<div class="card tint"><h3>小规则</h3><p>· 一个对话最多20个文件，每个不超过500MB。<br>· PDF 在100页以内，它能看懂图；超过100页，只看文字。<br>· 照片要清楚。<b class="hl">身份证、银行卡、别人的聊天记录，不要传。</b></p></div></div>''',3,ko='사진·파일 보여 주기')

# 8 L4
P(f'''<h2>会变的事，<em>让它上网查</em></h2><div class="sub">它学到的知识有截止日期。天气、价格、营业时间，一定要查。</div><div class="g">
<table><tr><th>方法</th><th>适合什么</th><th>怎么打开</th></tr>
<tr><td class="nw">直接问 {FREE}</td><td>不会变的知识<div class="sm">「为什么天空是蓝色的？」</div></td><td>直接打字</td></tr>
<tr><td class="nw">上网搜索 {FREE}</td><td>一个简单的新消息<div class="sm">「博物馆明天开门吗？」</div></td><td>＋ → {en("Web search")}<div class="sm">有的账号会自动查</div></td></tr>
<tr><td class="nw">深度研究 {PAY}</td><td>要比较很多资料<div class="sm">「大学生买哪款平板？」</div></td><td>＋ → {en("Research")}<div class="sm">要等几分钟，出报告</div></td></tr></table>
<div class="chat">{me("上网查一下：几岁可以注册 Claude？<br>请给我官方来源的链接。")}{ai("官方要求<b>年满18岁</b>。<br>🔗 来源：Claude 帮助中心（点开就能看原文）")}</div>
<div class="card tint"><h3>查资料的3句好话</h3><p>①「请用<b class="hl">官方网站</b>的信息。」<br>②「每一条后面都放<b class="hl">来源链接</b>。」<br>③「<b class="hl">不确定的地方</b>，请直接告诉我不确定。」</p></div>
<div class="go"><b>💡 记住</b>　有链接也不一定对。重要的事，<b>自己点开看</b>。</div></div>''',4,ko='검색 시키기')

# 9 L5
P(f'''<h2>不只聊天，<em>直接交成品</em></h2><div class="sub">说清楚要什么文件，它做好，你下载。</div><div class="g">
<table><tr><th>你说</th><th>你得到</th></tr><tr><td>把这份演讲稿做成 PPT，8页，字要少</td><td class="nw">📊 PPT 文件</td></tr><tr><td>做一个生活费表格，会自动算总数</td><td class="nw">📗 Excel 表格</td></tr><tr><td>整理成一页，我要打印出来</td><td class="nw">📄 Word / PDF</td></tr><tr><td>做一个背单词小游戏，答错要笑我</td><td class="nw">🎮 能玩的小网页</td></tr></table>
<div style="display:flex;gap:24px;align-items:stretch"><div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:14px"><div class="me" style="margin:0;max-width:none">做一个单词小游戏，<br>答错要笑我。</div><div style="font-size:29px;line-height:1.5"><b class="hl">这叫 Artifact（作品）。</b><br>它会出现在对话旁边，可以玩、可以改，还能分享给朋友。</div></div>
<div style="flex:0 0 430px;background:#22252e;color:#fff;border-radius:30px;padding:24px 26px"><div style="font-size:24px;color:#b9c9e8">🎮 第3题 / 共10题</div><div style="font-size:33px;font-weight:900;margin:8px 0 14px">desert 是什么？</div><div style="background:#3a3f4d;border-radius:14px;padding:10px 18px;font-size:27px;margin-bottom:9px">甜点 ❌</div><div style="background:#2f6fd0;border-radius:14px;padding:10px 18px;font-size:27px;margin-bottom:9px">沙漠 ✅</div><div style="font-size:26px;line-height:1.45;color:#ffd75e" class="fun">甜点是 dessert，多一个 s。想多吃一口，就多写一个 s🍰</div></div></div>
<div class="card tint"><h3>它不会做什么？</h3><p>它<b class="hl">不会像画图 AI 那样生成照片和插画</b>。<br>但是能做图表、流程图、海报排版和网页。</p></div>
<div class="go"><b>📍 没反应？</b>　去 {en("Settings")} → {en("Capabilities")}，看看「{en("Code execution and file creation")}」（也可能叫 {en("Create and edit files")}）有没有打开。</div></div>''',5,ko='완성품 만들기')

# 10 L6
P(f'''<h2>让它<em>记住你</em></h2><div class="sub">不想每次都说「我是大学生，专业是……」？有4个办法。</div><div class="g">
<div class="card"><h3>📌 个人说明　<span class="sm">{en("Instructions")}　모든 대화에 적용</span></h3><p>写一次，<b class="hl">所有对话</b>都有用。比如：「我是大学生。一直用中文回答，说短一点，别用太难的词。」</p></div>
<div class="card"><h3>🧠 记忆　<span class="sm">{en("Memory")}　알아서 기억</span></h3><p>它会自己记重点。你也可以直接说：<br><b class="hl">「记住，我不能吃辣。」</b>记错了，可以去设置里改。</p></div>
<div class="card"><h3>📁 项目　<span class="sm">{en("Projects")}　주제별 방</span></h3><p>给一件事开一个房间，把资料都放进去。<br>比如「期末考试」：讲义、笔记、错题。免费版最多5个。</p></div>
<div class="card"><h3>👻 无痕对话　<span class="sm">{en("Incognito")}　기록 안 남기기</span></h3><p>右上角的小幽灵。不进聊天记录，也不进记忆。<br><span class="sm">不过后台一般还会保留30天，所以秘密还是别说。</span></p></div>
<div class="go"><b>📍 在哪里</b>　{en("Settings")} → {en("Your Claude")}：个人说明和记忆都在这里。找不到就看第18页。</div></div>''',6,ko='나를 기억하게 하기')

# 11 L7
P(f'''<h2>选模型，<em>省额度</em></h2><div class="sub">像选交通工具：去楼下便利店，不用坐飞机。</div><div class="g">
<table><tr><th>模型</th><th>像什么</th><th>适合</th></tr><tr><td class="nw">Haiku</td><td class="nw">🛴 最快</td><td>翻译一句话、简单分类</td></tr><tr><td class="nw">Sonnet</td><td class="nw">🚇 又快又聪明</td><td>作业、文案、日常问题</td></tr><tr><td class="nw">Opus</td><td class="nw">🚄 能做大事</td><td>长报告、做网页、复杂任务</td></tr><tr><td class="nw">Fable</td><td class="nw">🚀 想得最深</td><td>特别难、特别长的任务</td></tr></table>
<div class="sm" style="margin-top:-6px">版本号常常更新。你能选哪些，要看你的账号；不会选，就用默认的。</div>
<div class="card"><h3>💪 力气　{en("Effort")}</h3><p>同一个模型，也能选用多少力气：低 → 中 → 高。<br>力气越大，想得越仔细，但是<b class="hl">更慢，也更费额度</b>。</p></div>
<div class="card tint"><h3>额度是什么？</h3><p>免费版：用完以后要等，<b class="hl">每5小时</b>重新计算。<br>付费版：除了5小时，一般还有<b class="hl">每周</b>的上限。</p></div>
<div class="card"><h3>🔋 省额度的4个习惯</h3><p>① 几个小问题，<b>一次问完</b>。<br>② 换话题，就开<b>新对话</b>。对话越长，越费额度。<br>③ 反复要用的资料，放进<b>项目</b>里。<br>④ 小事用小力气，难的事才用大力气。</p></div>
<div class="go"><b>✋ 抢答</b>　「翻译一句话」和「写20页报告」，各选哪个？</div></div>''',7,ko='모델 고르기')

# 12 L8
P(f'''<h2>自己做一个<em>技能</em></h2><div class="sub">同样的要求你已经说了三次？那就把它<b>存成技能</b>。</div><div class="g">
<div class="card" style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;text-align:center;padding:24px 22px">'''+''.join(f'<div><div style="font-size:52px">{e}</div><div style="font-size:29px;font-weight:900">{a}</div><div class="sm" style="font-size:24px;line-height:1.4">{b}</div></div>' for e,a,b in [("🗣️","① 说","说出你想要什么"),("👀","② 看","读一遍它写的说明书"),("🧪","③ 试","用一个真的例子试试"),("💾","④ 存","保存，然后打开")])+f'''</div>
<div class="chat">{me("用 skill-creator 帮我做一个技能，名字叫「作文挑错老师」。<br>我发一篇作文，你只告诉我哪里错、为什么错，不要替我写。<br>开始之前，先问我3个问题。")}</div>
<div class="card" style="border:4px solid #22252e;font-size:26.5px;line-height:1.5"><div class="lab" style="margin-bottom:6px">📄 SKILL.md　说明书大概长这样</div><span style="color:#8d8778">---</span><br><b class="hl">name:</b> 作文挑错老师<br><b class="hl">description:</b> 用户发来作文，想知道哪里有问题时使用<br><span style="color:#8d8778">---</span><br>1. 先说一个写得好的地方<br>2. 只挑最重要的3个错误，每个都说明原因<br>3. 不要重写整篇，让用户自己改<br>4. 不确定的时候，要说「我不确定」</div>
<div class="card tint"><h3>好技能的秘密</h3><p>· <b class="hl">description 最重要。</b>它靠这句话决定什么时候用。<br>· 一个技能只做一件事，再放一个你满意的例子。<br>· 找不到 skill-creator？先看第5关的设置，再去 {en("Skills")} 里打开它。</p></div>
<div class="go"><b>⚠️ 小心</b>　网上下载的技能，先读完再装。看不懂的，就别装。</div></div>''',8,ko='나만의 스킬')

# 13 进阶
P(f'''<h2>隐藏关：<em>让它自己动手</em></h2><div class="sub">会聊天以后，可以慢慢试这些。不急，知道有就行。</div><div class="g">
<div class="card"><h3>🔌 连接器　{en("Connectors")}</h3><p>让它连上日历、邮箱、网盘。免费版能连的比较少。<br>「看看我下周哪天有空，帮我安排3次复习。」</p></div>
<div class="card"><h3>⏰ 定时任务　{PAY}</h3><p>到时间，自己做。<br>「每天早上8点，给我5个英语单词和例句。」</p></div>
<div class="card"><h3>🖱️ 帮你操作网页和电脑　{PAY}</h3><p>它可以自己打开网页、点按钮、填表。<br>「打开这3个网页，比较价格，做成表格。」</p></div>
<div class="card"><h3>💻 Claude Code　{PAY}</h3><p>给写程序的人用的，不过<b class="hl">不会写程序也能用</b>。<br>你说目标，它自己写、自己测试、自己改。</p></div>
<div class="card ink"><h3>🚦 红绿灯：什么能让它自己做？</h3><p>🟢 <b>放心</b>　查资料、整理文件、做表格<br>🟡 <b>先看再点头</b>　发邮件、改日程、发帖子<br>🔴 <b>自己来</b>　付钱、输密码、删重要的东西</p></div>
<div class="go"><b>💡 记住</b>　输入框里能选权限的话，先选 {en("Manual")}（每步都问你）。</div></div>''',tag='隐藏关',ko='더 나아가기')

# 14 BOSS
P(f'''<h2>BOSS：<span style="color:#ffd75e">抓出它的错</span></h2><div class="sub" style="color:#cfcabd">AI 会编出不存在的东西，而且语气特别自信。<br>这叫「<b style="color:#ffd75e">幻觉</b>」。</div><div class="g">
<div><div class="lab" style="color:#cfcabd;margin-bottom:10px">🕵️ 练习题：下面的回答有2个错，你能找到吗？</div><div class="ai" style="color:#22252e;max-width:none;font-size:32px">Claude 是 <b>OpenAI</b> 公司做的。<br>它可以像画图 AI 一样，<b>直接生成照片</b>。</div></div>
<div style="background:#343846;border-radius:26px;padding:20px 30px;font-size:29px;line-height:1.55"><b style="color:#ffd75e">答案</b>　① 是 Anthropic 做的。② 它不能那样生成照片（见第5关）。<br><b>第2个更危险</b>：听起来太正常了，很容易就信了。</div>
<div class="card" style="color:#22252e"><h3>最容易错的5种东西</h3><p>📅 日期和营业时间　　💰 价格　　🔗 链接和书名<br>🧮 很长的计算　　　　⚖️ 法律、签证、健康</p></div>
<table style="color:#22252e"><tr><th>抓错5句话</th></tr><tr><td>这个信息的来源是什么？请给我链接。</td></tr><tr><td>你有多大把握？哪里最不确定？</td></tr><tr><td>假装你是挑剔的老师，找出你自己的错。</td></tr><tr><td>请上网再查一遍。</td></tr><tr><td>如果这个答案是错的，最可能错在哪里？</td></tr></table>
<div style="font-size:33px;font-weight:900;line-height:1.45;text-align:center">它负责快，<span style="color:#ffd75e">你负责对</span>。<br><span style="font-size:27px;font-weight:500;color:#cfcabd">签证、看病、花大钱的事，一定要问真正的专家。</span></div></div>''',dk=True,tag='BOSS',ko='오류 잡아내기')

# 15-16 模板
def T(t,s): return f'<div class="tp"><h3>{t}</h3><p>{s}</p></div>'
S=lambda x:f'<s>【{x}】</s>'
P(f'''<h2>抄作业：<em>学习篇</em></h2><div class="sub">把黄色的地方换成你自己的，就能用。</div><div class="g">'''+
T("1　每天5分钟背单词",f"我的英语水平是{S('四级')}。每天给我5个和{S('旅行')}有关的单词，写出意思和一句例句，最后考我3道题。等我回答以后，再告诉我答案。")+
T("2　模拟面试",f"你是{S('奶茶店')}的店长，我来应聘{S('兼职')}。每次只问我一个问题，等我回答。5个问题以后，告诉我哪里说得好，哪里要改。")+
T("3　不懂就问",f"用{S('点奶茶')}打比方，给我解释{S('通货膨胀')}。然后出一道小题，看看我懂了没有。")+
T("4　改作文，不代写",f"这是我写的作文：{S('贴上作文')}。不要直接重写。请指出最重要的3个错误，告诉我为什么错，让我自己改。")+
T("5　考前突击",f"根据我上传的讲义，列出最可能考的10个重点。先考我，哪里错得多，就多讲哪里。考试是{S('下周三')}，帮我排一个复习计划。")+
'''<div class="card ink"><h3>为什么不直接要答案？</h3><p>直接要答案，会的是它。让它考你，<b class="hl">会的是你</b>。</p></div></div>''',tag='模板',ko='복사해서 쓰는 질문 ①')
P(f'''<h2>抄作业：<em>生活篇</em></h2><div class="sub">选一个你今天就能用的。</div><div class="g">'''+
T("6　旅行计划",f"我和{S('朋友')}去{S('西安')}玩{S('3')}天，预算{S('1500元')}。喜欢{S('拍照、咖啡')}，不喜欢{S('早起')}。每天最多3个地方，尽量排得近。需要确认营业时间的地方，请标出来。")+
T("7　选择困难症",f"我在{S('A')}和{S('B')}之间很纠结。我最在意{S('价格和质量')}。先问我3个问题，再用表格比较，最后只推荐一个，并说明理由。")+
T("8　不好意思开口",f"帮我写一条微信，发给{S('室友')}，说{S('晚上声音有点大')}。语气要友好，不要像在生气，两句话以内，给我3个版本。")+
T("9　做 PPT",f"把下面的内容做成{S('8')}页 PPT，给{S('同学')}看。每页一个重点，字要少。先给我大纲，我同意以后再做：{S('贴上内容')}")+
T("10　给我唱反调",f"我想{S('换专业')}。先别鼓励我。说出3个最强的反对理由，再说出3个支持的理由，最后告诉我还缺什么信息。")+
'''<div class="go"><b>⭐ 小习惯</b>　用着顺手的问题，存在手机备忘录里。<br>存到第三次还在用，就把它<b>做成技能</b>（第8关）。</div></div>''',tag='模板',ko='복사해서 쓰는 질문 ②')

# 17 FAQ
P(f'''<h2>卡住了？<em>看这里</em></h2><div class="sub">90%的问题，不是它笨，是少了一句话。</div><div class="g"><table>'''.replace('90%的问题，不是它笨，是少了一句话。','先别放弃，很多时候只差一句话。')+''.join(f'<tr><td style="width:270px;padding:24px 22px">{a}</td><td style="padding:24px 22px">{b}</td></tr>' for a,b in [("答案太普通","加上「我是谁」和「不要什么」，再给一个例子"),("答案太长、太短","直接说数字：「3条」「100字以内」「写详细一点，800字」"),("越聊越奇怪","开新对话，先贴上重点：「到现在为止，我们决定了……」"),("突然说英文","「请一直用中文回答。」也可以写进个人说明里"),("它不肯做","说明你的目的。还是不行，就换个问法，或者问它「你能做哪一部分？」"),("文件传不上去","看看是不是太大，或者一次传得太多。换成 PDF 或截图再试"),("提示额度用完了","等它重新计算。下次几个问题一起问"),("它忘了前面说过的","聊得太长就会这样。重要的要求，再说一遍，或者放进项目里")])+f'''</table>
<div class="card tint"><h3>还是不会？那就问它自己</h3><p><b class="hl">「我想做到＿＿，但是不知道怎么跟你说。教我怎么问。」</b></p></div></div>''',tag='急救箱',ko='막혔을 때')

P(f'''<h2>找不到按钮？<em>看这张表</em></h2><div class="sub">Claude 正在一批一批换新界面，所以<b>你的画面可能和别人不一样</b>。</div><div class="g">
<div class="card tint"><h3>怎么用这张表？</h3><p>先找<b class="hl">第一个地方</b>，没有的话，再找<b class="hl">第二个地方</b>。<br>你没有做错，只是界面换的时间不一样。</p></div>
<table><tr><th>你要找</th><th>① 先找这里</th><th>② 没有的话</th></tr>
<tr><td class="nw">🔍 上网搜索</td><td class="nw">＋ → {en("Web search")}</td><td>不用开，它自己会查</td></tr>
<tr><td class="nw">📚 深度研究 {PAY}</td><td class="nw">＋ → {en("Research")}</td><td class="nw">输入 {en("/deep-research")}</td></tr>
<tr><td class="nw">📌 个人说明</td><td class="nw">{en("Settings")} → {en("Your Claude")}</td><td class="nw">{en("Settings")} → {en("Account")}</td></tr>
<tr><td class="nw">🧠 记忆</td><td class="nw">{en("Settings")} → {en("Your Claude")}</td><td class="nw">{en("Settings")} → {en("Memory")}</td></tr>
<tr><td class="nw">🛠️ 技能</td><td class="nw">左边的 {en("Plugins")}</td><td class="nw">{en("Customize")} 或 {en("Explore")}</td></tr>
<tr><td class="nw">💬 以前的对话</td><td class="nw">左边的 {en("Recents")}</td><td class="nw">{en("Your library")}</td></tr></table>
<div class="card"><h3>🎁 做不了文件？</h3><p>去 {en("Settings")} → {en("Capabilities")}，打开这两个名字中的一个：<br>{en("Code execution and file creation")} 或 {en("Create and edit files")}</p></div>
<div class="card"><h3>📱 用手机的话</h3><p>点 ＋ 以后，直接选 {en("Camera")} 相机、{en("Photos")} 照片、{en("Files")} 文件。<br>看不到模型名字？<b class="hl">先点一下输入框</b>，它就出来了。</p></div>
<div class="go"><b>🆘 还是找不到</b>　截图发给 Claude，问它：<br>「这是我的画面。我想打开＿＿，应该点哪里？」</div></div>''',tag='对照表',ko='버튼 위치 비교표')

# 18 上课玩
P(f'''<h2>上课一起玩<em>3个游戏</em></h2><div class="sub">学生没有账号也能玩，老师有就行。</div><div class="g">
<div class="card"><h3>🎭 游戏一：真人 Claude　<span class="sm">5分钟</span></h3><p>一个人当 Claude，<b class="hl">只能听到什么做什么，不能猜</b>。<br>其他人让 TA 画一只「戴帽子喝咖啡的熊猫」。<br>画歪了，不是 TA 的错，是你没说清楚😂</p></div>
<div class="card"><h3>🧱 游戏二：积木接龙　<span class="sm">5分钟</span></h3><p>第一个人说：「帮我写自我介绍。」<br>后面每个人加一块积木：我是谁、要什么样……<br>老师把<b class="hl">第一句</b>和<b class="hl">最后一句</b>都发给 AI，大家比一比。</p></div>
<div class="card"><h3>⚖️ 游戏三：AI 法庭　<span class="sm">10分钟</span></h3><p>题目：<b class="hl">「大学生能不能用 AI 写作业？」</b><br>一组说能，一组说不能，各2分钟，然后投票。<br>最后让 AI 当法官，看看它判得公不公平。</p></div>
<div class="card tint"><h3>💬 最后聊一聊</h3><p>① 你最想让 AI 帮你做什么？<br>② 什么事，你<b class="hl">绝对不想</b>交给 AI？<br>③ 如果 AI 说错了，是谁的责任？</p></div></div>''',tag='课堂',ko='수업 활동')

# 19 速查
q=lambda e,t,b,i:f'<div style="background:#fff;border-radius:22px;padding:16px 22px 18px;border-top:12px solid {C[i][0]}"><div style="font-size:31px;font-weight:900">{e} {t}</div><div style="font-size:26px;line-height:1.48;margin-top:4px">{b}</div></div>'
P('''<h2>一页<em>速查表</em></h2><div class="sub">截图存下来，用的时候看这一页就够了 ⭐</div><div class="g"><div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">'''+
q("💬","问清楚","我是谁＋做什么＋要什么样<br>＋不要什么＋给个例子",1)+q("🔁","让它改","「只留3条」「给我3个版本」<br>「别夸我，说哪里不好」",2)+
q("📷","给它看","＋ → 照片、PDF、表格<br>不要传证件和别人的隐私",3)+q("🔍","上网查","会变的事一定要查<br>「给我官方来源的链接」",4)+
q("🎁","做成品","「做成 PPT / Excel / PDF」<br>「做一个能玩的小网页」",5)+q("🧠","记住我","所有对话 → 个人说明<br>一件大事 → 项目",6)+
q("⚙️","省额度","小事小力气，换话题开新对话<br>几个问题一次问完",7)+q("🛠️","做技能","说了三次的要求，就存起来<br>「用 skill-creator 帮我做」",8)+
'''</div><div class="card ink" style="padding:24px 32px"><h3 style="font-size:38px">🪄 只记一句，也够用</h3><p style="font-size:35px;font-weight:700;line-height:1.5"><span class="hl">「开始之前，先问我3个问题。<br>不确定的地方，直接告诉我。」</span></p></div>
<div class="card tint"><h3>🏆 你通关了吗？</h3><p>□ 我改过一个坏问题　　　□ 我让它改过两次以上<br>□ 我抓到过它的一个错　　□ 我存了一个自己的模板</p></div>
<div class="sm" style="line-height:1.5">内容根据 Claude 官方帮助中心整理（2026年12月）。功能会更新，以官方为准。</div></div>''',tag='收藏',ko='한 장 요약')

T_=len(pg)
open('i.html','w').write(CSS+''.join(h+('' if i==0 else f'<div class="ft"><span>Claude 通关攻略</span><span>{i+1} / {T_}</span></div>')+'</div>' for i,h in enumerate(pg)))
open('r.js','w').write('''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});await p.goto('file://'+__dirname+'/i.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.g')].map(g=>{const pg=g.closest('.p').getBoundingClientRect().top;const av=1354-(g.getBoundingClientRect().top-pg);g.style.flex='none';g.style.height='auto';let z=1.26;for(;z>.8;z-=.01){g.style.zoom=z;g.style.gap=(20/z)+'px';if(g.getBoundingClientRect().height<=av&&g.scrollWidth<=g.clientWidth+1)break}g.style.gap='13px';g.style.height=(av/z)+'px';return z.toFixed(2)}).join(' ')));
console.log(await p.evaluate(()=>{const o=[];document.querySelectorAll('.p').forEach((e,i)=>{const r=e.getBoundingClientRect();let m=0,w=0,s=0;e.querySelectorAll('*').forEach(c=>{if(c.closest('.ft'))return;const q=c.getBoundingClientRect();m=Math.max(m,q.bottom-r.top);w=Math.max(w,q.right)});const g=e.querySelector('.g');if(g){let t=0;[...g.children].forEach(c=>t+=c.getBoundingClientRect().height);s=Math.round((g.getBoundingClientRect().height-t)/(g.children.length-1))}o.push((i+1)+':h'+Math.round(m)+' w'+Math.round(w)+' gap'+s)});return o.join('\\n')}));
await p.pdf({path:'Claude通关攻略.pdf',width:'1080px',height:'1440px',printBackground:true});await b.close()})()''')
subprocess.run(['node','r.js'])
subprocess.run('rm -f w-*;pdfinfo *.pdf|grep Pages;pdftoppm -r 60 -png *.pdf w;montage w-0[1-9].png w-10.png -tile 5x -geometry +6+6 s1.png;montage w-1[1-9].png w-20.png -tile 5x -geometry +6+6 s2.png',shell=True)
