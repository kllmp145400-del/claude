#!/usr/bin/env python3
"""독일 발음 수업 영상 v5 (12/26, 담백한 자막판: 도장·노란 띠·효과음 없음)
python3 build.py <옛 35초판 또는 원본.mp4> <작업폴더> <out.mp4>
옛판의 빨간 ??? 도장은 같은 장면의 도장 없는 배경으로 덮음(카메라 고정)."""
import sys, os, json, subprocess as sp, cv2, numpy as np
SRC, D, OUT = sys.argv[1:4]; os.makedirs(D, exist_ok=True)
W, H = 1080, 1920
STU = (124, 489)          # 옛판에서 학생 화면 y, 높이(아래 회색 줄은 뺌)
ME = 800                  # 옛판에서 내 화면 시작 y(위쪽 글자 겹친 줄은 뺌)
TY, SY, CY, MY = 84, 178, 667, 884     # 제목 / 학생 / 자막 띠 / 나
TITLE = '考学生，反被嫌弃发音😂'
SEG = [                   # (원본 시작, 끝, 자막)
 (0.90, 4.20, '韩语考试，我用中文读「德国」<small>录屏没有声音，可以看口型</small>'),
 (6.45, 9.95, '我读了8遍<br>学生一脸懵'),
 (9.95, 13.45, '学生问：是<k>독일</k>（德国）吗？'),
 (13.45, 16.45, '我说：这是考试<br>不能告诉你'),
 (16.45, 20.00, '学生说：你的发音<br>有点奇怪'),
 (22.30, 25.40, '我说：在这儿<br>我才是老师'),
 (25.40, 28.60, '德国，中文到底怎么读？'),
]
CSS = """@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
@import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Noto+Color+Emoji&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;font:400 60px/1.36 'LXGW WenKai Screen','Noto Color Emoji';text-align:center}
.t{position:absolute;left:0;right:0;top:%dpx;font-size:58px;line-height:72px}
.c{position:absolute;left:0;right:0;top:%dpx;height:%dpx;display:flex;align-items:center;justify-content:center}
small{display:block;font-size:42px;color:#c9c2b8;margin-top:6px}k{font-family:'Gowun Dodum';font-size:56px}""" % (TY, CY, MY - CY)

def frame(t):
    p = f'{D}/f_{t}.png'; sp.run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',SRC,'-frames:v','1',p], check=True); return cv2.imread(p)

def patch():
    """도장 자리(학생 화면 오른쪽)를 도장 없는 장면(10.6초)에서 떠 옴, 가장자리는 부드럽게"""
    a, b = frame(8.0), frame(10.6)
    red = (a[..., 2].astype(int) - a[..., 1] > 90) & (a[..., 2] > 170)
    red[:123] = False; red[621:] = False; red[:, :700] = False
    ys, xs = np.where(red); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    x0, y0, y1 = x0 - 14, y0 - 14, y1 + 14; x1 = W - 1
    al = np.zeros((H, W), np.float32); al[y0:y1 + 1, x0:x1 + 1] = 1
    al = cv2.GaussianBlur(al, (0, 0), 4); al[y0+10:y1-9, x0+10:] = 1
    cv2.imwrite(f'{D}/patch.png', np.dstack([b, (al * 255).astype(np.uint8)])); print('stamp', x0, y0, x1, y1)

def shots():
    jobs = [{'out': f'{D}/cap_{i}.png', 'html': f'<style>{CSS}</style><div class=t>{TITLE}</div><div class=c><div>{c}</div></div>'} for i, (_, _, c) in enumerate(SEG)]
    json.dump(jobs, open(f'{D}/jobs.json', 'w'))
    sp.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
if(!await p.evaluate(()=>document.fonts.check("50px 'LXGW WenKai Screen'",'德国')))throw 'font';await p.screenshot({path:j.out,omitBackground:true});}await b.close()})()""", f'{D}/jobs.json'], check=True)

patch(); shots()
n = len(SEG); v = '[0:v]fps=30,format=rgba[s];[1:v]format=rgba[p];[s][p]overlay=0:0:enable=\'between(t,4.7,10.02)\',split=%d%s;' % (n, ''.join(f'[x{i}]' for i in range(n)))
for i, (a, b, _) in enumerate(SEG):
    v += (f"[x{i}]trim={a}:{b},setpts=PTS-STARTPTS,split[u{i}][w{i}];[u{i}]crop={W}:{STU[1]}:0:{STU[0]}[su{i}];[w{i}]crop={W}:{H-MY}:0:{ME}[me{i}];"
          f"color=black:s={W}x{H}:r=30:d={b-a:.3f}[bg{i}];[bg{i}][su{i}]overlay=0:{SY}:shortest=1[a{i}];[a{i}][me{i}]overlay=0:{MY}[b{i}];[b{i}][{i+2}:v]overlay=0:0,format=yuv420p[o{i}];")
v += ''.join(f'[o{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[v]'
dur = sum(b - a for a, b, _ in SEG)
sp.run(['ffmpeg','-y','-v','error','-i',SRC,'-loop','1','-i',f'{D}/patch.png',*sum([['-i',f'{D}/cap_{i}.png'] for i in range(n)],[]),'-f','lavfi','-i','anullsrc=r=48000:cl=stereo',
        '-filter_complex',v,'-map','[v]','-map',f'{n+2}:a','-t',f'{dur:.3f}','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','96k','-movflags','+faststart',OUT],check=True)
print('sec', round(dur, 2))

def cover(t, out):
    """샤오홍슈 표지 3:4: 같은 영상의 한 장면(학생 / 자막 / 나), 새 그림 없음"""
    sp.run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',OUT,'-frames:v','1',f'{D}/cov.png'], check=True); f = cv2.imread(f'{D}/cov.png')
    cv2.imwrite(f'{D}/cov_s.jpg', f[SY+52:SY+52+420], [1, 96]); cv2.imwrite(f'{D}/cov_m.jpg', f[MY:MY+880], [1, 96])
    html = f'<style>{CSS}body{{height:1440px;background:#000}}img{{display:block;width:1080px}}.b{{height:140px;line-height:140px;font-size:66px}}</style><img src="file://{D}/cov_s.jpg"><div class=b>我读了8遍，学生一脸懵</div><img src="file://{D}/cov_m.jpg">'
    open(f'{D}/cov.html', 'w').write(html)
    sp.run(['node', '-e', '''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});await p.goto('file://'+process.argv[1],{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:process.argv[2],type:'jpeg',quality:95});await b.close()})()''', f'{D}/cov.html', out], check=True)
if len(sys.argv) > 5: cover(float(sys.argv[4]), sys.argv[5])
