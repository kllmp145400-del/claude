#!/usr/bin/env python3
"""크리스마스 술집 글: 사진 5장 + 담백한 한두 줄 자막(1080x1440).
python3 build.py <사진폴더: p1~p4.jpg, dog.png> <출력폴더>"""
import sys, os, base64, cv2
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1440

p1 = cv2.imread(f'{SRC}/p1.jpg'); p2 = cv2.imread(f'{SRC}/p2.jpg')
p3 = cv2.imread(f'{SRC}/p3.jpg'); p4 = cv2.imread(f'{SRC}/p4.jpg'); dog = cv2.imread(f'{SRC}/dog.png')
p4 = p4[60:60+1880, 0:1410]                       # 오른쪽 QR 잘라냄
shots = [                                            # 첫 장 = 제일 눈에 띄는 체리 칵테일(12/26 저녁 바꿈)
  ('1_送我两杯',   p2,  ['圣诞节，一个人去酒吧，点了一杯', '调酒师又送了我两杯']),
  ('2_调酒师',     p1,  ['对了，调酒师是美女']),
  ('3_期待',       p3,  ['我可以期待一下吗？']),
  ('4_鹿角发夹',   p4,  ['在另一个地方，收到了鹿角发夹']),
  ('5_小狗玩偶',   dog, ['还有一只小狗玩偶', '这个圣诞节，过得很幸福']),
]
CSS = """@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
*{margin:0}body{width:1080px;height:1440px;position:relative;overflow:hidden;background:#000}
img{width:1080px;height:1440px;object-fit:cover;display:block}
.c{position:absolute;left:0;right:0;bottom:252px;text-align:center;color:#fff;font:400 54px/1.45 'LXGW WenKai Screen';
text-shadow:0 0 3px rgba(0,0,0,.9),0 2px 10px rgba(0,0,0,.85),0 0 34px rgba(0,0,0,.75)}"""
import json, subprocess
jobs = []
for name, im, lines in shots:
    cv2.imwrite(f'{OUT}/raw_{name}.jpg', cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 96])
    u = 'data:image/jpeg;base64,' + base64.b64encode(cv2.imencode('.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 97])[1]).decode()
    jobs.append({'out': f'{OUT}/{name}.jpg', 'html': f"<style>{CSS}</style><img src='{u}'><div class=c>{'<br>'.join(lines)}</div>"})
json.dump(jobs, open(f'{OUT}/jobs.json', 'w'))
subprocess.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[1]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const j of jobs){await p.setContent(j.html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
if(!await p.evaluate(()=>document.fonts.check("50px 'LXGW WenKai Screen'",'圣诞')))throw 'font';
await p.screenshot({path:j.out,type:'jpeg',quality:95});}await b.close();})();
""", f'{OUT}/jobs.json'], check=True)
os.remove(f'{OUT}/jobs.json')
