CSS='''<meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700;900&family=Noto+Sans+KR:wght@400;500;700;900&family=Black+Han+Sans&family=Noto+Sans:wght@400;500&display=block" rel="stylesheet"><style>
@page{size:1080px 1440px;margin:0}*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"Noto Sans KR","Noto Sans SC","Noto Color Emoji";color:#1f2a38;width:1080px;word-break:keep-all}
.z{font-family:"Noto Sans SC","Noto Sans KR","Noto Color Emoji"}
.p{width:1080px;height:1440px;padding:52px 60px 84px;position:relative;overflow:hidden;background:#f6f3ec;page-break-after:always;display:flex;flex-direction:column}
.p:last-child{page-break-after:auto}.dk{background:#14213a;color:#fff}
.ft{position:absolute;left:60px;right:60px;bottom:26px;font-size:21px;color:#8b8a84;display:flex;justify-content:space-between}
.lv{display:flex;align-items:center;gap:18px}.lv b{background:var(--c);color:#fff;font-size:29px;font-weight:900;border-radius:12px;padding:4px 18px 7px;white-space:nowrap}.lv i{font-style:normal;font-size:24px;color:#8b8a84;margin-left:auto;white-space:nowrap}
.bar{display:flex;gap:6px;flex:0 0 280px}.bar u{height:12px;flex:1;border-radius:6px;background:#e0dace}.bar u.on{background:var(--c)}
h2{font-size:54px;font-weight:900;line-height:1.2;margin-top:12px;letter-spacing:-1.5px}h2 em,.hl{font-style:normal;color:var(--c)}
.sub{font-size:27px;line-height:1.42;margin-top:4px;color:#565c66;font-weight:500}
.g{flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:13px;margin-top:16px}
.card{background:#fff;border-radius:24px;padding:16px 28px 19px}.card h3{font-size:30px;font-weight:900;line-height:1.38}.card p,.card li{font-size:27px;line-height:1.52;margin-top:3px}
.tint{background:var(--t)}.ink{background:#14213a;color:#fff}.ink .hl{color:#ffd25e}
.go{border:3px dashed var(--c);border-radius:24px;padding:13px 26px 16px;font-size:27px;line-height:1.5}
table{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border-radius:24px;overflow:hidden}td,th{padding:10px 20px;font-size:26px;line-height:1.38;border-bottom:2px solid #eee8db;text-align:left;vertical-align:middle}tr:last-child td{border:0}th{background:var(--c);color:#fff;font-size:25px;font-weight:900}td:first-child{font-weight:900}
.nw{white-space:nowrap}.sm{font-size:22.5px;color:#7a7c80;font-weight:500}
.read p{font-size:29px;line-height:1.72;margin-bottom:9px}.read u{text-decoration:none;font-weight:900;color:var(--c)}
.bl{display:inline-block;border-bottom:3px solid #1f2a38;min-width:170px;height:1.05em}
.o{color:#1c7d4d;font-weight:900}.x{color:#c93a3a;font-weight:900}
.a,.b{max-width:830px;font-size:28.5px;line-height:1.45;padding:11px 24px 14px;border-radius:24px;width:fit-content}.a{background:#fff;border:3px solid #e6dfd1;border-bottom-left-radius:6px}.b{background:var(--c);color:#fff;border-bottom-right-radius:6px;margin-left:auto}
.s{background:#ffe9a3;border-radius:8px;padding:0 8px 2px;color:#1f2a38}
.py{color:#7a7c80;font-size:.86em}
</style>'''
C=['#c8372d','#1d6b57','#2f5fb3','#b0651a','#7a4a9e','#14213a']
T=['#fbe5e0','#dcefe7','#e1eafa','#fbead3','#efe4f7','#e2e6ee']
z=lambda s:f'<span class="z" lang="zh-CN">{s}</span>'
class Doc:
    def __init__(s,foot,steps): s.pg=[];s.foot=foot;s.steps=steps
    def P(s,h,step=0,tag='',right='',c=0,dk=False):
        bar=('<div class="bar">'+''.join(f'<u class="{"on" if i<step else ""}"></u>' for i in range(s.steps))+'</div>') if step else ''
        top=f'<div class="lv"><b>{tag}</b>{bar}<i>{right}</i></div>' if tag else ''
        s.pg.append(f'<div class="p{" dk" if dk else ""}" style="--c:{C[c]};--t:{T[c]}">{top}{h}')
    def save(s,f):
        n=len(s.pg);open(f,'w').write(CSS+''.join(h+f'<div class="ft"><span>{s.foot}</span><span>{i} / {n}</span></div></div>' for i,h in enumerate(s.pg,1)))
