#!/usr/bin/env python3
"""「왜 金叫焕으로 바꿨나」 (12/26 저녁, 사용자가 말해 준 진짜 이야기): 작문 끝 서명 → 댓글 → 바로 바꿈 → 친구가 뜻을 알려 줌 → 너희가 웃으면 됐어.
댓글 캡처는 원본 그대로(빠진 댓글 없음, 좌우 안 자름). 1080x1440
python3 build.py <캡처1> <캡처2> <캡처3> <작문 사진> <출력폴더>"""
import sys, os, base64, cv2, json, subprocess, numpy as np
A, B, C, HAND = [cv2.imread(p) for p in sys.argv[1:5]]; OUT = sys.argv[5]
os.makedirs(OUT, exist_ok=True)
K = 1179/923
def cut(im, y0, y1): return im[round(y0*K):round(y1*K)]
def sig(im): h = im.shape[0]; return im[int(h*.757):int(h*.926)]        # 「拜托给我联系吧!!! / 非常谢谢你 —金石焕—」 두 줄
T, S = 'h1', 'p'                                                       # 큰 제목 / 작은 줄
pages = [
 ('1_真的改名了', 980, [(T, '因为这条评论，我真的改名了'), (S, '作文最后，我写的名字是金石焕'), sig(HAND), (S, '一位四川网友看到以后说'), cut(A, 480, 1019)]),
 ('2_立即执行', 870, [(T, '我立即执行'), (S, '第一句：我要改名字'), [cut(A, 1019, 1934), cut(B, 696, 877)]]),
 ('3_夸我听话', 980, [(T, '大家还夸我听话'), (S, '第一句：谢谢你告诉我'), cut(B, 872, 1776)]),
 ('4_才知道意思', 980, [(T, '嘴硬完才知道，意思是大喊大叫'), (S, '第一句：哥哥，这个名字是谐音梗<br>第二句是我嘴硬，其实我不知道<br>最后一句：四川话「惊叫唤」＝大喊大叫'), cut(C, 500, 1230)]),
 ('5_笑了就好', 980, [(T, '没关系，你们笑了就好'), cut(C, 1228, 1952), (S, '我是学中文的韩语老师<br>每周写一篇中文作文')]),
]
CSS = """@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
*{margin:0;box-sizing:border-box}body{width:1080px;height:1440px;background:#1b1a19;color:#fff;
display:flex;flex-direction:column;align-items:center;text-align:center;font:400 44px/1.45 'LXGW WenKai Screen'}
h1{font:400 66px/1.3 'LXGW WenKai Screen';margin-bottom:20px}img{border-radius:26px;display:block}
p{margin:14px 0 16px;color:#ded8cf}"""
jobs = []
for n, w, parts in pages:
    b = ''
    for x in parts:
        if isinstance(x, tuple): b += f'<{x[0]}>{x[1]}</{x[0]}>'; continue
        im = np.vstack(x) if isinstance(x, list) else x
        b += f"<img width={w} src='data:image/png;base64,{base64.b64encode(cv2.imencode('.png', im)[1]).decode()}'>"
    jobs.append({'out': f'{OUT}/{n}.jpg', 'html': f"<style>{CSS}</style><div id=b style='display:flex;flex-direction:column;align-items:center'>{b}</div>"})
json.dump(jobs, open(f'{OUT}/jobs.json', 'w'))
subprocess.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[1]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const j of jobs){await p.setContent(j.html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
if(!await p.evaluate(()=>document.fonts.check("50px 'LXGW WenKai Screen'",'名字')))throw 'font';
// 더우인 글에 가려지는 아래쪽(1200 아래)은 비우고, 그 위에서 가운데로
const h=await p.evaluate(()=>document.getElementById('b').getBoundingClientRect().height);
const pad=Math.max(52,(1250-h)/2+10);await p.evaluate(v=>{document.body.style.paddingTop=v+'px'},pad);
console.log(j.out.split('/').pop(),'bottom',Math.round(pad+h));
await p.screenshot({path:j.out,type:'jpeg',quality:95});}await b.close();})();
""", f'{OUT}/jobs.json'], check=True)
os.remove(f'{OUT}/jobs.json')
