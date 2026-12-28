#!/usr/bin/env python3
"""독일 수업 영상 v8 (12/28 사용자: 음악 넣기 + 내 목소리 + 「중국 사람들이 재밌어할 요소, 담백하게, 저 수업 재밌어 보인다」) — 샤오홍슈용 약 14초
python3 build.py <德国_v5.mp4> <작업폴더> <out.mp4> <소리.wav>
- 재료는 v5(위 학생 화면 y178~667, 아래 내 화면 y884~1920, 가운데 검은 띠). 처음 받은 35초 원본은 이제 없음 → v5를 지우지 않기.
- 화면 위 학생 / 아래 나, 자막은 두 화면이 만나는 곳 바로 아래(천장·모자 자리) → 얼굴을 안 가림. 두 화면은 항상 같은 순간.
- 장면은 음악 박자(133박, 1박 0.451초)에 맞춰 바뀜. 목소리는 voice.py가 입 모양 시간에 맞춰 넣음(德国＝중국어, 내 대답＝한국어, 자막은 중국어 크게)."""
import sys, os, json, subprocess as sp, numpy as np, cv2
SRC, D, OUT, MUSIC = sys.argv[1:5]; os.makedirs(D, exist_ok=True)
W, H, FPS = 1080, 1920, 30
SY, SH, SX, SW = 180, 480, 26, 872          # v5 속 학생 화면에서 쓰는 곳(둥근 모서리는 뺌)
MY, MH = 886, 1034                          # v5 속 내 화면
TOP, GAP = 594, 6                           # 완성 화면에서 학생 높이, 가운데 선
BOT = H - TOP - GAP; MW = round(W * MH / BOT)
MOUTH = 648                                 # 내 화면에서 입 높이(확대는 입을 기준으로)
BEAT = 60 / 133
def cut(k): return round((.04 + k * BEAT) * FPS)          # k번째 박자의 프레임
def cap(w, y='', big='', ko=''):
    return f'<p class=w>{w}</p>' + (f'<p class="y {big}">{y}</p>' if y else '') + (f'<p class=b><k>{ko}</k></p>' if ko else '')
HOOK = '<p class=t><e>😂</e> 1对1韩语课日常</p><p class=w>「德国」我用中文读了8遍</p><p class=y>学生在憋笑</p><p class=b><k>독일</k> ＝德国</p>'
END = '<p class=t><e>📖</e> 1对1韩语课 线上/成都</p><p class=w>上我的课</p><p class=y>可以笑出声</p>'
TEST = cap('我：这是考试', '答案不能说', ko='시험이라 답 안 알려줄 거예요')
def rep(n, big=''): return cap('我念中文，学生写韩语', f'第{n}遍', big)
SHOT = [  # v5 시작, 끝나는 박자, 내 얼굴 가로 위치[(장면 진행 0~1, x)...], 자막, 모양, 확대(처음, 끝)
 (6.30, 4, [(0, 595), (1, 540)], HOOK, 'h', (1, 1)),              # 첫 화면 = 표지: 학생은 입을 가리고 웃음 참는 중
 (1.90, 5.5, [(0, 424)], rep(1), 'c', (1, 1)),
 (2.22, 7.5, [(0, 424)], rep(3), 'c', (1.06, 1.06)),
 (2.95, 9.5, [(0, 424)], rep(5), 'c', (1.12, 1.12)),
 (3.92, 12, [(0, 424)], rep(8, 'big'), 'c', (1.18, 1.22)),       # 학생 손이 입으로 올라감
 (8.55, 14, [(0, 480)], cap('学生：是德国吗？'), 'c', (1, 1)),
 (10.52, 15.9, [(0, 540), (1, 545)], TEST, 'c', (1, 1)),                                                       # 「시험이라」: 입을 다물었다 여는 장면
 (11.92, 19, [(0, 540), (.3, 430), (.65, 430), (1, 500)], TEST, 'c', (1, 1)),                                   # 「답 안 알려줄 거예요」: 「요」에서 입이 동그래지는 장면
 (13.60, 22.5, [(0, 656)], cap('学生：你的中文发音', '有点奇怪'), 'c', (1, 1.03)),
 (17.42, 27, [(0, 476), (.35, 423)], cap('我：在这儿', '我才是老师', ko='여기선 내가 선생님이다'), 'c', (1, 1)),   # 손가락을 흔드는 장면
 (20.42, 31, [(0, 423), (.43, 445), (.54, 590), (.71, 635), (.82, 590), (.96, 423)], END, 'h e', (1, 1)),     # 둘 다 크게 웃음
]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@800&family=Noto+Color+Emoji&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;text-align:center;font:900 90px/1.2 'Noto Sans SC'}
.w,.y,.b{-webkit-text-stroke:16px #15110e;paint-order:stroke fill;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45))}.y{color:#ffe14b}
.h{position:absolute;left:0;right:0;top:604px}.c{position:absolute;left:0;right:0;top:618px}
.t{display:inline-block;background:#e6364e;font-size:47px;font-weight:700;padding:8px 32px 11px;border-radius:50px;transform:rotate(-2deg)}
.h .w{font-size:80px;margin-top:6px}.e .w{font-size:96px;margin-top:2px}.h .y{font-size:190px;line-height:1.06;-webkit-text-stroke-width:24px}.b{font-size:56px;-webkit-text-stroke-width:12px}
.c .w{font-size:80px}.c .y{font-size:116px}.e .y{font-size:150px;line-height:1.08;-webkit-text-stroke-width:20px}.c .big{font-size:168px;line-height:1.02;-webkit-text-stroke-width:22px}k{font:800 60px 'Noto Sans KR';color:#93dbff}e{font-family:'Noto Color Emoji';font-weight:400;-webkit-text-stroke:0}"""

def shots():
    json.dump([{'out': f'{D}/cap_{n}.png', 'html': f'<style>{CSS}</style><div class="{s[4]}">{s[3]}</div>'} for n, s in enumerate(SHOT)], open(f'{D}/jobs.json', 'w'))
    sp.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});const ok=await p.evaluate(async()=>{const z="900 50px 'Noto Sans SC'",t=document.querySelector('div').innerText.replace(/[^\\u4e00-\\u9fff]/g,''),k=document.querySelector('k'),q="800 50px 'Noto Sans KR'";
await document.fonts.load(z,t);await document.fonts.load("700 50px 'Noto Sans SC'",t);if(k){await document.fonts.load(q,k.innerText);await document.fonts.load("50px 'Noto Color Emoji'",'😂')}return document.fonts.check(z,t)&&(!k||document.fonts.check(q,k.innerText))});
if(!ok)throw 'font';await p.waitForTimeout(300);await p.screenshot({path:j.out,omitBackground:true});
console.log(await p.evaluate(()=>[...document.querySelectorAll('p')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return e.innerText+' x'+Math.round(q.left)+'~'+Math.round(q.right)+' y'+Math.round(q.top)+'~'+Math.round(q.bottom)}).join(' | ')))}await b.close()})()""", f'{D}/jobs.json'], check=True)

def layer(n):
    p = cv2.imread(f'{D}/cap_{n}.png', -1).astype(np.float32); a, c = p[..., 3:] / 255, p[..., :3]
    y, x = np.where(a[..., 0] > 0); y0, y1, x0, x1 = y.min(), y.max() + 1, x.min(), x.max() + 1
    return a[y0:y1, x0:x1], c[y0:y1, x0:x1], y0, y1, x0, x1

def frames(a, n):                           # 색이 안 바뀌게 bt709로 직접 풀기
    p = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-i', SRC, '-frames:v', str(n), '-vf', 'scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=bgr24', '-f', 'rawvideo', '-'], stdout=sp.PIPE)
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: raise SystemExit('프레임 부족')
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.stdout.close(); p.wait()

def sharp(im): return cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.7), -.35, 0)
shots()
enc = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                '-c:v', 'libx264', '-crf', '17', '-maxrate', '14M', '-bufsize', '28M', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{D}/video.mp4'], stdin=sp.PIPE)
T, marks = 0, []
for i, (a, kb, xs, html, cls, push) in enumerate(SHOT):
    N = cut(kb) - T; marks.append(round(T / FPS, 2)); al, col, y0, y1, x0, x1 = layer(i)
    same = i > 1 and (html == SHOT[i - 1][3] or '遍' in html and '遍' in SHOT[i - 1][3])            # 몇 번째인지만 바뀌는 장면은 바로 바뀌게
    for f, src in enumerate(frames(a, N)):
        u = f / max(1, N - 1); e = u * u * (3 - 2 * u); im = np.full((H, W, 3), 12, np.uint8)
        im[:TOP] = sharp(cv2.resize(src[SY:SY + SH, SX:SX + SW], (W, TOP), interpolation=cv2.INTER_LANCZOS4))
        p = push[0] + (push[1] - push[0]) * e; z = BOT / MH * p; cx = min(max(np.interp(u, *zip(*xs)), MW / 2 / p), W - MW / 2 / p); cy = MOUTH - (MOUTH - MH / 2) / p
        me = cv2.warpAffine(src[MY:MY + MH], np.float32([[z, 0, W / 2 - z * cx], [0, z, BOT / 2 - z * cy]]), (W, BOT), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        im[TOP + GAP:] = sharp(me)
        k = 1.0 if i == 0 or same else min(1, (f + 1) / 3)
        r = im[y0:y1, x0:x1].astype(np.float32); im[y0:y1, x0:x1] = (r * (1 - al * k) + col * al * k).round().clip(0, 255).astype(np.uint8)
        enc.stdin.write(im.tobytes())
        if not i and not f: cv2.imwrite(f'{D}/first.png', im)
    T += N
enc.stdin.close(); assert enc.wait() == 0
sp.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{D}/video.mp4', '-i', MUSIC, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{T / FPS:.3f}', '-movflags', '+faststart', OUT], check=True)
print(f'{T / FPS:.2f}초', marks)
