#!/usr/bin/env python3
"""새해 카운트다운 영상(1/1) — 빅시 영상 모양 자막, 원본을 자르지 않고 4.10~15.70초 그대로 이어서 11.6초. 소리는 현장 소리만(노래·효과음 X)
python3 build.py <영상> <작업폴더> <out.mp4> [그 영상의 0초가 원래 영상 몇 초인지]
- 웃음 포인트는 화면에 진짜 있는 것: 다들 Happy New Year를 외치는 순간(원본 9.7~11.3초) 휴대폰만 보며 왼쪽에서 지나가는 사람
- 자막은 전부 천장 쪽(사람·종이 가루를 안 가림). 더 선명한 원본 조각은 join.sh로 먼저 이어 붙이고 시작 시각을 네 번째 인자로"""
import sys, os, json, subprocess as sp, cv2, numpy as np
V, D, OUT = sys.argv[1:4]; OFF = float(sys.argv[4]) if len(sys.argv) > 4 else 0; NONUM = 'nonum' in sys.argv; os.makedirs(D, exist_ok=True); W, H, FPS = 1080, 1920, 30
T0, T1 = 4.10, 15.70
def two(w, y): return f'<div class=c><p class=w>{w}</p><p class=y>{y}</p></div>'
def num(n): return f'<div class=n><p class=w>注意看左边</p><p class=y>{n}</p></div>'
CAP = [  # (원본 시작, 끝, 자막) — 소리가 터지는 순간(0.01초로 잼): 3=4.57 · 2=5.79 · 1=7.09 · Happy New Year!(영어로 외침)=8.48~10.7 · 종이 가루=11.3~13.1
 (4.10, 5.77, '<div class=h><p class=t><e>🎆</e> 在成都的第一个跨年</p><p class=w>零点那一秒</p><p class="y m">他在看手机</p><p class=b><k>새해 0시</k> ＝新年零点</p></div>'),
 (5.77, 7.07, num(2)), (7.07, 8.46, num(1)),
 (8.46, 9.65, two('Happy New Year!', '新年快乐!')),
 (9.65, 11.35, two('全场都在喊新年快乐', '他在看手机')),
 (11.35, 13.20, two('零点的第一条消息', '他发给了谁?')),
 (13.20, 15.70, two('你们的第一条', '发给了谁?')),
]
if NONUM:  # 화면에 영어 간판이 보이면 숫자를 한자로(샤오홍슈가 「Anne」+「1」을 연락처로 오해함, 1/1)
    CAP[0] = (*CAP[0][:2], CAP[0][2].replace('새해 0시', '새해 자정'))
    CAP[1] = (*CAP[1][:2], two('注意看左边', '还有两秒')); CAP[2] = (*CAP[2][:2], two('注意看左边', '还有一秒'))
    CAP[3] = (*CAP[3][:2], two('', '新年快乐!'))  # 화면에 영어를 하나도 남기지 않기
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@800&family=Noto+Color+Emoji&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;text-align:center;font:900 90px/1.2 'Noto Sans SC'}
.w,.y,.b{-webkit-text-stroke:16px #15110e;paint-order:stroke fill;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45))}.y{color:#ffe14b}
.h{position:absolute;inset:0;padding-top:290px;background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,.42) 34%,rgba(0,0,0,.2) 46%,rgba(0,0,0,0) 54%)}
.t{display:inline-block;background:#e6364e;font-size:46px;font-weight:700;padding:10px 34px 13px;border-radius:50px;transform:rotate(-2deg)}
.h .w{font-size:118px;margin-top:20px}.m{font-size:186px;line-height:1.16;-webkit-text-stroke-width:22px}.b{font-size:58px;-webkit-text-stroke-width:12px;margin-top:10px}
.c{position:absolute;left:0;right:0;top:400px}.c .w{font-size:84px}.c .y{font-size:130px}
.n{position:absolute;left:0;right:0;top:290px}.n .w{font-size:72px}.n .y{font-size:400px;line-height:1.05;-webkit-text-stroke-width:30px}
k{font:800 62px 'Noto Sans KR';color:#93dbff}e{font-family:'Noto Color Emoji';font-weight:400}"""
json.dump([{'out': f'{D}/cap_{i}.png', 'html': f'<style>{CSS}</style>{c[2]}'} for i, c in enumerate(CAP)], open(f'{D}/jobs.json', 'w'))
sp.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});const ok=await p.evaluate(async()=>{const t=document.querySelector('div').innerText.replace(/[^\\u4e00-\\u9fff]/g,'')||'新',k=document.querySelector('k');
await document.fonts.load("900 50px 'Noto Sans SC'",t);await document.fonts.load("700 50px 'Noto Sans SC'",t);if(k){await document.fonts.load("800 50px 'Noto Sans KR'",k.innerText);await document.fonts.load("50px 'Noto Color Emoji'",'🎆')}
return document.fonts.check("900 50px 'Noto Sans SC'",t)&&(!k||document.fonts.check("800 50px 'Noto Sans KR'",k.innerText))});
if(!ok)throw 'font';await p.waitForTimeout(250);await p.screenshot({path:j.out,omitBackground:true});}await b.close()})()""", f'{D}/jobs.json'], check=True)
lay = []
for i in range(len(CAP)):
    p = cv2.imread(f'{D}/cap_{i}.png', -1).astype(np.float32); ys, xs = np.where(p[..., 3] > 0); b = (ys.min(), ys.max() + 1, xs.min(), xs.max() + 1)
    lay.append((b, p[b[0]:b[1], b[2]:b[3], 3:] / 255, p[b[0]:b[1], b[2]:b[3], :3]))
    c = np.where(p[..., 3] > 250)[1]; print(f'자막 {i}: 세로 {b[0]}~{b[1]} 가로 {c.min()}~{c.max()} 가운데 {(c.min()+c.max())/2:.0f}')
dec = sp.Popen(['ffmpeg', '-v', 'error', '-i', V, '-vf', f'fps={FPS},trim={T0 - OFF:.3f}:{T1 - OFF:.3f},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=sp.PIPE)
enc = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                '-c:v', 'libx264', '-crf', '18', '-maxrate', '14M', '-bufsize', '28M', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{D}/video.mp4'], stdin=sp.PIPE)
n = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    im = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); t = T0 + n / FPS
    i = max(k for k, c in enumerate(CAP) if t >= c[0] - 1e-6); (y0, y1, x0, x1), al, col = lay[i]
    g = 1.0 if i == 0 else min(1, (round((t - CAP[i][0]) * FPS) + 1) / 3)
    r = im[y0:y1, x0:x1].astype(np.float32); im[y0:y1, x0:x1] = (r * (1 - al * g) + col * al * g).round().clip(0, 255).astype(np.uint8)
    enc.stdin.write(im.tobytes()); n += 1
enc.stdin.close(); enc.wait(); print('장면', n, '개 =', round(n / FPS, 2), '초')
sp.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{D}/video.mp4', '-ss', f'{T0 - OFF:.3f}', '-t', str(n / FPS), '-i', V, '-map', '0:v', '-map', '1:a', '-af',
        'highpass=f=45,volume=0dB,alimiter=limit=0.84:attack=3:release=120:level=false,afade=t=in:d=0.02,afade=t=out:st=' + f'{n / FPS - .25:.2f}:d=0.25', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT], check=True)
