#!/usr/bin/env python3
"""「왜 金叫焕으로 바꿨나」: 댓글 캡처 원본 그대로(빠진 댓글 없이, 좌우 안 자름) 이야기 순서로 5장 + 자막(1080x1440).
python3 build.py <캡처1> <캡처2> <캡처3> <출력폴더>"""
import sys, os, base64, cv2, json, subprocess, numpy as np
A, B, C = [cv2.imread(p) for p in sys.argv[1:4]]; OUT = sys.argv[4]
os.makedirs(OUT, exist_ok=True)
K = 1179/923
def cut(im, y0, y1): return im[round(y0*K):round(y1*K)]
pages = [   # 12/26 사용자: 좀 재밌고 자극적으로 → 진짜 댓글에 있는 것만으로 이야기(3564 좋아요, 听话, 다음 날에야 알려 줌)
 ('1_看着我改名', '3564个人，看着我改了名字', [cut(A, 480, 1211)], ['最后一句：我要改名字']),
 ('2_真的改了', '然后，我真的改了', [cut(A, 1210, 1934), cut(B, 696, 877)], []),
 ('3_夸我听话', '他们还夸我听话', [cut(B, 872, 1776)], ['第一句：谢谢你告诉我']),
 ('4_说了实话', '第二天，终于有人说了实话', [cut(C, 500, 1230)], ['第一句：哥哥，这个名字是谐音梗', '最后一句：大喊大叫＝惊叫唤']),
 ('5_算了', '算了，不改了', [cut(C, 1228, 1952)], ['来跟我说话的人，真的变多了']),
]
CSS = """@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
*{margin:0;box-sizing:border-box}body{width:1080px;height:1440px;background:#1b1a19;color:#fff;
display:flex;flex-direction:column;align-items:center;text-align:center;font:400 44px/1.45 'LXGW WenKai Screen'}
h1{font:400 66px/1.3 'LXGW WenKai Screen';margin-bottom:34px}
img{width:980px;border-radius:26px;display:block}.e{margin-top:30px}"""
jobs = []
for n, top, parts, end in pages:
    im = np.vstack(parts); h = im.shape[0]*980/1179
    total = 86+34+h+(30+64*len(end) if end else 0)
    pad = max(56, (1230-total)/2+20)                 # 더우인 글에 가려지는 아래쪽은 비움
    u = 'data:image/png;base64,' + base64.b64encode(cv2.imencode('.png', im)[1]).decode()
    jobs.append({'out': f'{OUT}/{n}.jpg', 'html': f"<style>{CSS}body{{padding-top:{pad:.0f}px}}</style><h1>{top}</h1><img src='{u}'><div class=e>{'<br>'.join(end)}</div>"})
json.dump(jobs, open(f'{OUT}/jobs.json', 'w'))
subprocess.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[1]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const j of jobs){await p.setContent(j.html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
if(!await p.evaluate(()=>document.fonts.check("50px 'LXGW WenKai Screen'",'名字')))throw 'font';
console.log(j.out.split('/').pop(), await p.evaluate(()=>['img','.e'].map(s=>Math.round(document.querySelector(s).getBoundingClientRect().bottom))+''));
await p.screenshot({path:j.out,type:'jpeg',quality:95});}await b.close();})();
""", f'{OUT}/jobs.json'], check=True)
os.remove(f'{OUT}/jobs.json')
