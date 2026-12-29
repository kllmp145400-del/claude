#!/usr/bin/env python3
"""형이 눈 맞는 장면(IMG_1373·1374)을 왕홍 영상처럼 보정해서 한 장면씩 뽑기 → build.py가 자막·소리를 얹음
BEAUTY_CACHE=<cache> python3 me.py <출력폴더> [장면이름 ...]      BEAUTY_CACHE=... python3 me.py <출력폴더> full73 full74 (자르지 않은 보정본)
- 60장/초로 찍힌 원본이라 느린 장면도 같은 그림이 반복되지 않음(진짜 장면만 씀)
- 카메라: 손 떨림을 빼고 형을 따라 천천히 다가감. 사람 모양은 늘이거나 줄이지 않음"""
import sys, os, subprocess as sp, multiprocessing as mp, numpy as np, cv2
import look, look2
if os.environ.get('K4'): import look3                          # 원본 4K 장면 폴더가 있으면 원본용 보정(look3.py)
W, H = 1080, 1920
NEW = os.environ.get('LOOK', '2') == '2'                      # 2 = 담백한 보정(look2.py, 지금 쓰는 것) / 1 = 센 보정(look.py, AI 티가 나서 폐기)
# 장면 고르기 기준(12/29 사용자 「얼굴이 뚱뚱하게 보이지 않는 게 중요, 자연스럽게」): 턱을 들어 얼굴이 넓어 보이는 순간은 빼고 폭/길이·턱 폭이 작은 순간만
# k 영상, f 쓸 장면 번호들, w 화면 폭(원본 px, 시작→끝), top 머리 꼭대기가 놓일 세로 자리(시작→끝), x 형이 놓일 가로 자리(None이면 left로), left 화면 왼쪽 끝(원본 px)
seq = lambda *p: [int(round(i)) for a, b, s in p for i in np.arange(a, b, s)]
SHOTS = {
    's1': dict(k='73', f=seq((3, 71, 1)), w=(600, 545), top=(800, 800), x=(560, 575)),                           # 눈을 올려다보는 옆모습(느리게)
    's2': dict(k='74', f=seq((308, 372, 2), (372, 384, 1)), w=(676, 664), top=(690, 690), left=(14, 16), bg=.45, kw=dict(blur=.35)),       # 두 팔 벌리고 한 바퀴. 고개가 들려 얼굴이 넓어 보이기 전(384)에서 끝(왼쪽 위에 눈 기계가 같이 보임 → 알아볼 수 있게 배경을 덜 흐리게)
    's4': dict(k='74', f=seq((2, 44, 1)), w=(620, 595), top=(690, 690), x=(540, 540)),                           # 머리 만지며 단장(좋아하는 사람을 만나러 가듯이)
    's4b': dict(k='73', f=seq((132, 170, 1)), w=(625, 600), top=(690, 690), x=(540, 540)),                      # 옆에서 돌아서며 팔 펴기(몸선·얼굴이 제일 잘 나온 순간)
    's5': dict(k='73', f=seq((534, 577, 1)), w=(620, 590), top=(690, 690), x=(540, 540)),                        # 웃으면서 두 손 들기
    's6': dict(k='74', f=seq((80, 144, 1)), w=(630, 600), top=(690, 690), x=(540, 540)),                         # 카메라 보고 웃다가 고개를 살짝 숙이며 웃기(눈이 제일 또렷하고 턱선이 갸름한 구간. 144번부터는 받은 영상이 흐려서 안 씀)
}


def smooth(v, s):
    r = int(3 * s); g = np.exp(-(np.arange(-r, r + 1) / s) ** 2 / 2); g /= g.sum(); v = np.asarray(v, float); p = np.concatenate([2 * v[0] - v[r:0:-1], v, 2 * v[-1] - v[-2:-r - 2:-1]]) if len(v) > r else np.pad(v, r, 'edge')
    return np.convolve(p, g, 'valid')


def steady(C, s=26):                                         # 장면마다 손 떨림을 빼는 자리 이동
    p = C.cam.cumsum(0); d = np.stack([smooth(p[:, j], s) for j in range(4)], 1) - p; o = []; c = np.array([360., 640.])
    for dx, dy, th, ls in d:
        z = np.exp(ls); R = z * np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]); o.append(np.hstack([R, (c + (dx, dy) - R @ c)[:, None]]))
    return np.array(o)


def path(C, S):
    G = steady(C); f = S['f']; n = len(f); u = np.linspace(0, 1, n); e = u * u * (3 - 2 * u); w = S['w'][0] + (S['w'][1] - S['w'][0]) * e; z = W / w
    hd = np.array([G[i][:, :2] @ C.head[i, :2] + G[i][:, 2] for i in range(C.N)]); hx, hy = smooth(hd[:, 0], 22)[f], smooth(hd[:, 1], 22)[f]; top = S['top'][0] + (S['top'][1] - S['top'][0]) * e
    x0 = hx - (S['x'][0] + (S['x'][1] - S['x'][0]) * e) / z if S.get('x') else S['left'][0] + (S['left'][1] - S['left'][0]) * e; y0 = hy - top / z
    x0 = np.clip(x0, 3, 717 - w); y0 = np.clip(y0, 3, 1277 - w * H / W); out = []
    for t, i in enumerate(f): out.append(np.hstack([z[t] * G[i][:, :2], (z[t] * (G[i][:, 2] - (x0[t], y0[t])))[:, None]]).astype(np.float32))
    return out


CL = {}


def job(a):
    k, i, M, seed, kw = a; cv2.setNumThreads(1)
    K = bool(os.environ.get('K4')); CL.setdefault(k, None); CL[k] = CL[k] or (look3.Clip4 if K else look.Clip)(k)
    return (look3 if K else look2 if NEW else look).render(CL[k], i, M, seed=seed, **kw).tobytes()


def enc(fn, r=30, crf=9):
    return sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(r), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', str(crf), '-preset', 'veryfast', '-threads', '2',
                     '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', fn], stdin=sp.PIPE)


if __name__ == '__main__':
    D = sys.argv[1]; os.makedirs(D, exist_ok=True)
    with mp.get_context('fork').Pool(4) as pool:
        for s in sys.argv[2:] or list(SHOTS):
            if s.startswith('full'):                         # 원본 화면 그대로(자르지 않음), 30장/초
                C = look.Clip(s[4:]); G = [np.hstack([1.5 * np.eye(2), np.zeros((2, 1))]).astype(np.float32)] * C.N; J = [(s[4:], i, G[i], i, dict(bgblur=.75, sr=False)) for i in range(0, C.N, 2)]
            else:
                S = SHOTS[s]; C = look.Clip(S['k']); J = [(S['k'], i, M, i, {} if os.environ.get('K4') else S.get('kw', {}) if NEW else dict(bgblur=S.get('bg', 1.0))) for i, M in zip(S['f'], path(C, S))]
            e = enc(f'{D}/{s}.mp4')
            for im in pool.imap(job, J, chunksize=1): e.stdin.write(im)
            e.stdin.close(); assert e.wait() == 0; print(s, len(J), '장', flush=True)
