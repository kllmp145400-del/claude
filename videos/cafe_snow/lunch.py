#!/usr/bin/env python3
"""더우인 점심 눈 영상 「초설 소원」(12/30 사용자 「아주 자극적으로 재밌고 고퀄리티로」): 형이 고른 5초(IMG_1373 원본 4K 0~4.95초) + 트리 영상
성도에 눈이 온다! → 첫눈에 소원 빌면 이루어진대 → 얼른 여자친구를 빌며 한 바퀴 → 카메라가 위로 휙 → 눈 기계(노래 뚝, 기계 소리만) → 이 소원 유효해?
K4=.. python3 lunch.py <IMG_8790> <IMG_8791> <노래 파일 또는 -> <작업폴더> <out.mp4>      (12/30 사용자 「노래 그거 쓰지 마, 딴 거 쓸 거야」 → 최종은 - = 현장 소리만, 노래는 형이 앱에서)
장면이 바뀌는 때는 1분에 98.7박에 맞춤. 팔 벌린 순간과 마지막은 진짜 장면을 두 번씩 보여 줘서 절반 속도(새로 만든 장면 없음).
얼굴·몸 보정 없음. 자막은 형 머리 위와 기계 옆에만(다리에 얹지 않기). 효과음 없음. 담백한 판은 git 기록에 있음."""
import sys, os, json, wave, subprocess as sp, multiprocessing as mp, numpy as np, cv2
W, H, SR = 1080, 1920, 48000; TREE, MACH, SONG, D, OUT = sys.argv[1:6]; K = os.environ['K4'] + '/f73/'; os.makedirs(D, exist_ok=True); cv2.setNumThreads(1)
F = [0] + [round((3.53 + .30395 * k) * 60) for k in (-7, -3, 2, 4, 8)] + [477, 591]          # 장면이 바뀌는 곳(1초 60장)
T0, M0 = 2.45, .2; TN, MN = (F[2] - F[1] + 1) // 2, (F[6] - F[5] + 1) // 2                      # 트리·기계 영상에서 쓰는 시작 초와 장수(1초 30장)
ME = [lambda j: j, None, lambda j: 75 + j, lambda j: 166 + j // 2, lambda j: 185 + j, None, lambda j: 240 + j // 2]
SEQ = [(('tree', j // 2) if s == 1 else ('mach', j // 2) if s == 5 else ('me', ME[s](j))) for s in range(7) for j in range(F[s + 1] - F[s])]; L = len(SEQ) / 60; WO, WI = 7, 9
TM = "zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl={},format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=.3:desat=0,zscale=t=bt709:m=bt709:r=tv,scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=bgr24"
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@800&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;color:#fff;text-align:center;font:900 84px/1.2 'Noto Sans SC'}
p{-webkit-text-stroke:14px #15110e;paint-order:stroke fill;filter:drop-shadow(0 5px 12px rgba(0,0,0,.45))}.y{color:#ffe14b;font-size:158px;line-height:1.08;-webkit-text-stroke-width:20px}.s{font-size:146px}
.b{font:800 48px/1.3 'Noto Sans KR';color:#a9e3ff;-webkit-text-stroke-width:11px;margin-top:6px}div{position:absolute;left:0;right:0;top:282px}svg{position:absolute;left:0;top:0}i{font-style:normal;margin-right:-.62em}i.q{margin-right:-.53em}
.t{display:inline-block;background:#e6364e;font-size:60px;padding:6px 34px 10px;border-radius:50px;transform:rotate(-2deg);-webkit-text-stroke:0;margin-bottom:6px}"""
WISH = "<p>我赶紧许愿</p>"
CAP = [(0, F[1], "<div style='top:290px'><p class=t>韩国人当场疯了</p><p class=y>成都下雪了<i>！</i></p><p class=b>눈 온다!</p></div>"),
       (F[1], F[2], "<div><p>韩国人说</p><p class='y s'>初雪许愿最灵</p><p class=b>첫눈 오는 날 소원 빌면 이루어진대</p></div>"),
       (F[2], F[3], f"<div>{WISH}</div>"),
       (F[3], F[5] - WO, f"<div>{WISH}<p class=y>求个女朋友</p><p class=b>여자친구 생기게 해 주세요</p></div>"),
       (F[5] + WI - 2, F[6], "<div style='top:640px'><p>抬头一看</p></div>"),
       (F[5] + 30, F[6], "<svg width=1080 height=1920 fill=none stroke-linecap=round stroke-linejoin=round><g stroke=#15110e stroke-width=22><path d='M600 632 Q540 610 512 540 M500 588 L508 532 L560 556'/></g><g stroke=#ffe14b stroke-width=11><path d='M600 632 Q540 610 512 540 M500 588 L508 532 L560 556'/></g></svg><div style='top:741px'><p class=y>是造雪机</p><p class=b>눈 기계였다</p></div>"),
       (F[6], F[7], "<div><p>这愿望</p><p class=y>还算数吗<i class=q>？</i></p><p class=b>이 소원, 아직 유효해?</p></div>")]


def grab(f, key, t, n, npl):
    b = sp.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', f, '-vf', TM.format(npl), '-frames:v', str(n), '-f', 'rawvideo', '-'], stdout=sp.PIPE, check=True).stdout; assert len(b) == n * W * H * 3, (key, len(b))
    for i in range(n): np.save(f'{D}/{key}{i}.npy', np.frombuffer(b, np.uint8, W * H * 3, i * W * H * 3).reshape(H, W, 3))


def caps():
    json.dump([{'out': f'{D}/c{i}.png', 'html': f'<style>{CSS}</style>{c[2]}'} for i, c in enumerate(CAP)], open(f'{D}/jobs.json', 'w'))
    sp.run(['node', '-e', """const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});if(!await p.evaluate(async()=>{const t=document.body.innerText,z=t.replace(/[^\\u4e00-\\u9fff]/g,''),k=t.replace(/[^\\uac00-\\ud7a3]/g,'');await document.fonts.load("900 80px 'Noto Sans SC'",z);if(k)await document.fonts.load("800 48px 'Noto Sans KR'",k);return document.fonts.check("900 80px 'Noto Sans SC'",z)&&(!k||document.fonts.check("800 48px 'Noto Sans KR'",k))}))throw 'font';await p.waitForTimeout(200);await p.screenshot({path:j.out,omitBackground:true})}await b.close()})()""", f'{D}/jobs.json'], check=True)


def whip(im, p, s):                                            # 카메라가 왼쪽 위로 휙(화면은 오른쪽 아래로 밀리며 번짐). p=세기, s=+1 나가기 -1 들어오기
    d = s * p * p * 420; a = cv2.warpAffine(cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA), np.float32([[1, 0, d * .62], [0, 1, d * .78]]), (W // 2, H // 2), borderMode=cv2.BORDER_REFLECT_101)
    n = int(15 + 150 * p) | 1; k = np.zeros((n, n), np.float32); c = n // 2; cv2.line(k, (round(c - .62 * c), round(c - .78 * c)), (round(c + .62 * c), round(c + .78 * c)), 1, 1, cv2.LINE_AA)
    b = cv2.resize(cv2.filter2D(a, -1, k / k.sum(), borderType=cv2.BORDER_REFLECT_101), (W, H), interpolation=cv2.INTER_CUBIC); q = min(1, p * 4); return cv2.addWeighted(b, q, im, 1 - q, 0)


def draw(n):
    k, i = SEQ[n]; im = cv2.resize(cv2.imread(f'{K}{i:04d}.jpg'), (W, H), interpolation=cv2.INTER_AREA) if k == 'me' else np.load(f'{D}/{k}{i}.npy')
    if F[5] - WO <= n < F[5]: im = whip(im, (n - F[5] + WO + 1) / WO, 1)
    if F[5] <= n < F[5] + WI: im = whip(im, 1 - (n - F[5] + 1) / (WI + 1), -1)
    for (s, e, _), p in zip(CAP, PNG):
        if s <= n < e:
            q = min(1, (n - s + 1) / 5) if s in (F[3], F[5] + WI - 2, F[5] + 30) else 1; al = p[..., 3:].astype(np.float32) / 255 * q; im = (im * (1 - al) + p[..., :3] * al).round().astype(np.uint8)
    return im.tobytes()


def sound():
    def rd(f, af): sp.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-vn', '-af', af, '-ac', '2', '-ar', str(SR), '-c:a', 'pcm_s16le', f'{D}/a.wav'], check=True); w = wave.open(f'{D}/a.wav'); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768
    n = int(L * SR); c = int(F[5] / 60 * SR); mix = np.zeros((n, 2), np.float32); soft = 'highpass=f=90,equalizer=f=1318:t=q:w=18:g=-16,equalizer=f=2636:t=q:w=20:g=-14,equalizer=f=3953:t=q:w=22:g=-16,lowpass=f=7500,afftdn=nr=8:nf=-38:tn=1'
    s = (rd(SONG, 'volume=-1.8dB') if SONG != '-' else rd(TREE, soft)[int(.3 * SR):] * .8)[:c].copy(); s[-240:] *= np.linspace(1, 0, 240)[:, None]; mix[:c] = s                 # 노래를 넣는 판이면 눈 기계가 나오는 박자에서 뚝
    m = rd(MACH, 'highpass=f=90,treble=g=-5:f=4500,lowpass=f=9000')[int(M0 * SR):]; m = np.concatenate([m, m[::-1]])[:n - c] * float(os.environ.get('HUM', '.8')); m[:480] *= np.linspace(0, 1, 480)[:, None]; m[-9600:] *= np.linspace(1, 0, 9600)[:, None]; mix[c:] = m
    w = wave.open(f'{D}/mix.wav', 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).clip(-32768, 32767).astype(np.int16).tobytes()); w.close()


if __name__ == '__main__':
    if os.environ.get('SOUND'):                                 # 화면은 그대로, 소리만 다시: SOUND=<이미 만든 영상>
        sound(); sys.exit(sp.run(['ffmpeg', '-y', '-v', 'error', '-i', os.environ['SOUND'], '-i', f'{D}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{L:.4f}', '-movflags', '+faststart', OUT]).returncode)
    P = [mp.Process(target=f, args=a) for f, a in ((grab, (TREE, 'tree', T0, TN, os.environ.get('NPLT', '430'))), (grab, (MACH, 'mach', M0, MN, os.environ.get('NPLM', '430'))), (caps, ()), (sound, ()))]
    [p.start() for p in P]; [p.join() for p in P]; assert all(p.exitcode == 0 for p in P)
    PNG = [cv2.imread(f'{D}/c{i}.png', -1) for i in range(len(CAP))]
    e = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '60', '-i', '-', '-i', f'{D}/mix.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-maxrate', '22M', '-bufsize', '40M', '-preset', 'veryfast' if os.environ.get('FAST') else 'medium',
                  '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-t', f'{L:.4f}', '-movflags', '+faststart', OUT], stdin=sp.PIPE)
    with mp.get_context('fork').Pool(4) as pool:
        for b in pool.imap(draw, range(len(SEQ)), chunksize=2): e.stdin.write(b)
    e.stdin.close(); assert e.wait() == 0; print(OUT, f'{L:.2f}초', '바뀌는 때', [round(x / 60, 2) for x in F])
