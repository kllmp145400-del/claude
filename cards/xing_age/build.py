#!/usr/bin/env python3
"""담백한 표 카드 2종(1080x1440). python3 build.py <출력폴더> [태어난 해, 기본 2000]
姓1·姓2·姓3 = 你的姓，韩语怎么读 / 年龄 = 我26岁，今天28岁了(1월 1일에만 맞는 글)
더우인: 중요한 글씨는 x 40~930, y 1190 위. 표는 좌우 여백이 같게 가운데 780px 안에만."""
import sys, os, json, subprocess
OUT = sys.argv[1]; BORN = int(sys.argv[2]) if len(sys.argv) > 2 else 2000; os.makedirs(OUT, exist_ok=True)
# 같은 줄 = 한국어 읽기가 같은 성씨. 한자음은 표로 대조함(沈 심·金 김은 성씨로 쓸 때의 읽기)
X1 = '王汪왕旺 李이一 张蒋장章 刘유U 陈秦진今 杨梁양阳 黄황皇 赵曹조走 吴오欧 周朱주珠 徐서瑟 孙손孙 马마妈 胡호侯 郭곽瓜 何夏贺하哈 林任임音 高顾고勾 罗나娜 郑程丁정正 谢史사撒 宋송松 唐당当 许허喝 韩한汉 余吕黎여哟 苏邵소搜 田钱전真'
X2 = '邓등灯 冯풍捧 彭팽烹 曾증增 董동冬 潘반班 袁원温 蔡채猜 于우乌 杜두嘟 魏韦위威 卢노诺 姚廖요优 沈심心 钟종中 江姜강刚 崔최催 谭담胆 方방帮 白백掰 孟맹萌 邱구谷 侯후胡 尹윤云 金김Kim 龙용永 雷뇌内 毛모某 龚孔공工 熊웅嗡 陶도豆 戴代대带'
STAR = [('周杰伦', '주걸륜', '珠 勾 轮'), ('刘德华', '유덕화', 'U 都 夸'), ('成龙', '성룡', '僧 浓'), ('周星驰', '주성치', '珠 僧 七'),
        ('李小龙', '이소룡', '一 搜 龙'), ('张国荣', '장국영', '章 古 哥英'), ('梁朝伟', '양조위', '阳 走 威'), ('周润发', '주윤발', '珠 云 巴儿')]
CSS = """@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
@import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&display=swap');
*{margin:0;box-sizing:border-box}body{width:1080px;height:1440px;background:#1b1a19;color:#fff;font:400 40px/1.25 'LXGW WenKai Screen';text-align:center;position:relative}
p,h1{position:absolute;left:0;right:0;white-space:nowrap}p{color:#b9b0a5;font-size:36px}h1{font-weight:400;font-size:92px;line-height:1.15}
.g{position:absolute;left:150px;width:780px;display:grid;grid-auto-flow:column;column-gap:60px;text-align:left}
.r{display:flex;align-items:center;border-top:1.5px solid #3d3935;white-space:nowrap}
.r b{font-weight:400}.k{font-family:'Gowun Dodum';color:#f3d27a}.r i{font-style:normal;color:#a59d93}
.x b{width:188px;font-size:47px;letter-spacing:11px}.x .k{width:92px;font-size:47px;letter-spacing:0}.x i{font-size:35px;flex:1;text-align:right;padding-right:10px}
.s b{width:262px;font-size:52px}.s .k{width:300px;font-size:52px}.s i{font-size:38px}
.a b{width:210px;font-size:46px}.a .k{width:112px;font-size:50px;font-family:inherit}.a i{font-size:34px;margin-left:4px}.a .me b,.a .me i{color:#fff}
.q{color:#fff;font-size:52px}"""
def p(y, t, css=''): return f'<p style="top:{y}px;{css}">{t}</p>'
def h(y, t, css=''): return f'<h1 style="top:{y}px;{css}">{t}</h1>'
def xing(s, y, rh):
    R = []
    for w in s.split():
        k = next(c for c in w if '가' <= c <= '힣'); a, b = w.split(k); R.append(f'<div class=r><b>{a}</b><b class=k>{k}</b><i>{b}</i></div>')
    n = -(-len(R) // 2)
    return f'<div class="g x" style="top:{y}px;grid-template-rows:repeat({n},{rh}px);grid-template-columns:1fr 1fr">' + ''.join(R) + '</div>'
SIGN = p(1318, '—金叫焕—', 'font-size:42px')
age = lambda y: 2028 - y                      # 2027년 1월 1일의 한국식 나이 = 2027 - 태어난 해 + 1
years = range(1988, 2012)
pages = {
 '姓1': p(58, '金叫焕是你们给我取的名字，这次我来念你们的姓', 'font-size:37px') + h(120, '你的姓，韩语怎么读') + p(243, '写在一起的姓，在韩国念起来一样', 'color:#f3d27a') + xing(X1, 302, 58) + p(1136, '没找到？下一张还有37个姓') + SIGN,
 '姓2': h(66, '还有这些姓', 'font-size:80px') + p(168, '姓胡的念「侯」，姓侯的念「胡」，正好反过来', 'color:#f3d27a') + xing(X2, 232, 56) + p(1141, '还没找到？写在评论区') + SIGN,
 '姓3': h(66, '他们在韩国，叫这个名字', 'font-size:74px') + '<div class="g s" style="top:196px;grid-template-rows:repeat(8,84px)">' + ''.join(f'<div class=r><b>{a}</b><b class=k>{k}</b><i>{b}</i></div>' for a, k, b in STAR) + '</div>'
   + '<div class="g s" style="top:906px"><div class=r style="border:0"><b>金叫焕</b><b class=k>김규환</b><i>Kim Q 欢</i></div></div>' + p(986, '你们给我取的名字，在韩国很普通') + p(1096, '你姓什么？', 'color:#fff;font-size:62px') + SIGN,
 '年龄': p(58, '韩国的老算法：每年1月1日，大家一起长一岁', 'font-size:38px') + h(124, f'我{2026-BORN}岁，今天{age(BORN)}岁了') + p(250, '昨天出生的宝宝，今天就2岁了', 'color:#f3d27a;font-size:42px')
   + '<div class="g a" style="top:330px;grid-template-rows:repeat(12,58px);grid-template-columns:1fr 1fr">' + ''.join(f'<div class="r{" me" if y == BORN else ""}"><b>{y}年</b><b class=k>{age(y)}岁</b>{"<i>我</i>" if y == BORN else ""}</div>' for y in years) + '</div>'
   + p(1052, '和你们的虚岁差不多，只是不用等到过年') + p(1112, '你变成几岁了？', 'color:#fff;font-size:58px') + p(1218, '法律从2023年起只算周岁，聊天时还是有人这么算', 'font-size:32px') + SIGN,
}
json.dump([{'out': f'{OUT}/{k}.jpg', 'html': f'<style>{CSS}</style>{v}'} for k, v in pages.items()], open(f'{OUT}/jobs.json', 'w'))
subprocess.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
if(!await p.evaluate(()=>{const s=document.body.innerText,z=(s.match(/[\u4e00-\u9fff]/g)||[]).join(''),k=(s.match(/[\uac00-\ud7a3]/g)||[]).join('');return document.fonts.check("40px 'LXGW WenKai Screen'",z)&&(!k||document.fonts.check("40px 'Gowun Dodum'",k))}))throw new Error('글씨체를 못 불러옴 '+j.out);
const bad=await p.evaluate(()=>{const o=[];const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(!n.data.trim()||n.parentElement.tagName=='STYLE')continue;const r=document.createRange();r.selectNodeContents(n);const q=r.getBoundingClientRect();
if(q.left<40||q.right>1040||(q.right>930&&q.bottom>620)||(q.bottom>1190&&!/金叫焕—|法律/.test(n.data)))o.push(n.data+' '+[q.left,q.top,q.right,q.bottom].map(Math.round))}
for(const r of document.querySelectorAll('.r'))if(r.scrollWidth>r.clientWidth+1)o.push('넘침 '+r.textContent);return o});
console.log(j.out.split('/').pop(), bad.length?bad:'글씨 자리 괜찮음');await p.screenshot({path:j.out,type:'jpeg',quality:95});}await b.close()})()""", f'{OUT}/jobs.json'], check=True)
