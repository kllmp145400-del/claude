#!/usr/bin/env python3
"""간식 영상 — 12/27 사용자: 「간식 영상도 빅시 영상처럼 맞춰야 할 것 같아」(빅시 28.1만). 11초
첫 화면이 곧 표지(빨간 태그·흰 줄·아주 큰 노란 단어·파란 한국어), 뒤는 흰 줄=봉지에 있는 것 / 노란 줄=내 생각
궁금증: 첫 화면 「3봉지 중 1봉지만 먹을 용기」 → 네 번째 장면 「就它了」에서 답
python3 build.py <원본 IMG_8525(간식 부분이 앞 19초)> <작업폴더> <out.mp4> [글자 확대기 파이썬]
- 가로 원본이라 세로로 꽉 채우려고 가운데만 씀(얼굴+봉지가 다 들어오는 폭). 봉지 글자가 바로 보이게 좌우 뒤집음.
- 봉지의 고추 표시(辣HOT)는 자막에 가려지는 자리라, 봉지를 먼저 보여 주고 자막은 조금 뒤에 나옴.
- 소리는 현장 소리만(교실 웅웅거리는 낮은 소리만 줄임). 효과음 없음. 1080p 원본을 받으면 같은 명령으로 다시 만들면 더 선명함."""
import sys, os, json, subprocess as sp, cv2, numpy as np
W, H, FPS, SR = 1080, 1920, 30, 48000
XW = 500                                                # 확대기에 넣는 가로 폭(1280 기준)
def left(s): return 380 if s[2] >= 380 else 300         # 그 폭의 왼쪽 끝(얼굴만 나오는 장면은 더 왼쪽)
def cap(w, y): return f'<p class=w>{w}</p><p class=y>{y}</p>'
HOOK = '<p class=t><e>🌶️</e> 3包辣条，只敢吃1包</p><p class=w>住在成都的韩国人</p><p class=y>不能吃辣</p><p class=b><k>나 맵찔이야</k> ＝我吃辣很菜<e>😭</e></p>'
SHOT = [  # 원본 시작, 끝, 가로 위치(처음→끝), 자막[(이 장면에서 나오는 때, 사라지는 때, 내용, 모양)], 천천히 다가가기 [, 느리게 늘린 길이, 소리 시작]
 (5.40, 7.07, 430, 430, [(0, 9, HOOK, 'h')], 0),                                          # 첫 화면에서 「1봉지만」 → 답은 네 번째 장면에
 (3.05, 5.80, 430, 430, [(0, 1.45, cap('最后一节中文课', '老师送了我3包'), 'c'), (1.70, 9, cap('辣条，2个辣椒', '再看看'), 'c')], 0),
 (9.55, 11.70, 430, 447, [(.70, 9, cap('火鸡面味，4个辣椒', '不愧是韩国'), 'c')], 0),
 (15.10, 17.70, 432, 432, [(.30, 1.80, cap('名字叫麻辣麻辣', '却写着小麻小辣'), 'c mid'), (1.80, 9, '<p class=y>就它了</p>', 'c one')], .02),   # 봉지 이름(위)·小麻小辣 띠(아래) 사이에 자막을 넣어 둘 다 보이게
 (13.13, 13.90, 324, 324, [(.12, 9, cap('那你们呢？', '能吃几个辣椒的？'), 'c')], .05, 1.87, 17.70),   # 카메라를 똑바로 보는 0.77초를 느리게(12/28 사용자: 「옆모습 보는 거 말고」)
]
LAST = 19.18                                            # 소리는 봉지를 내려놓는 17.70초부터 여기까지(그 뒤는 다른 물건)
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@800&family=Noto+Color+Emoji&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;text-align:center;font:900 90px/1.2 'Noto Sans SC'}
.w,.y,.b{-webkit-text-stroke:16px #15110e;paint-order:stroke fill;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45))}.y{color:#ffe14b}
.h{position:absolute;inset:0;padding-top:1046px;background:linear-gradient(rgba(0,0,0,0) 46%,rgba(0,0,0,.42) 56%,rgba(0,0,0,.5) 80%,rgba(0,0,0,.35))}
.t{display:inline-block;background:#e6364e;font-size:45px;font-weight:700;padding:8px 32px 11px;border-radius:50px;transform:rotate(-2deg)}
.h .w{font-size:97px;margin-top:6px}.h .y{font-size:196px;line-height:1.05;-webkit-text-stroke-width:24px}.b{font-size:56px;-webkit-text-stroke-width:12px;margin-top:2px}
.c{position:absolute;left:0;right:0;bottom:400px}.mid{bottom:645px}.c .w{font-size:75px}.c .y{font-size:102px}.one .y{font-size:170px!important;-webkit-text-stroke-width:22px;line-height:1.1}k{font:800 60px 'Noto Sans KR';color:#93dbff}e{font-family:'Noto Color Emoji';font-weight:400;-webkit-text-stroke:0}"""

def run(a): sp.run(['ffmpeg', '-y', '-v', 'error'] + a, check=True)
def up(D, xl): return f'{D}/up' + ('' if xl == 380 else str(xl))
def need(xl): return sorted({j for s in SHOT if left(s) == xl for j in range(round(s[0] * FPS), round(s[1] * FPS) + (2 if len(s) > 6 else 0))})
def length(s): return round((s[6] if len(s) > 6 else s[1] - s[0]) * FPS)

def upscale(src, D, xl, k, n):                          # 필요한 장면만 3배로(opencv-contrib 4.x + FSRCNN_x3.pb, 없으면 일반 확대)
    out = up(D, xl)
    cv2.setNumThreads(1); s = None
    try:
        s = cv2.dnn_superres.DnnSuperResImpl_create(); s.readModel(os.environ['FSRCNN']); s.setModel('fsrcnn', 3)
    except Exception: s = None
    c = cv2.VideoCapture(src); want = [j for j in need(xl) if not os.path.exists(f'{out}/{j:04d}.jpg')][k::n]; hs = c.get(cv2.CAP_PROP_FRAME_HEIGHT) / 720; j = 0; ws = set(want); m = max(want, default=-1)
    while j <= m:
        ok, im = c.read()
        if not ok: break
        if j in ws:
            im = im[:, round(xl * hs):round((xl + XW) * hs)]
            big = s.upsample(im) if s is not None and hs == 1 else cv2.resize(im, (XW * 3, 2160), interpolation=cv2.INTER_LANCZOS4)
            cv2.imwrite(f'{out}/{j:04d}.jpg', big, [1, 97])
        j += 1

def mid(p, q, t):                                       # 두 장 사이의 그림(느리게 보일 때 끊기지 않게)
    if t < .02: return p
    g = [cv2.cvtColor(cv2.resize(x, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for x in (p, q)]
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); h, w = p.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); o = []
    for a, b, im, k in ((0, 1, p, t), (1, 0, q, 1 - t)):
        f = cv2.resize(cv2.GaussianBlur(d.calc(g[a], g[b], None), (0, 0), 3), (w, h)) * 4 * k; o.append(cv2.remap(im, X - f[..., 0], Y - f[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE))
    return cv2.addWeighted(o[0], 1 - t, o[1], t, 0)
if sys.argv[1] == 'up': upscale(sys.argv[2], sys.argv[3], *map(int, sys.argv[4:7])); sys.exit()
SRC, D, OUT = sys.argv[1:4]; PY = sys.argv[4] if len(sys.argv) > 4 else sys.executable; XLS = sorted({left(s) for s in SHOT}); [os.makedirs(up(D, x), exist_ok=True) for x in XLS]
flip, snd = f'{D}/flip.mp4', f'{D}/snd.wav'
if not os.path.exists(snd):
    tr = sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=color_transfer', '-of', 'csv=p=0', SRC], capture_output=True, text=True).stdout
    sdr = 'zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,' if 'arib' in tr else ''
    run(['-i', SRC, '-t', '19.4', '-vf', f'{sdr}hflip,fps={FPS},format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '6', '-preset', 'veryfast', flip])
    run(['-i', SRC, '-t', '19.4', '-vn', '-ac', '1', '-ar', str(SR), '-af', 'highpass=f=320,highpass=f=320,lowpass=f=9500,afftdn=nr=14:nf=-36:tn=1,agate=threshold=0.012:ratio=2:range=0.5:attack=4:release=260', '-c:a', 'pcm_s16le', snd])
for xl in XLS:
    if any(not os.path.exists(f'{up(D, xl)}/{j:04d}.jpg') for j in need(xl)):
        ps = [sp.Popen([PY, __file__, 'up', flip, D, str(xl), str(k), '4']) for k in range(4)]
        assert all(p.wait() == 0 for p in ps)
# ---- 자막 그림
caps = [(i, c) for i, s in enumerate(SHOT) for c in s[4]]
json.dump([{'out': f'{D}/cap_{n}.png', 'html': f'<style>{CSS}</style><div class="{c[3]}">{c[2]}</div>'} for n, (_, c) in enumerate(caps)], open(f'{D}/jobs.json', 'w'))
sp.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});const ok=await p.evaluate(async()=>{const z="900 50px 'Noto Sans SC'",t=document.querySelector('div').innerText.replace(/[^\u4e00-\u9fff]/g,''),k=document.querySelector('k'),q="800 50px 'Noto Sans KR'";
await document.fonts.load(z,t);await document.fonts.load("700 50px 'Noto Sans SC'",t);if(k){await document.fonts.load(q,k.innerText);await document.fonts.load("50px 'Noto Color Emoji'",'🌶️😭')}return document.fonts.check(z,t)&&(!k||document.fonts.check(q,k.innerText))});
if(!ok)throw 'font';await p.waitForTimeout(300);await p.screenshot({path:j.out,omitBackground:true});
console.log(await p.evaluate(()=>[...document.querySelectorAll('p')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return e.innerText+' x'+Math.round(q.left)+'~'+Math.round(q.right)+' y'+Math.round(q.top)+'~'+Math.round(q.bottom)}).join(' | ')))}await b.close()})()""", f'{D}/jobs.json'], check=True)
png = {}
for n, (i, c) in enumerate(caps):
    p = cv2.imread(f'{D}/cap_{n}.png', -1).astype(np.float32); al, col = p[..., 3:] / 255, p[..., :3]
    ys, xs = np.where(al[..., 0] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    png.setdefault(i, []).append((c[0], c[1], al[y0:y1, x0:x1], col[y0:y1, x0:x1], y0, y1, x0, x1, c[3]))
# ---- 화면
enc = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                '-c:v', 'libx264', '-crf', '17', '-maxrate', '14M', '-bufsize', '28M', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{D}/video.mp4'], stdin=sp.PIPE)
T, cuts, last = 0, [], (None, None)
LUT = (((np.arange(256) / 255) ** (1 / 1.10) - .5) * 1.06 + .5).clip(0, 1); LUT = (LUT * 255).round().astype(np.uint8)
for i, S in enumerate(SHOT):
    (a, b, xa, xb, _, push), xl, N = S[:6], left(S), length(S); cuts.append((T / FPS, *((S[7], S[7] + S[6]) if len(S) > 6 else (a, b)))); load = lambda j: cv2.imread(f'{up(D, xl)}/{j:04d}.jpg')
    for f in range(N):
        u = f / max(1, N - 1); e = u * u * (3 - 2 * u); x = xa + (xb - xa) * max(0, (u - .6) / .4) ** 2 * (3 - 2 * max(0, (u - .6) / .4)); z = H / 2160 * (1 + push * e)
        j = round(a * FPS) + (f if len(S) == 6 else u * (b - a) * FPS)
        if last[0] != (xl, j): last = ((xl, j), load(j) if len(S) == 6 else mid(load(int(j)), load(int(j) + 1), j - int(j)))
        cx, cy = (x - xl) * 3 + 607.5, 2160 * (.5 if not push else .5 - .2 * push * e)    # 다가갈 때 얼굴 쪽으로
        im = cv2.warpAffine(last[1], np.float32([[z, 0, W/2 - z*cx], [0, z, H/2 - z*cy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        g = cv2.GaussianBlur(im, (0, 0), 1.6); im = LUT[cv2.addWeighted(im, 1.3, g, -.3, 0)]; m = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)[..., None]
        im = (m + (im.astype(np.float32) - m) * 1.08).round().clip(0, 255).astype(np.uint8)   # 교실 조명이 어두워 밝기·색만 아주 조금
        for s, q, al, col, y0, y1, x0, x1, cls in png.get(i, []):
            t = f / FPS
            if s <= t < q:
                k = 1.0 if cls == 'h' else min(1, (f - np.ceil(s * FPS) + 1) / 3)          # 자막은 0.1초에 걸쳐 나타남(첫 화면은 바로)
                r = im[y0:y1, x0:x1].astype(np.float32); im[y0:y1, x0:x1] = (r * (1 - al * k) + col * al * k).round().clip(0, 255).astype(np.uint8)
        enc.stdin.write(im.tobytes())
    T += N
enc.stdin.close(); assert enc.wait() == 0
# ---- 소리: 장면이 바뀔 때 0.12초 겹쳐 이음
import wave
w = wave.open(snd); s = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; w.close()
mix, h = np.zeros(int(T / FPS * SR) + SR, np.float32), .06
for t, a, b in cuts:
    s0 = max(0, a - h); e1 = min(b, LAST); x = s[int(s0*SR):int((e1 + h)*SR)]
    if b > LAST: r = s[int(18.35*SR):int((18.35 + b - LAST + 2*h)*SR)]; q = int(2*h*SR); m = np.linspace(0, 1, q); x = np.concatenate([x[:-q], x[-q:]*(1-m) + r[:q]*m, r[q:]])   # 끝은 조용한 부분으로 이음
    env = np.ones(len(x), np.float32); q = int(2*h*SR); env[:q] = np.linspace(0, 1, q); env[-q:] *= np.linspace(1, 0, q)
    p = int((t - (a - s0)) * SR); p0 = max(0, p); x = (x * env)[p0 - p:]; mix[p0:p0 + len(x)] += x
mix = mix[:int(T / FPS * SR)]; w = wave.open(f'{D}/mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).clip(-32768, 32767).astype(np.int16).tobytes()); w.close()
run(['-i', f'{D}/video.mp4', '-i', f'{D}/mix.wav', '-map', '0:v', '-map', '1:a', '-af', 'volume=25dB,alimiter=limit=0.7:attack=2:release=80:level=false', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-shortest', '-movflags', '+faststart', OUT])
print(f'{T/FPS:.2f}초', [f'{t:.2f}' for t, *_ in cuts])
