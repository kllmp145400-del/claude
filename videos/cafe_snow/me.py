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
# 장면 길이는 형이 고른 노래(2114 편집본)의 박자에 맞춤: 바뀌는 때 = 2.00 · 3.53 · 4.13 · 5.93 · 7.77 · 9.30 · 끝 10.93초(1분에 98.7번, 첫 박 0.17초)
SHOTS = {                                                     # 12/29 밤 원본 4K로 다시 고름: 사용자가 고른 핏 = 74번 24·150·166번 장면(카메라가 아래에서 4도쯤 올려다본 0~3.3초) → 이 구간을 중심으로. roll = 건물 세로선을 똑바로 세우는 각도(도)
    'walk': dict(k='74', sub=3, f=seq((146, 186, 1)), w=(690, 684), y=42, x=(560, 520), roll=-1.05),          # 눈 맞으며 걸어오기. 첫 화면 = 커버 = 사용자가 「원하는 핏」이라고 한 74번 150 순간. y=42 = 앞 신발까지 보이게 화면을 끝까지 내림. sub=3 → 60장판(smooth60.py)에서 원본 한 장을 석 장으로 늘려 2초
    'spin': dict(k='74', f=seq((545, 553, 1), (553, 601, 2), (601, 615, 1)), w=(704, 698), top=(690, 690), left=(6, 6), roll=-.5),      # 한 바퀴 통째로(앞→옆→뒤→앞, 12/29 밤 사용자 「한 바퀴 도는 것도 나오게」). 가운데는 진짜 속도, 다시 앞으로 와서 두 팔 벌리는 끝만 느리게. 600번은 조각 사이에서 빠진 장면이라 홀수만
    'mach': dict(k='74', f=seq((618, 672, 1)), w=(698, 698), top=(690, 690), left=(6, 6), roll=-.5, zoom=dict(at={620: (98., 355.), 630: (96., 356.), 640: (94., 358.), 650: (91., 359.), 660: (87., 360.), 670: (83., 360.), 680: (80., 360.)}, w=236, to=(325, 1000), t=(0., .36))),      # 돌고 난 그 화면에서 왼쪽 위 눈 기계로 확대(원본이라 눈 뿜는 게 다 보임). at = 장면마다 기계 자리(720 기준), to = 화면에 놓일 자리
    'look': dict(k='73', f=seq((70, 88, 1)), w=(640, 625), top=(700, 690), x=(540, 540), roll=-.85),             # 옆으로 걸으며 하늘 보기
    'hair': dict(k='74', f=seq((4, 59, 1)), w=(700, 680), top=(760, 750), x=(600, 580), roll=-.7),               # 두 팔 올려 머리 만지다 내리기
    'stand': dict(k='74', f=seq((62, 108, 1)), w=(600, 590), top=(700, 690), x=(540, 540), roll=-.8),            # 웃으면서 손 모으기(말이 바뀌는 순간 한 번 다가감)
    'turn': dict(k='73', f=seq((112, 161, 1)), w=(650, 625), top=(690, 690), x=(540, 540), roll=-.6),            # 돌아서며 카메라 보고 내딛기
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
    hd = np.array([G[i][:, :2] @ C.head[i, :2] + G[i][:, 2] for i in range(C.N)]); hx, hy = smooth(hd[:, 0], 22)[f], smooth(hd[:, 1], 22)[f]; top = S['top'][0] + (S['top'][1] - S['top'][0]) * e if 'top' in S else 0
    x0 = hx - (S['x'][0] + (S['x'][1] - S['x'][0]) * e) / z if S.get('x') else S['left'][0] + (S['left'][1] - S['left'][0]) * e; y0 = np.full(n, float(S['y'])) if 'y' in S else hy - top / z
    x0 = np.clip(x0, 3, 717 - w); y0 = np.clip(y0, 3, 1277 - w * H / W); out = []
    r = np.radians(S.get('roll', 0)); Q = np.array([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]]); c = np.array([W / 2, H / 2]); worst = 0.
    for t, i in enumerate(f):
        M = np.hstack([z[t] * G[i][:, :2], (z[t] * (G[i][:, 2] - (x0[t], y0[t])))[:, None]]); M = Q @ M; M[:, 2] += c - Q @ c
        q = (np.array([[0, 0], [W, 0], [W, H], [0, H]]) - M[:, 2]) @ np.linalg.inv(M[:, :2]).T; d = np.array([0 - q[:, 0].min(), q[:, 0].max() - 719, 0 - q[:, 1].min(), q[:, 1].max() - 1279])      # 찍히지 않은 바깥이 들어오면 안쪽으로 밀기
        M[:, 2] += M[:, :2] @ np.array([max(d[1], 0) - max(d[0], 0), max(d[3], 0) - max(d[2], 0)]); q = (np.array([[0, 0], [W, 0], [W, H], [0, H]]) - M[:, 2]) @ np.linalg.inv(M[:, :2]).T; worst = max(worst, -q[:, 0].min(), q[:, 0].max() - 719, -q[:, 1].min(), q[:, 1].max() - 1279); out.append(M.astype(np.float32))
    if 'zoom' in S:                                          # 기계 자리를 배경 움직임으로 따라가며 확대
        q = S['zoom']
        for t, i in enumerate(f):
            p = np.array([np.interp(i, list(q['at']), [v[j] for v in q['at'].values()]) for j in (0, 1)]); M = out[t].astype(float); a = np.hypot(M[0, 0], M[0, 1]); v = np.clip((t / 30 - q['t'][0]) / (q['t'][1] - q['t'][0]), 0, 1); v = v * v * (3 - 2 * v) if q['t'][0] > 0 else 1 - (1 - v) ** 3; zz = np.exp(np.log(a) * (1 - v) + np.log(W / q['w']) * v) * (1 + .025 * max(0, t / 30 - q['t'][1])); h = min(1., (zz - a) / (W / q['w'] - a)); o0 = M[:, :2] @ p + M[:, 2]; o1 = o0 + (np.array(q['to']) - o0) * h
            L = M[:, :2] * zz / a; out[t] = np.hstack([L, (o1 - L @ p)[:, None]]).astype(np.float32); e = (np.array([[0, 0], [W, 0], [W, H], [0, H]]) - out[t][:, 2]) @ np.linalg.inv(L).T; worst = max(worst, -e[:, 0].min(), e[:, 0].max() - 719, -e[:, 1].min(), e[:, 1].max() - 1279)
    if worst > .5: print('  바깥이 보이는 폭(px)', round(worst, 1))
    return out


CL = {}


def job(a):
    k, i, M, seed, kw = a; cv2.setNumThreads(1)
    K = bool(os.environ.get('K4')); CL.setdefault(k, None); CL[k] = CL[k] or (look3.Clip4 if K else look.Clip)(k)
    return (look3 if K else look2 if NEW else look).render(CL[k], i, M, seed=seed, **kw).tobytes()


def enc(fn, r=30, crf=7):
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
