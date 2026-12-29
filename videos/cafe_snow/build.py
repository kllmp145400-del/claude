#!/usr/bin/env python3
"""333cafe 눈 영상 — 12/29 사용자: 「한국어 수업한 거고 카페에 아직 크리스마스 그게 있어서 찍었어, 영상 따로 사진 따로, 아레나로 100점」
성도에 눈이 온 줄 알고 활짝 웃음 → 고개를 들어 보니 눈 뿌리는 기계 → 한국에선 첫눈을 좋아하는 사람과 본다는데 나는 기계랑 봄 → 질문
python3 build.py <IMG_8790> <IMG_8791> <형이 웃는 사진(보정본)> <작업폴더> <out.mp4>
- 장면은 전부 진짜 속도, 소리는 현장 소리만. 눈 기계가 보일 때만 기계 소리를 조금 키움.
- 사진 장면은 멈춘 것처럼 보이지 않게 천천히 다가가고 눈이 계속 내림(사진 찍을 때 실제로 내리던 눈과 같은 크기)."""
import sys, os, json, multiprocessing as mp, subprocess as sp, cv2, numpy as np
W, H, FPS, SR = 1080, 1920, 30, 48000
SNOW, MACH, PHOTO, D, OUT = sys.argv[1:6]; os.makedirs(D, exist_ok=True)
def cap(w, y, b=''): return ''.join(f'<p class=w>{x}</p>' for x in w) + (f'<p class=y>{y}</p>' if y else '') + b
KO = '<p class=b><k>눈 온다!</k>（努农哒）＝下雪啦</p>'
# src, a 시작(초), n 길이(초), cap [(나오는 때, 사라지는 때, 내용, 모양)]
SHOT = [
 dict(src='snow', a=5.40, n=1.90, cap=[(0, 9, '<p class=t><e>❄️</e> 来成都4个月，头一回</p>' + cap(['川大旁边'], '下雪了！'), 'h')]),                      # 첫 장이 또렷한 곳부터
 dict(src='photo', box=(405, 0, 1449), to=1.07, at=(1300, 2576), seed=3, n=2.20, cap=[(0, 9, cap(['我当场'], '笑成这样', KO), 'c big')]),                  # 신발이 안 잘리게 아래를 붙이고 다가감
 dict(src='mach', a=0.55, n=2.10, zoom=(1, 1.75, 540), cap=[(0, 9, cap(['抬头一看'], '&nbsp;'), 'c big'), (.80, 9, cap(['&nbsp;'], '是造雪机'), 'c big')]),
 dict(src='snow', a=1.20, n=2.10, cap=[(0, 9, cap(['韩国人说，初雪要', '和喜欢的人一起看'], ''), 'c two')]),
 dict(src='mach', a=3.55, n=1.90, zoom=(2.9, .05, 430), cap=[(0, 9, cap(['这个冬天的初雪'], '我和造雪机看的'), 'c')]),                                   # 기계는 왼쪽, 다음 장면의 형은 오른쪽에서 왼쪽을 보고 웃음
 dict(src='photo', box=(838, 640, 800), to=1.06, at=(1290, 1000), seed=8, n=2.40, cap=[(0, 9, cap(['你上次看雪'], '是和谁？'), 'c big')]),
]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@800&family=Noto+Color+Emoji&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;text-align:center;font:900 90px/1.2 'Noto Sans SC'}
.w,.y,.b{-webkit-text-stroke:16px #15110e;paint-order:stroke fill;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45))}.y{color:#ffe14b}
.h{position:absolute;inset:0;padding-top:1066px;background:linear-gradient(rgba(0,0,0,0) 46%,rgba(0,0,0,.34) 58%,rgba(0,0,0,.42) 80%,rgba(0,0,0,.3))}
.t{display:inline-block;background:#e6364e;font-size:56px;font-weight:700;padding:8px 34px 11px;border-radius:50px;transform:rotate(-2deg)}
.h .w{font-size:112px;margin-top:8px}.h .y{font-size:210px;line-height:1.05;-webkit-text-stroke-width:24px}.b{font-size:54px;-webkit-text-stroke-width:12px;margin-top:10px}
.c{position:absolute;left:0;right:0;bottom:400px}.c .w{font-size:78px}.c .y{font-size:113px;-webkit-text-stroke-width:18px}.two .w{font-size:96px;-webkit-text-stroke-width:17px}.big .w{font-size:84px}.big .y{font-size:164px;-webkit-text-stroke-width:22px;line-height:1.12}
k{font:800 58px 'Noto Sans KR';color:#93dbff}e{font-family:'Noto Color Emoji';font-weight:400;-webkit-text-stroke:0}"""
def run(a): sp.run(['ffmpeg', '-y', '-v', 'error'] + a, check=True)
# ---- 원본을 보통 색으로(아이폰 HDR)
TM = 'zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,fps=30,format=yuv420p'
vid = {}
for k, f in (('snow', SNOW), ('mach', MACH)):
    vid[k] = f'{D}/{k}.mp4'
    if not os.path.exists(vid[k]): run(['-i', f, '-vf', TM, '-an', '-c:v', 'libx264', '-crf', '8', '-preset', 'veryfast', vid[k]])
    if not os.path.exists(f'{D}/{k}.wav'): run(['-i', f, '-vn', '-ac', '2', '-ar', str(SR), '-c:a', 'pcm_s16le', f'{D}/{k}.wav'])
# ---- 자막 그림
caps = [(i, c) for i, s in enumerate(SHOT) for c in s['cap']]
json.dump([{'out': f'{D}/cap_{n}.png', 'html': f'<style>{CSS}</style><div class="{c[3]}">{c[2]}</div>'} for n, (_, c) in enumerate(caps)], open(f'{D}/jobs.json', 'w'))
sp.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});const ok=await p.evaluate(async()=>{const z="900 50px 'Noto Sans SC'",t=document.querySelector('div').innerText.replace(/[^\\u4e00-\\u9fff]/g,''),k=document.querySelector('k'),q="800 50px 'Noto Sans KR'";
await document.fonts.load(z,t);await document.fonts.load("700 50px 'Noto Sans SC'",t);await document.fonts.load("50px 'Noto Color Emoji'",'❄️');if(k)await document.fonts.load(q,k.innerText);return document.fonts.check(z,t)&&(!k||document.fonts.check(q,k.innerText))});
if(!ok)throw 'font';await p.waitForTimeout(300);await p.screenshot({path:j.out,omitBackground:true});
console.log(await p.evaluate(()=>[...document.querySelectorAll('p')].filter(e=>e.innerText.trim()).map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return e.innerText+' x'+Math.round(q.left)+'~'+Math.round(q.right)+' y'+Math.round(q.top)+'~'+Math.round(q.bottom)}).join(' | ')))}await b.close()})()""", f'{D}/jobs.json'], check=True)
png = {}
for n, (i, c) in enumerate(caps):
    p = cv2.imread(f'{D}/cap_{n}.png', -1).astype(np.float32); al, col = p[..., 3:] / 255, p[..., :3]
    ys, xs = np.where(al[..., 0] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    png.setdefault(i, []).append((c[0], c[1], al[y0:y1, x0:x1], col[y0:y1, x0:x1], y0, y1, x0, x1))
# ---- 화면
cv2.setNumThreads(1)
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def length(s): return round(s['n'] * FPS)
FR = {}
for k in vid:                                           # 필요한 장면만 읽기
    want = {round(s['a'] * FPS) + f for s in SHOT if s['src'] == k for f in range(-7 if k == 'mach' else 0, length(s) + 8)}; c = cv2.VideoCapture(vid[k]); j = 0
    while j <= max(want):
        ok, im = c.read()
        if not ok: break
        if j in want: FR[k, j] = im
        j += 1
ph = cv2.imread(PHOTO)
def gray(im): return cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
def track():                                            # 눈 기계의 위치를 장마다 찾기(첫 장면에서 잡은 모양을 끝까지 따라감)
    js = sorted(j for k, j in FR if k == 'mach'); x, y, w, h = 372, 366, 118, 160; T = gray(FR['mach', js[0]])[y:y + h, x:x + w]; P, low = {}, 1
    for j in js:
        g = gray(FR['mach', j]); X, Y = max(0, x - 110), max(0, y - 170); r = cv2.matchTemplate(g[Y:y + h + 170, X:x + w + 110], T, cv2.TM_CCOEFF_NORMED); _, v, _, m = cv2.minMaxLoc(r); x, y = X + m[0], Y + m[1]; P[j] = (x + w / 2, y + h / 2); low = min(low, v)
        T = cv2.addWeighted(T, .9, g[y:y + h, x:x + w], .1, 0)
    print('눈 기계 찾기: 가장 낮은 일치도', round(low, 2)); return {j: np.mean([P[q] for q in range(j - 4, j + 5) if q in P], 0) for j in js}
TR = track()
def clean(j):                                           # 앞뒤 장을 기계에 맞춰 겹쳐 뭉개진 화질을 되살리고, 내리는 눈은 지금 장의 것을 그대로 얹기
    cur = FR['mach', j]; mx, my = TR[j]; x0, y0 = int(max(0, mx - 230)), int(max(0, my - 330)); x1, y1 = x0 + 480, y0 + 860; bx = slice(max(0, int(my) - 210), int(my) + 210), slice(max(0, int(mx) - 170), int(mx) + 170); ref = cv2.GaussianBlur(gray(cur), (0, 0), 1.2); st = [cur[y0:y1, x0:x1]]
    for q in range(j - 6, j + 7):
        if q == j or ('mach', q) not in FR: continue
        d = TR[q] - TR[j]; M = np.float32([[1, 0, d[0]], [0, 1, d[1]]]); C = np.float64([[1, 0, bx[1].start], [0, 1, bx[0].start], [0, 0, 1]])
        try: v, A = cv2.findTransformECC(ref[bx], cv2.GaussianBlur(gray(FR['mach', q]), (0, 0), 1.2), (np.vstack([M, [0, 0, 1]]) @ C)[:2].astype(np.float32), cv2.MOTION_AFFINE, (3, 30, 1e-4), None, 5)
        except cv2.error: continue
        if v < .75: continue
        A = np.vstack([A, [0, 0, 1]]) @ np.linalg.inv(C) @ np.float64([[1, 0, x0], [0, 1, y0], [0, 0, 1]])
        st.append(cv2.warpAffine(FR['mach', q], A[:2], (x1 - x0, y1 - y0), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE))
    med = np.median(np.stack(st), 0).astype(np.float32); c = st[0].astype(np.float32); d = cv2.GaussianBlur((c - med).min(2), (0, 0), .8); snow = np.clip((d - 14) / 30, 0, 1)[..., None]
    o = med * (1 - snow) + np.maximum(c, med) * snow; e = np.ones(o.shape[:2], np.float32); e[:, :30] = np.linspace(0, 1, 30); e[:, -30:] = np.linspace(1, 0, 30); e = np.minimum(e, np.minimum(1, np.arange(o.shape[0]) / 30 if y0 else 1)[:, None] if y0 else e); e[-30:] *= np.linspace(1, 0, 30)[:, None]
    r = cur.astype(np.float32); r[y0:y1, x0:x1] = r[y0:y1, x0:x1] * (1 - e[..., None]) + o * e[..., None]; return r.round().clip(0, 255).astype(np.uint8)
def flakes(im, seed, f, face):                                # 내리는 눈: 멀리(작고 느림)·가까이(크고 빠름). 얼굴 앞은 작은 것만
    r = np.random.default_rng(seed); n = 170; z = r.random(n) ** 1.8; X, Y = r.random(n) * 1240 - 80, r.random(n) * 2080
    v, dx, sw, ph0 = 330 + 520 * z, -40 - 60 * z, 10 + 16 * r.random(n), r.random(n) * 6.28; t = f / FPS; m = np.zeros((H, W), np.float32)
    for q in range(n):
        x = X[q] + dx[q] * t + sw[q] * np.sin(1.7 * t + ph0[q]); y = (Y[q] + v[q] * t) % 2080 - 80; l = v[q] / 95; th = 3 + 5 * z[q]
        c = np.zeros((40, 40), np.float32); s = 8; big = np.zeros((40 * s // 2, 40 * s // 2), np.float32)
        cv2.line(big, (80, int(80 - l * 2)), (int(80 + dx[q] / v[q] * l * 4), int(80 + l * 2)), 1.0, max(1, int(th * 4)), cv2.LINE_AA)
        c = cv2.GaussianBlur(cv2.resize(big, (40, 40), interpolation=cv2.INTER_AREA), (0, 0), .7 + 1.1 * z[q]); xi, yi = int(x) - 20, int(y) - 20
        near = ((x - face[0]) / face[2]) ** 2 + ((y - face[1]) / face[3]) ** 2; c *= min(1, max(0, (near - 1) / .5))      # 얼굴 앞은 비우기
        a0, a1, b0, b1 = max(0, yi), min(H, yi + 40), max(0, xi), min(W, xi + 40)
        if a0 < a1 and b0 < b1: m[a0:a1, b0:b1] = np.maximum(m[a0:a1, b0:b1], c[a0 - yi:a1 - yi, b0 - xi:b1 - xi] * (.62 + .3 * z[q]))
    m = m[..., None]; return im * (1 - m) + np.float32([252, 250, 248]) * m
LUT = ((np.arange(256) / 255 - .5) * 1.11 + .505).clip(0, 1); LUT = (LUT * 255).round().astype(np.uint8)
def draw(job):
    i, f = job; S = SHOT[i]; N = length(S); t = f / FPS; u = f / max(1, N - 1)
    if S['src'] == 'photo':
        x, y, w = S['box']; z = 1 + (S['to'] - 1) * u; k = W / w * z; cx, cy = S['at']; ox, oy = cx - (cx - x) / z, cy - (cy - y) / z
        im = cv2.warpAffine(ph, np.float32([[k, 0, -ox * k], [0, k, -oy * k]]), (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); im = flakes(im.astype(np.float32), S['seed'], f, ((1300 - ox) * k, (985 - oy) * k, 150 * k, 185 * k))
    else:
        j = round(S['a'] * FPS) + f; im = FR[S['src'], j]
        if S['src'] == 'mach':
            z0, z1, X = S['zoom']; e = ease((t - .30) / .50) if z0 == 1 else 1; k = (1 + z1 * e + .08 * max(0, t - .8)) if z0 == 1 else z0 + z1 * t; mx, my = TR[j]; tx, ty = X * e + mx * (1 - e), 800 * e + my * (1 - e)
            if e > .15: im = clean(j)
            im = cv2.warpAffine(im, np.float32([[k, 0, tx - mx * k], [0, k, ty - my * k]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            if e > .5: im = cv2.addWeighted(im, 1.8, cv2.GaussianBlur(im, (0, 0), 3), -.8, 0)
        im = LUT[im].astype(np.float32); im += (im - cv2.resize(cv2.GaussianBlur(cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 6), (W, H))) * .20
        im = im.clip(0, 255); g = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2GRAY)[..., None].astype(np.float32); im = g + (im - g) * 1.17   # 눈이 또렷이 보이게, 사진 색과 비슷하게
    im = im.round().clip(0, 255).astype(np.uint8)
    for s, q, al, col, y0, y1, x0, x1 in png.get(i, []):
        if s <= t < q:
            k = 1.0 if s <= 0 else min(1, (f - np.ceil(s * FPS) + 1) / 3)
            r = im[y0:y1, x0:x1].astype(np.float32); im[y0:y1, x0:x1] = (r * (1 - al * k) + col * al * k).round().clip(0, 255).astype(np.uint8)
    return im.tobytes()
if __name__ == '__main__':
    enc = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                    '-c:v', 'libx264', '-crf', '17', '-maxrate', '16M', '-bufsize', '32M', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{D}/video.mp4'], stdin=sp.PIPE)
    with mp.get_context('fork').Pool(4) as pool:
        for im in pool.imap(draw, [(i, f) for i, S in enumerate(SHOT) for f in range(length(S))], chunksize=2): enc.stdin.write(im)
    enc.stdin.close(); assert enc.wait() == 0
    # ---- 소리: 현장 소리만. 기계 우는 소리(1318Hz 줄기)는 평소엔 줄이고, 눈 기계가 보일 때만 그대로
    import wave
    A = {}
    run(['-i', f'{D}/mach.wav', '-af', 'highpass=f=90,treble=g=-5:f=4500,lowpass=f=9000', f'{D}/mach_eq.wav']); os.replace(f'{D}/mach_eq.wav', f'{D}/mach_on.wav')
    for k in vid:
        run(['-i', f'{D}/{k}.wav', '-af', 'highpass=f=90,equalizer=f=1318:t=q:w=18:g=-16,equalizer=f=2636:t=q:w=20:g=-14,equalizer=f=3953:t=q:w=22:g=-16,lowpass=f=7500,afftdn=nr=8:nf=-38:tn=1', f'{D}/{k}_soft.wav'])
        for q in (f'{k}_soft',) + (('mach_on',) if k == 'mach' else ()):
            w = wave.open(f'{D}/{q}.wav'); A[q] = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768; w.close()
    T = sum(length(s) for s in SHOT) / FPS; mix = np.zeros((int(T * SR) + SR, 2), np.float32); t = 0; h = .08; at = {'photo0': ('snow_soft', 6.50), 'photo1': ('snow_soft', 4.50)}; np_ = 0
    for S in SHOT:
        n = length(S) / FPS
        if S['src'] == 'photo': k, a = at[f'photo{np_}']; np_ += 1
        else: k, a = ('mach_on', S['a']) if S['src'] == 'mach' else ('snow_soft', S['a'])
        s0 = max(0, a - h); x = A[k][int(s0 * SR):int((a + n + h) * SR)].copy(); q = int(2 * h * SR); e = np.ones(len(x), np.float32); e[:q] = np.linspace(0, 1, q); e[-q:] *= np.linspace(1, 0, q); x *= e[:, None] * (1.0 if k == 'mach_on' else 1.45)
        p = int((t - (a - s0)) * SR); p0 = max(0, p); x = x[p0 - p:]; mix[p0:p0 + len(x)] += x; t += n
    mix = mix[:int(T * SR)]; q = int(.25 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]
    w = wave.open(f'{D}/mix.wav', 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).clip(-32768, 32767).astype(np.int16).tobytes()); w.close()
    run(['-i', f'{D}/video.mp4', '-i', f'{D}/mix.wav', '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-22:TP=-3:LRA=11,aresample=48000', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT])
    print(f'{T:.2f}초')
