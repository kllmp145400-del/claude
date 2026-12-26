#!/usr/bin/env python3
"""사진 + 담백한 한두 줄(1080x1440). 사진은 자르지 않고 통째로, 글은 사진 위쪽 빈자리에(글씨·얼굴 안 가림).
python3 build.py <목록.json> <출력폴더>
목록.json = [{"out":"1_이름","photo":"경로","lines":["첫 줄","둘째 줄"]}, ...]   lines가 비면 사진만 3:4로"""
import sys, os, json, base64, subprocess, cv2
spec, OUT = json.load(open(sys.argv[1])), sys.argv[2]; os.makedirs(OUT, exist_ok=True)
W, H, TOP, BOT = 1080, 1440, 56, 24
CSS = """@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
@import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&display=swap');
*{margin:0;box-sizing:border-box}body{width:1080px;height:1440px;background:#1b1a19;color:#fff;font:400 54px/1.4 'LXGW WenKai Screen','Gowun Dodum';text-align:center;overflow:hidden}
.c{padding-top:%dpx;height:VHpx}img{display:block;margin:0 auto;border-radius:14px}""" % TOP
jobs = []
for s in spec:
    im = cv2.imread(s['photo']); h, w = im.shape[:2]; n = len(s['lines'])
    ch = 0 if n == 0 else TOP + int(54 * 1.4 * n) + 34
    box = (W, H) if n == 0 else (W - 40, H - ch - BOT)
    k = min(box[0] / w, box[1] / h); pw, ph = round(w * k), round(h * k)
    off = int(max(0, H - ch - ph - BOT) * .42) if n else 0      # 가로 사진은 글+사진을 가운데 가까이로 내림(아래만 비지 않게)
    u = 'data:image/jpeg;base64,' + base64.b64encode(cv2.imencode('.jpg', cv2.resize(im, (pw * 2, ph * 2), interpolation=cv2.INTER_AREA if k < .5 else cv2.INTER_CUBIC), [cv2.IMWRITE_JPEG_QUALITY, 94])[1]).decode()
    jobs.append({'out': f"{OUT}/{s['out']}.jpg", 'html': f"<style>{CSS.replace('VH', str(ch + off)).replace(f'padding-top:{TOP}px', f'padding-top:{TOP + off}px')}</style><div class=c>{'<br>'.join(s['lines'])}</div><img src='{u}' width={pw} height={ph}>"})
json.dump(jobs, open(f'{OUT}/jobs.json', 'w'))
subprocess.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
if(!await p.evaluate(()=>document.fonts.check("50px 'LXGW WenKai Screen'",'中文')))throw 'font';await p.screenshot({path:j.out,type:'jpeg',quality:95});}await b.close()})()""", f'{OUT}/jobs.json'], check=True)
os.remove(f'{OUT}/jobs.json')
