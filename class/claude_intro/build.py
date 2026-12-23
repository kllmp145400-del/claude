import subprocess,os
from data import G
repo=set(d for d in os.listdir('/home/user/claude/.claude/skills') if os.path.isdir('/home/user/claude/.claude/skills/'+d))
ids=[r[0] for g in G for r in g[3]]
print('total',len(ids),'dup',len(ids)-len(set(ids)),'missing',repo-set(ids),'n repo',len(repo))
N=len(ids)
S='''<meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700;900&family=Noto+Sans+KR:wght@400;500;700;900&display=block" rel="stylesheet"><style>
@page{size:1080px 1440px;margin:0}*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"Noto Sans SC","Noto Sans KR","Noto Color Emoji";color:#26231f;width:1080px}
.p{width:1080px;height:1440px;padding:70px 70px 90px;position:relative;overflow:hidden;background:#f8f1e7;page-break-after:always;display:flex;flex-direction:column}
.p:last-child{page-break-after:auto}
.ft{position:absolute;left:70px;right:70px;bottom:28px;font-size:23px;color:#8a7f72;display:flex;justify-content:space-between}
h2{font-size:62px;font-weight:900;line-height:1.2}.ko{font-size:27px;color:#80766a;font-weight:500;margin-top:6px}
.lead{font-size:36px;line-height:1.55;margin-top:26px;font-weight:500}
b{font-weight:900;color:#c0492b}
.box{background:#fff;border-radius:26px;padding:28px 34px;margin-top:24px}
.box h3{font-size:39px;font-weight:900;line-height:1.35}.box p{font-size:32px;line-height:1.5;margin-top:6px}
.dark{background:#26231f;color:#fff}.dark b{color:#ffb48f}
table{width:100%;border-collapse:collapse;margin-top:26px;background:#fff;border-radius:26px;overflow:hidden}
td{padding:17px 26px;font-size:33px;line-height:1.4;border-bottom:2px solid #f1e8db;vertical-align:middle}td:first-child{font-weight:900;white-space:nowrap;color:#c0492b}
tr:last-child td{border:0}td small{font-size:26px;color:#80766a;display:block}
.hd{display:flex;align-items:center;gap:20px}.hd i{font-style:normal;font-size:62px}.hd h2{font-size:52px}.hd .ko{margin:0;margin-left:auto}
.ls{background:#fff;border-radius:26px;margin-top:22px;padding:8px 32px}
.r{padding:10px 0 11px;border-bottom:2px solid #f3ebdf}.r:last-child{border:0}
.a{display:flex;align-items:baseline;gap:14px;white-space:nowrap;line-height:40px;height:40px}.a strong{font-size:33px;font-weight:900}.a code{font-family:"JetBrains Mono";font-size:20px;color:#9b8f81}.a em{font-style:normal;margin-left:auto;font-size:24px;color:#80766a}
.d{font-size:28px;line-height:36px;color:#4a443c;white-space:nowrap}
</style>'''
pg=[]
def P(h,st=''): pg.append((h,st))
P(f'''<div style="margin-top:150px;font-size:38px;font-weight:700;color:#ffb48f">今天聊一个新话题</div>
<h1 style="font-size:150px;font-weight:900;line-height:1.12;margin-top:20px">认识一下<br>Claude</h1>
<div style="font-size:46px;font-weight:700;line-height:1.5;margin-top:36px">会聊天，也会干活的 AI 助手</div>
<div style="font-size:31px;color:#cbbfb0;margin-top:10px">클로드 알아보기: 대화도 하고 일도 하는 AI</div>
<div style="margin-top:auto;margin-bottom:60px;border-top:3px solid #5a5249;padding-top:34px;font-size:36px;line-height:1.85">1　Claude 是什么？<br>2　什么叫「技能」？<br>3　我平时怎么用它<br>4　怎么开始，要注意什么<br>5　全部技能清单（{N}个）</div>''','background:#26231f;color:#fff')
P('''<h2>Claude 是什么？</h2><div class="ko">클로드가 뭐예요?</div>
<div class="lead">美国公司 Anthropic 做的 AI 助手。<br>和豆包、DeepSeek、ChatGPT 是<b>同一类</b>东西。</div>
<div class="box dark"><h3>它能做什么？</h3><p>聊天、翻译、写文章、看图片、查资料，<br>还能直接做出 PPT、Word、表格、网页和视频。</p></div>
<div class="lead" style="font-weight:900;margin-top:36px">把它想成一个<b>新来的实习生</b>：</div>
<table><tr><td>Claude</td><td>很聪明的实习生，但是不了解你</td></tr>
<tr><td>提示词</td><td>你给他布置的任务<small>说得越清楚，做得越好 · 프롬프트</small></td></tr>
<tr><td>技能</td><td>给他看的工作手册<small>照着手册做，不用每次重新教 · 스킬</small></td></tr>
<tr><td>连接器</td><td>给他的门禁卡<small>让他能用日历、文档等软件 · 커넥터</small></td></tr>
<tr><td>记忆文件</td><td>他的笔记本<small>记住你的习惯和决定 · 기억 파일</small></td></tr></table>''')
P('''<h2>什么叫「技能」？</h2><div class="ko">스킬(Skill)이 뭐예요?</div>
<div class="lead">技能就像<b>菜谱</b>。<br>Claude 本来就会做饭，有了菜谱，<br>就能每次都做出<b>你喜欢的味道</b>。</div>
<div class="box"><h3>😐 没有技能</h3><p>「帮我写个标题。」<br>→ 每次都要重新解释：给谁看、多少字、什么风格。</p></div>
<div class="box"><h3>😎 有了技能</h3><p>「用竞技场写个标题。」<br>→ 它自己知道规则：写5版、打分、选出冠军。</p></div>
<div class="box dark"><h3>技能里面是什么？</h3><p>其实就是一个文件夹。最重要的是一份<b>说明书</b>，用普通的话写着：什么时候用、按什么步骤做、不能做什么。</p><p style="margin-top:16px">所以<b>不会写代码，也能做技能</b>。</p></div>''')
P('''<h2>我平时怎么用它？</h2><div class="ko">저는 이렇게 써요</div>
<div class="box"><h3>🏟️ 点子竞技场 <span style="font-size:26px;color:#9b8f81">arena</span></h3><p>5个「写手」各写一版标题，按100分打分，<br>最后只留下冠军。</p></div>
<div class="box"><h3>⚖️ AI 法庭 <span style="font-size:26px;color:#9b8f81">court</span></h3><p>一个说「这个点子不行」，一个说「行」，<br>陪审员投票，法官写判决。<br>好处：它不会只说<b>好听的话</b>。</p></div>
<div class="box"><h3>🎬 剪视频 <span style="font-size:26px;color:#9b8f81">gh-video</span></h3><p>视频用手机拍，它帮我剪、加字幕、加音效。<br>最近一条10秒的视频，约13小时有<b>1.8万播放</b>。</p></div>
<div class="box"><h3>🇰🇷 做韩语卡片</h3><p>我出韩语句子和想法，它排版、配谐音、检查错误。</p></div>
<div class="box dark"><p style="margin:0">但是，<b>最后做决定的是我</b>。<br>它写错过，我也改过它很多次。</p></div>''')
P('''<h2>怎么开始？</h2><div class="ko">어떻게 시작해요?</div>
<div class="box"><h3>① 打开技能</h3><p>设置里打开「代码执行和文件创建」，再到「自定义 → 技能」里打开想用的。菜单名字可能会变。</p></div>
<div class="box"><h3>② 直接说你想做什么</h3><p>不用背技能的名字，它会自己判断用哪个。</p></div>
<div class="box"><h3>③ 不满意，就继续改</h3><p>「太长了」「再有趣一点」「像朋友说话那样」。</p></div>
<div class="lead" style="font-weight:900;margin-top:32px">好的提示词 ＝ <b>背景 ＋ 任务 ＋ 要求</b></div>
<table><tr><td>😐 一般</td><td>帮我写自我介绍。</td></tr>
<tr><td>😎 更好</td><td>我是大学生，学了三个月韩语。<small>背景 · 배경</small>帮我写一段韩语自我介绍。<small>任务 · 할 일</small>5句话，用简单的词，每句加中文意思。<small>要求 · 조건</small></td></tr></table>''')
P('''<h2>要注意什么？</h2><div class="ko">주의할 점</div>
<div class="box"><h3>🤥 它也会说错</h3><p>而且说错的时候也很自信。数字、日期、新闻、考试答案，一定要自己再查一遍。</p></div>
<div class="box"><h3>🔒 不要发隐私</h3><p>身份证、密码、银行卡、别人的照片和聊天记录，都不要随便发给 AI。</p></div>
<div class="box"><h3>📦 别人做的技能，先看再装</h3><p>不认识的人做的技能，先看里面写了什么。</p></div>
<div class="box"><h3>📚 不要让它替你学习</h3><p>别说「帮我写作业」，<br>说「<b>告诉我哪里错了，为什么错</b>」。</p></div>
<div class="box dark"><h3>🌏 在中国能用吗？</h3><p>Claude 的官方支持地区里<b>没有中国大陆</b>。<br>不过今天学的提问方法，用在豆包、Kimi、DeepSeek 上也一样有用。</p></div>''')
first=True
parts=[]
for e,z,k,rows in G:
    parts.append((e,z,k,rows))
LIM=1295;pages=[];cur=[];h=0
for e,z,k,rows in parts:
    rest=rows;t=z
    while rest:
        fit=int((LIM-h-(150 if cur else 116))//99)
        if fit<len(rest) and fit<3: pages.append(cur);cur=[];h=0;continue
        n=min(fit,len(rest))
        if 0<len(rest)-n<3: n=len(rest)-3
        cur.append((e,t,k,rest[:n]));h+=(150 if h else 116)+n*99
        rest=rest[n:];t=z+'（续）'
        if rest: pages.append(cur);cur=[];h=0
pages.append(cur)
for q in pages:
    P(''.join(f'<div{" style=margin-top:34px" if i else ""}><div class="hd"><i>{e}</i><h2>{t}</h2><div class="ko">{k}</div></div><div class="ls">'+''.join(f'<div class="r"><div class="a"><strong>{n}</strong><code>{d}</code><em>{o}</em></div><div class="d">{s}</div></div>' for d,n,s,o in c)+'</div></div>' for i,(e,t,k,c) in enumerate(q)))
W=[("인공지능","人工智能","因公机能","in-gong-ji-neung"),("대화","对话","呆花","dae-hwa"),("준비","准备","准比","jun-bi"),("명령","命令","命宁","myeong-nyeong"),("정리","整理","炯尼","jeong-ni")]
P('''<h2>顺便学5个韩语词</h2><div class="ko">오늘의 한국어: AI 단어 5개</div>
<div class="lead">韩语里很多词来自汉字，<br>所以听起来有点像中文。<b>先读一读，再猜意思！</b></div>
<table>'''+''.join(f'<tr><td style="line-height:1.2;padding:12px 26px;font-size:54px;color:#26231f;font-family:Noto Sans KR">{a}<small style="font-weight:500;line-height:1.1">{r}</small></td><td style="font-size:36px">读音：{c}</td><td style="font-size:44px;font-weight:900">{b}</td></tr>' for a,b,c,r in W)+'''</table>
<div class="box dark" style="padding:18px 34px;margin-top:18px"><h3 style="font-family:'Noto Sans KR'">클로드, 이거 정리해 줘!</h3><p>Claude，帮我整理一下这个！</p></div>
<div class="lead" style="margin-top:18px;line-height:1.4;font-weight:900">💬 讨论：如果你有一个 AI 助手，<br>你最想让它帮你做什么？</div>''')
T=len(pg)
open('i.html','w').write(S+''.join(f'<div class="p" style="{s}">{h}'+('' if i==0 else f'<div class="ft"><span>认识一下 Claude</span><span>{i+1} / {T}</span></div>')+'</div>' for i,(h,s) in enumerate(pg)))
open('r.js','w').write('''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});await p.goto('file://'+__dirname+'/i.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
console.log(await p.evaluate(()=>{const o=[];document.querySelectorAll('.p').forEach((e,i)=>{const t=e.getBoundingClientRect().top;let m=0;e.querySelectorAll(':scope>*:not(.ft)').forEach(c=>m=Math.max(m,c.getBoundingClientRect().bottom-t));o.push((i+1)+':'+Math.round(m))});document.querySelectorAll('.a,.d').forEach(e=>{if(e.scrollWidth>e.clientWidth+1)o.push('WIDE '+e.innerText)});return o.join(' ')}));
await p.pdf({path:'认识Claude_上课资料.pdf',width:'1080px',height:'1440px',printBackground:true});await b.close()})()''')
subprocess.run(['node','r.js'])
subprocess.run('rm -f v-*;pdfinfo *.pdf|grep -E "Pages|size";pdftoppm -r 40 -png *.pdf v;montage v-*.png -tile 6x -geometry +8+8 sheet.png',shell=True)
