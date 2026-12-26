#!/usr/bin/env python3
"""「왜 金叫焕으로 바꿨나」: 진짜 댓글 캡처 3장 + 담백한 자막(1080x1440). 다른 사람 이름은 흐리게.
python3 build.py <캡처1> <캡처2> <캡처3> <출력폴더>"""
import sys, os, base64, cv2, json, subprocess
A, B, C = [cv2.imread(p) for p in sys.argv[1:4]]; OUT = sys.argv[4]
os.makedirs(OUT, exist_ok=True)
K = 1179/923
def row(im, x0, y0, y1, hide=None):
    im = im.copy()
    if hide:
        a, b, c, d = [int(v*K) for v in hide]           # x0,x1,y0,y1 이름 자리
        r = im[c:d, a:b]; s = cv2.resize(r, (max(1, (b-a)//22), 2), interpolation=cv2.INTER_AREA)
        im[c:d, a:b] = cv2.GaussianBlur(cv2.resize(s, (b-a, d-c), interpolation=cv2.INTER_LINEAR), (0, 0), 6)
    r = im[int(y0*K):int(y1*K), int(x0*K):int(800*K)]
    return 'data:image/png;base64,' + base64.b64encode(cv2.imencode('.png', r)[1]).decode(), (800-x0)*K*1.2
cards = [
 ('1_为什么改名', ['我为什么改名叫金叫焕'], [
    row(A, 132, 496, 656, (138, 340, 502, 540)), row(A, 198, 678, 838)], ['我信了']),
 ('2_马上改了', ['然后我马上改了名字'], [
    row(A, 198, 1762, 1920, (500, 560, 1767, 1804)),
    row(B, 198, 1068, 1226, (204, 402, 1072, 1108)), row(B, 198, 1430, 1588, (204, 458, 1434, 1470))], []),
 ('3_不改了', ['有人告诉我，这是谐音梗'], [
    row(C, 198, 518, 676, (204, 354, 520, 558)), row(C, 198, 1060, 1218, (204, 354, 1063, 1100))],
    ['第一句：不是的哥哥，这名字是谐音梗', '第二句：大喊大叫＝惊叫唤', '', '不过我很喜欢，不改了']),
]
CSS = """@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
*{margin:0;box-sizing:border-box}body{width:1080px;height:1440px;background:#1b1a19;color:#fff;font:400 54px/1.5 'LXGW WenKai Screen';
display:flex;flex-direction:column;align-items:center;padding-top:%dpx;text-align:center}
h1{font:400 72px/1.4 'LXGW WenKai Screen';margin-bottom:64px}
.b{background:#fff;border-radius:26px;padding:26px 30px 18px 10px;width:1000px;display:flex;flex-direction:column;align-items:flex-end;gap:14px;overflow:hidden}
.b img{display:block}.e{margin-top:52px;font-size:50px}.e div:empty{height:30px}"""
jobs = []
for (n, top, rows, end), pad in zip(cards, (250, 190, 150)):
    im = ''.join(f"<img src='{u}' style='width:{w*960/max(x for _, x in rows):.0f}px'>" for u, w in rows)
    jobs.append({'out': f'{OUT}/{n}.jpg', 'html': f"<style>{CSS % pad}</style><h1>{'<br>'.join(top)}</h1><div class=b>{im}</div><div class=e>{''.join(f'<div>{t}</div>' for t in end)}</div>"})
json.dump(jobs, open(f'{OUT}/jobs.json', 'w'))
subprocess.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[1]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const j of jobs){await p.setContent(j.html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
if(!await p.evaluate(()=>document.fonts.check("50px 'LXGW WenKai Screen'",'名字')))throw 'font';
console.log(j.out.split('/').pop(), await p.evaluate(()=>Math.round(document.querySelector('.e').getBoundingClientRect().bottom)));
await p.screenshot({path:j.out,type:'jpeg',quality:95});}await b.close();})();
""", f'{OUT}/jobs.json'], check=True)
os.remove(f'{OUT}/jobs.json')
