#!/usr/bin/env python3
"""뽀글이(봉지 라면) 영상 (12/26 밤 촬영) — 군대에서 이렇게 먹었다 → 만드는 법 → 한국에선 안 쪼갠 나무젓가락 사이에 끼우는데 여기선 못 찾아서 집게로 → 조사 1위 → 군사훈련 질문
python3 build.py <영상 폴더> <작업폴더> <out.mp4>
- 12/27: 「분대장이 와서 한 입만」 콩트는 유치하다고 해서 버림(배심원도 6:0 유죄). 형이 실제로 한 말만 담백하게.
- 소리는 현장 소리만(효과음 없음), 자막은 흰색만, 자막 한 줄마다 화면에 보이는 것과 맞춤.
- IMG_8622는 봉지 뒷면 QR이 보여서 안 씀. 8626은 폰을 눕혀 저장된 것이라 바로 세움. 색은 클립마다 맞춤."""
import sys, os, json, glob, wave, subprocess as sp, cv2, numpy as np
SRC, D, OUT = sys.argv[1:4]
os.makedirs(D, exist_ok=True); W, H, FPS, SR = 1080, 1920, 30, 48000
SDR = ('zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=reinhard:param=0.6:desat=0:peak=4,'
       'zscale=t=bt709:m=bt709:r=tv,format=yuv420p')
WARM = ',format=gbrp,colorchannelmixer=rr=1.0:gg=0.955:bb=0.86,eq=gamma=0.94'      # 차가운 두 클립을 따뜻한 두 클립에 맞춤
CLIP = {'면': (8623, WARM, -2), '물': (8624, '', -8), '집게': (8625, WARM, None), '완성': (8626, ',transpose=1', -8)}  # 원본, 색/방향, 제일 큰 소리(dB)
SEG = [  # (장면, 시작, 끝, 자막, 모양, 천천히 다가가기)
 ('완성', 0.00, 1.90, '在韩国当兵的时候<br>我们都这样吃泡面', 'h', 0),
 ('면', 7.85, 9.60, '不用锅，也不用洗碗<small>韩语叫 <k>뽀글이</k>（波咕里）</small>', 'c', 0),
 ('면', 3.25, 4.70, '面掰两半，调料放进去', 'c', 0),
 ('물', 0.00, 1.65, '开水直接倒进去', 'c', 0),
 ('집게', 0.00, 2.40, '在韩国是夹在木筷子中间<small>没掰开的一次性筷子</small>', 'c', 0),      # 12/27 사용자가 말해 준 그대로, 질문·부탁으로 바꾸지 않기
 ('집게', 2.40, 4.60, '这边没找到，就用了夹子<small>等3分钟</small>', 'c', 1),
 ('완성', 2.00, 3.27, '韩国军队电台调查过<br>偷偷吃最香的，它是第1名', 'c', 0),          # 3.27~4.33초는 카메라가 휙 흔들려서 뺌
 ('완성', 4.33, 5.55, '韩国军队电台调查过<br>偷偷吃最香的，它是第1名', '=', 0),          # '=' 앞 자막 그대로 이어감
 ('완성', 5.55, 7.95, '你们军训的时候<br>偷吃过什么？', 'c', 0),
]
CSS = """@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
@import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;text-align:center;font:400 68px/1.34 'LXGW WenKai Screen';
-webkit-text-stroke:1.6px #fff;text-shadow:0 0 4px rgba(0,0,0,.95),0 0 10px rgba(0,0,0,.8),0 2px 30px rgba(0,0,0,.65),0 0 70px rgba(0,0,0,.55)}
.h{position:absolute;left:0;right:0;top:280px;font-size:104px;line-height:1.24;-webkit-text-stroke-width:2.6px}.c{position:absolute;left:0;right:0;bottom:470px}
small{display:block;font-size:50px;margin-top:10px;-webkit-text-stroke-width:1.2px}k{font-family:'Gowun Dodum'}"""

def run(a): sp.run(['ffmpeg', '-y', '-v', 'error'] + a, check=True)
def base(n):
    s, vf, _ = CLIP[n]; f = glob.glob(f'{SRC}/*IMG_{s}.mov')[0]; v, a = f'{D}/v3_{n}.mp4', f'{D}/v3_{n}.wav'
    if not os.path.exists(a):
        run(['-i', f, '-vf', f'{SDR}{vf},fps={FPS},scale={W}:{H},setsar=1,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', v])
        run(['-i', f, '-vn', '-af', f'aresample={SR},highpass=f=90,afftdn=nr=14:nf=-48', '-ac', '1', '-c:a', 'pcm_s16le', a])
    return v, a
def shots():
    jobs = [{'out': f'{D}/cap_{i}.png', 'html': f'<style>{CSS}</style><div class={'c' if s[4] == '=' else s[4]}>{s[3]}</div>'} for i, s in enumerate(SEG)]
    json.dump(jobs, open(f'{D}/jobs.json', 'w'))
    sp.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});const ok=await p.evaluate(async()=>{const z="50px 'LXGW WenKai Screen'",t=document.querySelector('div').innerText.replace(/[^\u4e00-\u9fff]/g,''),k=document.querySelector('k');
await document.fonts.load(z,t);if(k)await document.fonts.load("50px 'Gowun Dodum'",k.innerText);return document.fonts.check(z,t)&&(!k||document.fonts.check("50px 'Gowun Dodum'",k.innerText))});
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
pushN = sum(round((b - a) * FPS) for _, a, b, _, _, p in SEG if p); k = 0
for i, (n, a, b, cap, cls, push) in enumerate(SEG):
    png = cv2.imread(f'{D}/cap_{i}.png', -1).astype(np.float32); al, col = png[..., 3:] / 255, png[..., :3]
    ys, xs = np.where(al[..., 0] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; al, col = al[y0:y1, x0:x1], col[y0:y1, x0:x1]
    N = round((b - a) * FPS); cuts.append((T / FPS, n, a, b))
    for f in range(N):
        j = round(a * FPS) + f; L = len(frames[n]); j = j if j < L else 2 * (L - 1) - j
        im = cv2.imdecode(frames[n][j], 1)
        if push:                                       # 조용해지는 순간만 아주 천천히 다가감(1.00 → 1.07)
            u = k / max(1, pushN - 1); u = u * u * (3 - 2 * u); z = 1 + .07 * u; k += 1
            im = cv2.warpAffine(im, np.float32([[z, 0, W/2*(1-z)], [0, z, H*.47*(1-z)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        g = 1.0 if i == 0 or cls == '=' else min(1, (f + 1) / 4)     # 자막은 0.13초에 걸쳐 나타남(첫 화면은 바로)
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
run(['-i', f'{D}/video.mp4', '-i', f'{D}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-shortest', '-movflags', '+faststart', OUT])
for (t, n, a, b), s in zip(cuts, SEG): print(f'{t:5.2f}~{t+b-a:5.2f} {n} {s[3]}')
