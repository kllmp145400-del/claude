#!/usr/bin/env python3
"""333cafe 눈 영상 — 전부 형 원본 4K 두 개(IMG_1373·1374)로 만든 판(장면은 me.py)
눈 맞으며 걸어옴 「下雪了！」(첫 화면 = 커버) → 신나서 한 바퀴 통째로 → 하늘 봄 「抬头一看」 → 돌던 그 화면 왼쪽 위로 확대하니 눈 뿜는 기계 「是造雪机」 → 한국에선 첫눈을 좋아하는 사람과 본다는데(머리 만지기) 나는 기계랑 봄(웃으며 손 모으기) → 돌아서며 카메라 보고 질문
python3 build.py <IMG_8791(기계 소리)> <IMG_8790(현장 소리)> <me.py가 만든 폴더> <작업폴더> <out.mp4>
- 자막은 형 머리 위쪽에(얼굴·옷을 가리지 않게). 소리는 현장 소리만, 눈 기계가 보일 때만 기계 소리를 조금 키움."""
import sys, os, json, multiprocessing as mp, subprocess as sp, cv2, numpy as np
W, H, SR = 1080, 1920, 48000; FPS = int(os.environ.get('FPS', 60))      # 60 = smooth60.py 장면, 30 = me.py 장면
MACH, SNOW, ME, D, OUT = sys.argv[1:6]; SONG = (sys.argv + [''])[6]; os.makedirs(D, exist_ok=True)      # SONG = 형이 고른 노래가 든 파일(없으면 현장 소리만)
def cap(w, y, b=''): return ''.join(f'<p class=w>{x}</p>' for x in w) + (f'<p class=y>{y}</p>' if y else '') + b
KO = '<p class=b><k>눈 온다!</k>（努农哒）</p>'
# src(me 장면 이름), cap [(나오는 때, 사라지는 때, 내용, 모양)]
SHOT = [
 dict(src='walk', cap=[(0, 9, '<p class=t><e>❄️</e> 来成都4个月，头一回</p>' + cap(['川大旁边'], '下雪了！', KO), 'h')]),
 dict(src='spin', cap=[(0, 9, cap(['我高兴得'], '原地转圈'), 'c big')]),
 dict(src='look', cap=[(0, 9, cap(['抬头一看'], '&nbsp;'), 'c big')]),
 dict(src='mach', cap=[(0, 9, cap(['抬头一看'], '&nbsp;'), 'c big'), (.30, 9, cap(['&nbsp;'], '是造雪机'), 'c big')]),
 dict(src='hair', cap=[(0, 9, cap(['韩国人说，初雪要', '&nbsp;'], ''), 'c two'), (.63, 9, cap(['&nbsp;', '和喜欢的人一起看'], ''), 'c two')]),
 dict(src='stand', cap=[(0, 9, cap(['这个冬天的初雪'], '我和造雪机看的'), 'c')]),
 dict(src='turn', cap=[(0, 9, cap(['你上次看雪'], '是和谁？'), 'c big')]),
]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@800&family=Noto+Color+Emoji&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;text-align:center;font:900 90px/1.2 'Noto Sans SC'}
.w,.y,.b{-webkit-text-stroke:16px #15110e;paint-order:stroke fill;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45))}.y{color:#ffe14b}
.h{position:absolute;inset:0;padding-top:258px;background:linear-gradient(rgba(0,0,0,.10),rgba(0,0,0,.34) 18%,rgba(0,0,0,.30) 30%,rgba(0,0,0,0) 43%)}
.t{display:inline-block;background:#e6364e;font-size:56px;font-weight:700;padding:8px 34px 11px;border-radius:50px;transform:rotate(-2deg)}
.h .w{font-size:92px;margin-top:4px}.h .y{font-size:176px;line-height:1.05;-webkit-text-stroke-width:22px}.b{font-size:50px;-webkit-text-stroke-width:12px;margin-top:4px}
.c{position:absolute;left:0;right:0;top:300px}.c .w{font-size:78px}.c .y{font-size:106px;-webkit-text-stroke-width:18px}.two .w{font-size:88px;-webkit-text-stroke-width:16px}.big .w{font-size:78px}.big .y{font-size:138px;-webkit-text-stroke-width:22px;line-height:1.12}
k{font:800 58px 'Noto Sans KR';color:#93dbff}e{font-family:'Noto Color Emoji';font-weight:400;-webkit-text-stroke:0}"""
def run(a): sp.run(['ffmpeg', '-y', '-v', 'error'] + a, check=True)
vid = {'snow': SNOW, 'mach': MACH}                            # 소리만 씀
for k, f in vid.items():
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
def length(s): return len(ME_F[s['src']])
ME_F = {}
for s_ in SHOT:                                         # 보정해 둔 형 장면
    if s_['src'] in ME_F: continue
    c = cv2.VideoCapture(f"{ME}/{s_['src']}.mp4"); L = []
    while True:
        ok, im = c.read()
        if not ok: break
        L.append(cv2.imencode('.jpg', im, [1, 98])[1])
    ME_F[s_['src']] = L
def draw(job):
    i, f = job; t = f / FPS; im = cv2.imdecode(ME_F[SHOT[i]['src']][f], 1)
    for s, q, al, col, y0, y1, x0, x1 in png.get(i, []):
        if s <= t < q:
            k = 1.0 if s <= 0 else min(1, (f - np.ceil(s * FPS) + 1) / (FPS / 10))
            r = im[y0:y1, x0:x1].astype(np.float32); im[y0:y1, x0:x1] = (r * (1 - al * k) + col * al * k).round().clip(0, 255).astype(np.uint8)
    return im.tobytes()
if __name__ == '__main__':
    enc = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                    '-c:v', 'libx264', '-crf', '15', '-maxrate', '20M', '-bufsize', '40M', '-preset', 'slow', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{D}/video.mp4'], stdin=sp.PIPE)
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
    T = sum(length(s) for s in SHOT) / FPS; mix = np.zeros((int(T * SR) + SR, 2), np.float32); t = 0; h = .08; AT = {}
    for S in SHOT:
        n = length(S) / FPS
        k, a = ('mach_on', 1.10) if S['src'] == 'mach' else ('snow_soft', AT.setdefault(S['src'], .2 + sum(length(q) / FPS for q in SHOT[:SHOT.index(S)] if q['src'] != 'mach') % 5.8))
        s0 = max(0, a - h); x = A[k][int(s0 * SR):int((a + n + h) * SR)].copy(); q = int(2 * h * SR); e = np.ones(len(x), np.float32); e[:q] = np.linspace(0, 1, q); e[-q:] *= np.linspace(1, 0, q); x *= e[:, None] * (1.0 if k == 'mach_on' else 1.45)
        p = int((t - (a - s0)) * SR); p0 = max(0, p); x = x[p0 - p:]; mix[p0:p0 + len(x)] += x; t += n
    mix = mix[:int(T * SR)]; q = int(.25 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]
    w = wave.open(f'{D}/mix.wav', 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).clip(-32768, 32767).astype(np.int16).tobytes()); w.close()
    if SONG:                                                 # 형 편집본의 노래만, 크기만 맞춤(끝 0.15초만 자연스럽게)
        run(['-i', f'{D}/video.mp4', '-i', SONG, '-map', '0:v', '-map', '1:a', '-af', f'loudnorm=I=-14:TP=-1.5:LRA=11:linear=true,aresample=48000,afade=t=out:st={T - .15:.3f}:d=0.15', '-t', f'{T:.3f}', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT]); print(f'{T:.2f}초 노래판'); sys.exit()
    run(['-i', f'{D}/video.mp4', '-i', f'{D}/mix.wav', '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-22:TP=-3:LRA=11,aresample=48000', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT])
    print(f'{T:.2f}초')
