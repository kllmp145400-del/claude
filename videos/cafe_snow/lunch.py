#!/usr/bin/env python3
"""더우인 점심 눈 영상(12/30): 형이 고른 5초(IMG_1373 원본 4K 0~4.95초, 한 장도 안 빼고 속도 그대로)를 트리 영상과 이어 붙임
올려다봄 1.2초 → 형 눈에 보이는 눈(트리 IMG_8790) 0.87초 → 걸어 나와 웃으며 한 바퀴 3.75초 → 「抬头一看，是造雪机」(기계가 잘 보이는 트리 IMG_8791) 2.3초
K4=.. python3 lunch.py <IMG_8790> <IMG_8791> <작업폴더> <자막판.mp4> <자막없는판.mp4>
얼굴·몸 보정 없음. 자막은 형 머리 위와 기계 옆에만(다리에 얹지 않기). 트리 두 개는 HDR이라 형 장면 밝기에 맞춰 일반 밝기로 바꾸는 것만."""
import sys, os, json, wave, subprocess as sp, multiprocessing as mp, numpy as np, cv2
W, H, SR = 1080, 1920, 48000; TREE, MACH, D, OUT, RAW = sys.argv[1:6]; K = os.environ['K4'] + '/f73/'; os.makedirs(D, exist_ok=True); cv2.setNumThreads(1)
CUT, T0, TN, M0, MN = 72, 2.5, 26, .2, 69                       # 형 장면을 끊는 곳(하늘 볼 때), 트리 시작 초·장수(1초 30장), 기계 시작 초·장수
SEQ = [('me', i) for i in range(CUT)] + [('tree', i // 2) for i in range(2 * TN)] + [('me', i) for i in range(CUT, 297)] + [('mach', i // 2) for i in range(2 * MN)]
A, B = CUT + 2 * TN, len(SEQ) - 2 * MN; L = len(SEQ) / 60
TM = "zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl={},format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=.3:desat=0,zscale=t=bt709:m=bt709:r=tv,scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=bgr24"
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@900&family=Noto+Sans+KR:wght@800&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;color:#fff;text-align:center;font:900 84px/1.2 'Noto Sans SC'}
p{-webkit-text-stroke:14px #15110e;paint-order:stroke fill;filter:drop-shadow(0 5px 12px rgba(0,0,0,.45))}.y{color:#ffe14b;font-size:158px;line-height:1.08;-webkit-text-stroke-width:20px}
.b{font:800 48px/1.3 'Noto Sans KR';color:#a9e3ff;-webkit-text-stroke-width:11px;margin-top:6px}div{position:absolute;left:0;right:0}svg{position:absolute;left:0;top:0}i{font-style:normal;margin-right:-.62em}"""
CAP = [(0, A, "<div style='top:268px'><p>川大旁边</p><p class=y>下雪了<i>！</i></p><p class=b>눈 온다!</p></div>"),
       (B + 6, len(SEQ), "<div style='top:640px'><p>抬头一看</p></div>"),
       (B + 30, len(SEQ), "<svg width=1080 height=1920 fill=none stroke-linecap=round stroke-linejoin=round><g stroke=#15110e stroke-width=22><path d='M600 632 Q540 610 512 540 M500 588 L508 532 L560 556'/></g><g stroke=#ffe14b stroke-width=11><path d='M600 632 Q540 610 512 540 M500 588 L508 532 L560 556'/></g></svg><div style='top:741px'><p class=y>是造雪机</p><p class=b>눈 기계였다</p></div>")]


def grab(f, key, t, n, npl):
    b = sp.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', f, '-vf', TM.format(npl), '-frames:v', str(n), '-f', 'rawvideo', '-'], stdout=sp.PIPE, check=True).stdout; assert len(b) == n * W * H * 3, (key, len(b))
    for i in range(n): np.save(f'{D}/{key}{i}.npy', np.frombuffer(b, np.uint8, W * H * 3, i * W * H * 3).reshape(H, W, 3))


def caps():
    json.dump([{'out': f'{D}/c{i}.png', 'html': f'<style>{CSS}</style>{c[2]}'} for i, c in enumerate(CAP)], open(f'{D}/jobs.json', 'w'))
    sp.run(['node', '-e', """const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});if(!await p.evaluate(async()=>{const t=document.body.innerText,z=t.replace(/[^\\u4e00-\\u9fff]/g,''),k=t.replace(/[^\\uac00-\\ud7a3]/g,'');await document.fonts.load("900 80px 'Noto Sans SC'",z);if(k)await document.fonts.load("800 48px 'Noto Sans KR'",k);return document.fonts.check("900 80px 'Noto Sans SC'",z)&&(!k||document.fonts.check("800 48px 'Noto Sans KR'",k))}))throw 'font';await p.waitForTimeout(200);await p.screenshot({path:j.out,omitBackground:true})}await b.close()})()""", f'{D}/jobs.json'], check=True)


def draw(n):
    k, i = SEQ[n]; im = cv2.resize(cv2.imread(f'{K}{i:04d}.jpg'), (W, H), interpolation=cv2.INTER_AREA) if k == 'me' else np.load(f'{D}/{k}{i}.npy'); a = im.tobytes()
    for (s, e, _), p in zip(CAP, PNG):
        if s <= n < e:
            q = 1 if s == 0 else min(1, (n - s + 1) / 6); al = p[..., 3:].astype(np.float32) / 255 * q; im = (im * (1 - al) + p[..., :3] * al).round().astype(np.uint8)
    return a, im.tobytes()


def sound():
    def rd(f, af): sp.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-vn', '-af', af, '-ac', '2', '-ar', str(SR), '-c:a', 'pcm_s16le', f'{D}/a.wav'], check=True); w = wave.open(f'{D}/a.wav'); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768
    soft = 'highpass=f=90,equalizer=f=1318:t=q:w=18:g=-16,equalizer=f=2636:t=q:w=20:g=-14,equalizer=f=3953:t=q:w=22:g=-16,lowpass=f=7500,afftdn=nr=8:nf=-38:tn=1'
    s, m = rd(TREE, soft), rd(MACH, 'highpass=f=90,treble=g=-5:f=4500,lowpass=f=9000'); n = int(L * SR); b = int(B / 60 * SR); h = int(.08 * SR); mix = s[int(.3 * SR):int(.3 * SR) + n] * 1.45; r = np.linspace(0, 1, 2 * h)[:, None]
    e = np.zeros((n, 1), np.float32); e[b - h:b + h] = r; e[b + h:] = 1; x = np.zeros_like(mix); o = int(M0 * SR) - h; y = m[max(0, o):][:n - b + h]; x[b - h:b - h + len(y)] = y; mix = mix * (1 - e) + x * e; q = int(.25 * SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]
    w = wave.open(f'{D}/mix.wav', 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).clip(-32768, 32767).astype(np.int16).tobytes()); w.close()


if __name__ == '__main__':
    P = [mp.Process(target=f, args=a) for f, a in ((grab, (TREE, 'tree', T0, TN, os.environ.get('NPLT', '430'))), (grab, (MACH, 'mach', M0, MN, os.environ.get('NPLM', '400'))), (caps, ()), (sound, ()))]
    [p.start() for p in P]; [p.join() for p in P]; assert all(p.exitcode == 0 for p in P)
    PNG = [cv2.imread(f'{D}/c{i}.png', -1) for i in range(len(CAP))]
    E = [sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '60', '-i', '-', '-i', f'{D}/mix.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-maxrate', '26M', '-bufsize', '40M', '-preset', 'veryfast' if os.environ.get('FAST') else 'medium',
                   '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-af', 'loudnorm=I=-22:TP=-3:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-t', f'{L:.4f}', '-movflags', '+faststart', o], stdin=sp.PIPE) for o in (RAW, OUT)]
    with mp.get_context('fork').Pool(4) as pool:
        for fr in pool.imap(draw, range(len(SEQ)), chunksize=2):
            for e, b in zip(E, fr): e.stdin.write(b)
    for e in E: e.stdin.close()
    assert all(e.wait() == 0 for e in E); print(OUT, f'{L:.2f}초', '형', 297, '트리', TN, '기계', MN, '끊는 곳', round(CUT / 60, 2), round(A / 60, 2), round(B / 60, 2))
