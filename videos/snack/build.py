#!/usr/bin/env python3
"""간식 영상 — 12/27 사용자: 「간식 영상도 빅시 영상처럼 맞춰야 할 것 같아」 / 12/28: 「게이지 넣지 마」「옆모습 말고 다른 거」「100점으로 만들어」
첫 화면이 곧 표지(빨간 태그·흰 줄·아주 큰 노란 단어·파란 한국어). 궁금증 「3봉지 중 1봉지만 먹을 용기」 → 「就它了」에서 답
봉지마다 같은 순서: 이름 → 고추 표시 가까이 → 치우는 동작에 맞춘 속마음(先放一边 → 放远一点 → 就它了)
python3 build.py <원본 IMG_8525(간식 부분이 앞 19초)> <작업폴더> <out.mp4> [글자 확대기 파이썬]
- 가로 원본이라 세로로 꽉 채우려고 가운데만 씀(얼굴+봉지가 다 들어오는 폭). 봉지 글자가 바로 보이게 좌우 뒤집음.
- 고추 표시(辣HOT 5칸)는 앞뒤 9장을 봉지에 맞춰 겹쳐서 또렷하게 확대. 두 번째·네 번째 고추는 아래 반만 빨감 → 1개 반·3개 반.
- 소리는 현장 소리만(교실 웅웅거리는 낮은 소리만 줄임). 효과음 없음. 1080p 원본을 받으면 같은 명령으로 다시 만들면 더 선명함."""
import sys, os, json, multiprocessing as mp, subprocess as sp, cv2, numpy as np
W, H, FPS, SR = 1080, 1920, 30, 48000
XW = 500                                                # 확대기에 넣는 가로 폭(1280 기준)
def left(s): return 380 if s['x'] >= 380 else 300       # 그 폭의 왼쪽 끝(얼굴만 나오는 장면은 더 왼쪽)
def cap(w, y): return f'<p class=w>{w}</p><p class=y>{y}</p>'
def one(y): return f'<p class=y>{y}</p>'
HOOK = '<p class=t><e>🌶️</e> 3包辣条，只敢吃1包</p><p class=w>住在成都的韩国人</p><p class=y>不能吃辣</p><p class=b><k>나 맵찔이야</k> ＝我吃辣很菜<e>😭</e></p>'
# a~b 원본 시간, x 가로 위치, mark 가까이 볼 고추 표시(원본 장 번호, x, y), slow 늘린 길이, snd 소리 시작, push 천천히 다가가기, snap (언제, 얼마나) 훅 다가가기, cap [(나오는 때, 사라지는 때, 내용, 모양)]
SHOT = [
 dict(a=5.40, b=7.07, x=430, cap=[(0, 9, HOOK, 'h')]),                                              # 첫 화면에서 「1봉지만」 → 답은 「就它了」에
 dict(a=3.05, b=4.55, x=430, cap=[(0, 9, cap('最后一节中文课', '老师送了我3包'), 'c')]),
 dict(a=6.07, b=6.97, mark=(205, 703, 488.5), cap=[(0, 9, cap('辣度', '1个半辣椒'), 'c num')]),
 dict(a=6.97, b=7.63, x=430, cap=[(0, 9, one('先放一边'), 'c one')]),                                # 봉지를 옆으로 치우는 동작
 dict(a=9.55, b=10.45, x=430, cap=[(.25, 9, cap('火鸡面味', '&nbsp;'), 'c num')]),
 dict(a=10.85, b=11.75, mark=(339, 686.5, 512.5), cap=[(0, 9, cap('辣度', '3个半辣椒'), 'c num')]),
 dict(a=12.47, b=13.20, x=430, cap=[(0, 9, one('放远一点'), 'c one')]),                              # 카메라를 보면서 봉지만 치움
 dict(a=15.10, b=17.70, x=432, push=.02, snap=(1.80, .08), cap=[(.30, 1.80, cap('名字叫麻辣麻辣', '却写着小麻小辣'), 'c mid'), (1.80, 9, one('就它了'), 'c one')]),   # 봉지 이름(위)·小麻小辣 띠(아래) 사이에 자막을 넣어 둘 다 보이게
 dict(a=13.20, b=14.03, x=326, cap=[(0, 9, cap('那你们呢？', '能吃几个辣椒的？'), 'c')]),                             # 끝 질문은 카메라를 똑바로 보는 두 장면을 진짜 속도 그대로(느리게 늘리면 멈춘 것처럼 보임)
 dict(a=0.97, b=1.87, x=372, zoom=1.10, push=.03, cap=[(0, 9, cap('那你们呢？', '能吃几个辣椒的？'), 'c')]),
]
LAST = 19.18                                            # 소리는 여기까지(그 뒤는 다른 물건)
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@800&family=Noto+Color+Emoji&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;text-align:center;font:900 90px/1.2 'Noto Sans SC'}
.w,.y,.b{-webkit-text-stroke:16px #15110e;paint-order:stroke fill;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45))}.y{color:#ffe14b}
.h{position:absolute;inset:0;padding-top:1046px;background:linear-gradient(rgba(0,0,0,0) 46%,rgba(0,0,0,.42) 56%,rgba(0,0,0,.5) 80%,rgba(0,0,0,.35))}
.t{display:inline-block;background:#e6364e;font-size:56px;font-weight:700;padding:8px 32px 11px;border-radius:50px;transform:rotate(-2deg)}
.h .w{font-size:97px;margin-top:6px}.h .y{font-size:196px;line-height:1.05;-webkit-text-stroke-width:24px}.b{font-size:56px;-webkit-text-stroke-width:12px;margin-top:2px}
.c{position:absolute;left:0;right:0;bottom:400px}.mid{bottom:645px}.c .w{font-size:75px}.c .y{font-size:102px}.num .y{font-size:128px!important;-webkit-text-stroke-width:19px}.one .y{font-size:170px!important;-webkit-text-stroke-width:22px;line-height:1.1}k{font:800 60px 'Noto Sans KR';color:#93dbff}e{font-family:'Noto Color Emoji';font-weight:400;-webkit-text-stroke:0}"""

def run(a): sp.run(['ffmpeg', '-y', '-v', 'error'] + a, check=True)
def up(D, xl): return f'{D}/up' + ('' if xl == 380 else str(xl))
def need(xl): return sorted({j for s in SHOT if 'x' in s and left(s) == xl for j in range(round(s['a'] * FPS), round(s['b'] * FPS) + 2)})
def length(s): return round(s.get('slow', s['b'] - s['a']) * FPS)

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
SRC, D, OUT = sys.argv[1:4]; PY = sys.argv[4] if len(sys.argv) > 4 else sys.executable; XLS = sorted({left(s) for s in SHOT if 'x' in s}); [os.makedirs(up(D, x), exist_ok=True) for x in XLS]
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
caps = [(i, c) for i, s in enumerate(SHOT) for c in s['cap']]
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
# ---- 화면(4개가 나눠 그리고 순서대로 합침)
cv2.setNumThreads(1)
def load(xl, j): return cv2.imread(f'{up(D, xl)}/{j:04d}.jpg')
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
RAW, TRK = {}, {}                                       # 가까이 보는 장면: 원본 장면들, 장마다 고추 표시의 위치
def gray(im): return cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
def align(j, q, x, y, A=np.eye(3), ok=.9):              # j번 장의 봉지(x, y 둘레)가 q번 장에서 어디에 있는지(A는 첫 짐작)
    x0, y0 = round(x) - 95, round(y) - 150; C = np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1.]])
    try: cc, M = cv2.findTransformECC(gray(RAW[j][y0:y0 + 185, x0:x0 + 190]), gray(RAW[q]), (A @ C)[:2].astype(np.float32), cv2.MOTION_AFFINE, (3, 60, 1e-5), None, 5)
    except cv2.error: return None
    return None if cc < ok else np.vstack([M, [0, 0, 1]]) @ np.linalg.inv(C)
marks = [s for s in SHOT if 'mark' in s]
if marks:
    c = cv2.VideoCapture(flip); keep = {j for s in marks for j in range(min(round(s['a'] * FPS) - 4, s['mark'][0]), max(round(s['b'] * FPS) + 6, s['mark'][0] + 1))}; j = 0
    while j <= max(keep):
        ok, im = c.read()
        if j in keep: RAW[j] = im
        j += 1
    for s in marks:                                     # 표시를 따라가서 화면에서 흔들리지 않게
        m, x, y = s['mark']; js = range(round(s['a'] * FPS), round(s['b'] * FPS) + 1); A = {m: np.eye(3)}
        for d in (-1, 1):                               # 기준 장에서 앞뒤로 한 장씩 이어서 따라감
            for j in range(m + d, (js[-1] + 1) if d > 0 else js[0] - 1, d): A[j] = align(m, j, x, y, A[j - d], .75)
        P = np.array([(A[j] @ [x, y, 1])[:2] for j in js])
        P = np.array([P[max(0, k - 2):k + 3].mean(0) for k in range(len(P))]); TRK.update({(m, j): p for j, p in zip(js, P)})
def close(j, m):                                        # 앞뒤 4장씩 봉지에 맞춰 겹쳐 또렷하게, 표시는 화면 (540, 1070)에
    k = W / 405 * 1.85; x, y = TRK[m, j]; S = np.array([[1 / k, 0, x - W / 2 / k], [0, 1 / k, y - 1070 / k], [0, 0, 1]]); I = cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP
    ref = cv2.warpAffine(RAW[j], S[:2], (W, H), flags=I, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); acc, ws = ref.copy(), np.ones((H, W, 1), np.float32)
    for q in range(j - 4, j + 5):
        A = None if q == j or q not in RAW else align(j, q, x, y)
        if A is None: continue
        o = cv2.warpAffine(RAW[q], (A @ S)[:2], (W, H), flags=I, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        w = np.exp(-(cv2.blur(np.abs(o - ref).max(2), (15, 15)) / 14) ** 2)[..., None]; acc += o * w; ws += w   # 따로 움직인 손가락은 빼고
    o = (acc / ws).clip(0, 255).astype(np.uint8); return cv2.addWeighted(o, 1.9, cv2.GaussianBlur(o, (0, 0), 4.5), -.9, 0)
LUT = (((np.arange(256) / 255) ** (1 / 1.10) - .5) * 1.06 + .5).clip(0, 1); LUT = (LUT * 255).round().astype(np.uint8)
def draw(job):
    i, f = job; S = SHOT[i]; a, b, N = S['a'], S['b'], length(S); u = f / max(1, N - 1); t = f / FPS
    if 'mark' in S: im = LUT[close(round((a + u * (b - a)) * FPS), S['mark'][0])]
    else:
        xl, p = left(S), S.get('push', 0) * ease(u) + S.get('zoom', 1) - 1; z = H / 2160 * (1 + p)
        if 'snap' in S: p += S['snap'][1] * ease((t - S['snap'][0]) / .2); z = H / 2160 * (1 + p)
        if 'slow' in S: j = round(a * FPS) + u * (b - a) * FPS; im = mid(load(xl, int(j)), load(xl, int(j) + 1), j - int(j))
        else: im = load(xl, round(a * FPS) + f)
        cx, cy = (S['x'] - xl) * 3 + 607.5, 2160 * (.5 if not p else .5 - .2 * min(p, .05) - .3 * max(0, S.get('zoom', 1) - 1))      # 다가갈 때 얼굴 쪽으로
        im = cv2.warpAffine(im, np.float32([[z, 0, W/2 - z*cx], [0, z, H/2 - z*cy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        im = LUT[cv2.addWeighted(im, 1.3, cv2.GaussianBlur(im, (0, 0), 1.6), -.3, 0)]
    m = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)[..., None]; im = (m + (im.astype(np.float32) - m) * 1.08).round().clip(0, 255).astype(np.uint8)   # 교실 조명이 어두워 밝기·색만 아주 조금
    for s, q, al, col, y0, y1, x0, x1, cls in png.get(i, []):
        if s <= t < q:
            k = 1.0 if s <= 0 else min(1, (f - np.ceil(s * FPS) + 1) / 3)       # 장면과 같이 나오는 자막은 바로, 나머지는 0.1초에 걸쳐
            r = im[y0:y1, x0:x1].astype(np.float32); im[y0:y1, x0:x1] = (r * (1 - al * k) + col * al * k).round().clip(0, 255).astype(np.uint8)
    return im.tobytes()
enc = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                '-c:v', 'libx264', '-crf', '17', '-maxrate', '14M', '-bufsize', '28M', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{D}/video.mp4'], stdin=sp.PIPE)
T, cuts = 0, []
for S in SHOT: n = length(S); g = S.get('snd', S['a']); cuts.append((T / FPS, g, g + n / FPS)); T += n
with mp.get_context('fork').Pool(4) as pool:
    for im in pool.imap(draw, [(i, f) for i, S in enumerate(SHOT) for f in range(length(S))], chunksize=2): enc.stdin.write(im)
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
