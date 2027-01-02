#!/usr/bin/env python3
"""뽀글이(봉지 라면) 영상 — 12/27 사용자: 19.7만 나온 빅시 영상처럼. 10.8초, 첫 화면이 곧 표지(빨간 태그·굵은 흰 글씨·아주 큰 노란 단어·파란 한국어), 뒤는 흰+노랑 두 줄 자막
python3 build.py <영상 폴더> <작업폴더> <out.mp4>
- 콩트·「젓가락 어디 팔아요?」 같은 도와줘 질문은 유치하다고 해서 버림. 형이 실제로 한 말만.
- 소리는 현장 소리만(효과음 없음). 자막 한 줄마다 화면에 보이는 것과 맞춤.
- IMG_8622는 봉지 뒷면 QR이 보여서 안 씀. 8626은 폰을 눕혀 저장된 것이라 바로 세움. 색은 클립마다 맞춤.
- 담백판(흰 글씨만, 16초)은 이 파일의 바로 앞 커밋에 있음.
- v14(1/2): 「第1名」→「第一名」, 봉지의 「4包入」가 보이는 장면은 조금 당겨서 숫자를 화면 밖으로(샤오홍슈가 영어+숫자를 아이디로 오해), 「偷吃的」→「偷吃榜」(중국어로 더 자연스러움)."""
import sys, os, json, glob, wave, subprocess as sp, cv2, numpy as np
SRC, D, OUT = sys.argv[1:4]
os.makedirs(D, exist_ok=True); W, H, FPS, SR = 1080, 1920, 30, 48000
SDR = ('zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=reinhard:param=0.6:desat=0:peak=4,'
       'zscale=t=bt709:m=bt709:r=tv,format=yuv420p')
WARM = ',format=gbrp,colorchannelmixer=rr=1.0:gg=0.955:bb=0.86,eq=gamma=0.94'      # 차가운 두 클립을 따뜻한 두 클립에 맞춤
CLIP = {'면': (8623, WARM, -2), '물': (8624, '', -8), '집게': (8625, WARM, None), '완성': (8626, ',transpose=1', -8)}  # 원본, 색/방향, 제일 큰 소리(dB)
def cap(w, y): return f'<p class=w>{w}</p><p class=y>{y}</p>'
SEG = [  # (장면, 시작, 끝, 자막, 모양, 천천히 다가가기)
 ('완성', 0.00, 1.80, '<p class=t><e>🍜</e> 来中国后第一次这样吃</p><p class=w>韩国军人偷吃榜</p><p class=y>第一名</p><p class=b><k>뽀글이</k> ＝用袋子泡的面</p>', 'h', 0),
 ('면', 7.90, 9.20, cap('不用锅', '也不用洗碗'), 'c', 0, (1.24, .62, 1)),              # 봉지 위쪽 「4包入」가 화면 밖으로 나가게 조금 당김(글자만 지우면 흔들리는 장면이라 티가 남)
 ('면', 3.60, 4.70, cap('面和调料', '全放袋子里'), 'c', 0),
 ('물', 0.00, 1.25, cap('开水', '直接倒进去'), 'c', 0),
 ('집게', 0.00, 2.10, cap('在韩国用没掰开的筷子夹', '家里没有，用夹子'), 'c', 1),        # 1/2 「这边没有」→「家里没有」(중국에도 붙은 젓가락이 있으니 「여긴 없다」는 틀린 말이 될 수 있음)
 ('완성', 4.35, 5.60, cap('等几分钟', '还是当兵时的味道'), 'c', 0, (1.11, 0, .62)),            # 오른쪽 끝 「4包入」가 화면 밖으로 나가게 조금 당김
 ('완성', 5.60, 7.60, cap('你们军训的时候', '偷吃过什么？'), 'c', 0, (1.11, 0, .62)),                     # 6.37초에서 되감아 이어 씀(움직임 거의 없음)
]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@800&family=Noto+Color+Emoji&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;text-align:center;font:900 90px/1.2 'Noto Sans SC'}
.w,.y,.b{-webkit-text-stroke:16px #15110e;paint-order:stroke fill;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45))}.y{color:#ffe14b}
.h{position:absolute;inset:0;padding-top:297px;background:linear-gradient(rgba(0,0,0,.62),rgba(0,0,0,.5) 30%,rgba(0,0,0,.3) 43%,rgba(0,0,0,0) 52%)}
.t{display:inline-block;background:#e6364e;font-size:46px;font-weight:700;padding:10px 34px 13px;border-radius:50px;transform:rotate(-2deg)}
.h .w{font-size:116px;margin-top:14px}.h .y{font-size:262px;line-height:1.06;-webkit-text-stroke-width:26px}.b{font-size:58px;-webkit-text-stroke-width:12px;margin-top:4px}
.c{position:absolute;left:0;right:0;bottom:452px}.c .w{font-size:75px}.c .y{font-size:102px}k{font:800 64px 'Noto Sans KR';color:#93dbff}e{font-family:'Noto Color Emoji';font-weight:400}"""

def run(a): sp.run(['ffmpeg', '-y', '-v', 'error'] + a, check=True)
def base(n):
    s, vf, _ = CLIP[n]; f = glob.glob(f'{SRC}/*IMG_{s}.mov')[0]; v, a = f'{D}/v3_{n}.mp4', f'{D}/v3_{n}.wav'
    if not os.path.exists(a):
        run(['-i', f, '-vf', f'{SDR}{vf},fps={FPS},scale={W}:{H},setsar=1,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', v])
        run(['-i', f, '-vn', '-af', f'aresample={SR},highpass=f=90,afftdn=nr=14:nf=-48', '-ac', '1', '-c:a', 'pcm_s16le', a])
    return v, a
def shots():
    jobs = [{'out': f'{D}/cap_{i}.png', 'html': f'<style>{CSS}</style><div class={s[4]}>{s[3]}</div>'} for i, s in enumerate(SEG)]
    json.dump(jobs, open(f'{D}/jobs.json', 'w'))
    sp.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});const ok=await p.evaluate(async()=>{const z="900 50px 'Noto Sans SC'",t=document.querySelector('div').innerText.replace(/[^\u4e00-\u9fff]/g,''),k=document.querySelector('k'),q="800 50px 'Noto Sans KR'";
await document.fonts.load(z,t);await document.fonts.load("700 50px 'Noto Sans SC'",t);if(k){await document.fonts.load(q,k.innerText);await document.fonts.load("50px 'Noto Color Emoji'",'🍜')}return document.fonts.check(z,t)&&(!k||document.fonts.check(q,k.innerText))});
if(!ok)throw 'font';await p.waitForTimeout(300);await p.screenshot({path:j.out,omitBackground:true});}await b.close()})()""", f'{D}/jobs.json'], check=True)

for n in CLIP: base(n)
shots()
# ---- 화면
frames = {}
for n in CLIP:
    c = cv2.VideoCapture(f'{D}/v3_{n}.mp4'); L = []
    while True:
        ok, im = c.read()
        if not ok: break
        L.append(cv2.imencode('.jpg', im, [1, 98])[1])
    frames[n] = L
enc = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                '-c:v', 'libx264', '-crf', '18', '-maxrate', '12M', '-bufsize', '24M', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{D}/video.mp4'], stdin=sp.PIPE)
T, cuts = 0, []
pushN = sum(round((s[2] - s[1]) * FPS) for s in SEG if s[5]); k = 0
for i, (n, a, b, cap, cls, push, *opt) in enumerate(SEG):
    png = cv2.imread(f'{D}/cap_{i}.png', -1).astype(np.float32); al, col = png[..., 3:] / 255, png[..., :3]
    ys, xs = np.where(al[..., 0] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; al, col = al[y0:y1, x0:x1], col[y0:y1, x0:x1]
    N = round((b - a) * FPS); cuts.append((T / FPS, n, a, b))
    for f in range(N):
        j = round(a * FPS) + f; L = len(frames[n]); j = j if j < L else 2 * (L - 1) - j
        im = cv2.imdecode(frames[n][j], 1)
        if opt: z, ax, ay = opt[0]; im = cv2.warpAffine(im, np.float32([[z, 0, -(z-1)*W*ax], [0, z, -(z-1)*H*ay]]), (W, H), flags=cv2.INTER_LANCZOS4); im = cv2.addWeighted(im, 1.25, cv2.GaussianBlur(im, (0, 0), 1.2), -.25, 0)
        if push:                                       # 조용해지는 순간만 아주 천천히 다가감(1.00 → 1.07)
            u = k / max(1, pushN - 1); u = u * u * (3 - 2 * u); z = 1 + .07 * u; k += 1
            im = cv2.warpAffine(im, np.float32([[z, 0, W/2*(1-z)], [0, z, H*.47*(1-z)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        g = 1.0 if i == 0 else min(1, (f + 1) / 3)     # 자막은 0.1초에 걸쳐 나타남(첫 화면은 바로)
        r = im[y0:y1, x0:x1].astype(np.float32); im[y0:y1, x0:x1] = (r * (1 - al * g) + col * al * g).round().clip(0, 255).astype(np.uint8)
        enc.stdin.write(im.tobytes())
    T += N
enc.stdin.close(); enc.wait()
# ---- 소리: 장면마다 제일 큰 소리를 맞추고, 장면이 바뀔 때 0.12초 겹쳐 이음
def rd(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
snd = {n: rd(f'{D}/v3_{n}.wav') for n in CLIP}; mix = np.zeros(int(T / FPS * SR) + SR, np.float32); h = .06
def use(n):
    m = np.zeros(len(snd[n]), bool)
    for c, a, b, *_ in SEG:
        if c == n: m[int(a*SR):int(b*SR)] = True
    return np.abs(snd[n][m]).max()
for t, n, a, b in cuts:
    g = 10 ** (CLIP[n][2] / 20) / use(n) if CLIP[n][2] is not None else 8.0
    s0 = max(0, a - h); x = snd[n][int(s0*SR):int((b + h)*SR)] * min(g, 14)
    e = np.ones(len(x), np.float32); q = int(2*h*SR); e[:q] = np.linspace(0, 1, q)[:len(e[:q])]; e[-q:] *= np.linspace(1, 0, q)[-len(e[-q:]):]
    p = int((t - (a - s0)) * SR); mix[p:p+len(x)] += x * e
tone = snd['집게'][int(.3*SR):int(4.6*SR)]; mix += np.resize(np.concatenate([tone, tone[::-1]]), len(mix)) * 3    # 완전한 무음이 없게 같은 방의 조용한 공기 소리를 깔아 둠
mix = np.tanh(mix[:int(T / FPS * SR)] * 1.0) if np.abs(mix).max() > .95 else mix[:int(T / FPS * SR)]
w = wave.open(f'{D}/mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).clip(-32768, 32767).astype(np.int16).tobytes()); w.close()
run(['-i', f'{D}/video.mp4', '-i', f'{D}/mix.wav', '-map', '0:v', '-map', '1:a', '-af', 'volume=18dB,alimiter=limit=0.6:attack=2:release=80:level=false', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-shortest', '-movflags', '+faststart', OUT])
for (t, n, a, b), s in zip(cuts, SEG): print(f'{t:5.2f}~{t+b-a:5.2f} {n} {s[3]}')
