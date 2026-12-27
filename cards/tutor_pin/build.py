#!/usr/bin/env python3
"""샤오홍슈 과외 고정 글 사진 4장(1080x1440) = 진짜 수업 사진 + 담백한 한두 줄.
1장(표지)은 프로필에서 왼쪽 위(가로 5~32%, 세로 4~12%)를 「상단 고정」 딱지가 가리므로 큰 글씨는 y 200 아래에, 작은 첫 줄은 가로 337px부터.
2~4장은 cards/photo_lines로 사진을 자르지 않고 통째로 씀(12/24 사용자: 컴퓨터 사진 자르지 않기).
python3 build.py <수업 사진 폴더(lessoncafe)> <출력폴더>"""
import sys, os, json, base64, subprocess, cv2
SRC, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)
LINES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'photo_lines', 'build.py')
spec = [{'out': o, 'photo': f'{SRC}/{f}', 'lines': [t]} for o, f, t in [
    ('2_上课做的题', '4_电脑_原图_3x4.jpg', '上课的时候，会做这样的题'),
    ('3_画给你看', '2_本子_3x4.jpg', '听不懂的话，我就画给你看'),
    ('4_在哪儿上课', '3_咖啡_3x4.jpg', '可以线上，也可以在成都见面上课')]]
json.dump(spec, open(f'{OUT}/spec.json', 'w'), ensure_ascii=False)
subprocess.run([sys.executable, LINES, f'{OUT}/spec.json', OUT], check=True); os.remove(f'{OUT}/spec.json')

PY = 416                                                     # 표지: 사진이 시작하는 높이, 사진은 위에서부터 가로 꽉 차게
im = cv2.imread(f'{SRC}/1_课本拼音_3x4.jpg'); h, w = im.shape[:2]; c = im[:round(w * (1440 - PY) / 1080)]
u = 'data:image/jpeg;base64,' + base64.b64encode(cv2.imencode('.jpg', c, [cv2.IMWRITE_JPEG_QUALITY, 96])[1]).decode()
html = f"""<style>@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1440px;background:#1b1a19;color:#fff;font-family:'LXGW WenKai Screen';text-align:center;overflow:hidden;position:relative}}
.t{{position:absolute;left:0;top:146px;width:1080px;line-height:1.32}}img{{position:absolute;left:0;top:{PY}px;width:1080px;height:{1440 - PY}px;display:block}}</style>
<div class=t><div style="font-size:58px">首尔来的金叫焕</div><div style="font-size:92px">在成都教一对一韩语</div></div><img src='{u}'>"""
open(f'{OUT}/c.html', 'w').write(html)
subprocess.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
await p.setContent(fs.readFileSync(process.argv[1],'utf8'),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
if(!await p.evaluate(()=>document.fonts.check("50px 'LXGW WenKai Screen'",'中文')))throw 'font';await p.screenshot({path:process.argv[2],type:'jpeg',quality:95});await b.close()})()""",
    f'{OUT}/c.html', f'{OUT}/1_封面.jpg'], check=True)
os.remove(f'{OUT}/c.html')
