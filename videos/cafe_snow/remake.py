#!/usr/bin/env python3
"""형이 앱으로 편집한 눈 영상 두 개(A=2132, B=2114)를 4K 원본에서 똑같이 다시 만들기 — 자막 없음, 순서·속도·전환·노래 그대로(12/29 밤 사용자 「자막은 넣지 말고 그냥 원본 화질로만」)
🚨 보정은 하나도 넣지 않기(12/30 사용자 「2번 3번 보정 안 했지?」): 피부·그늘·색·손떨림·자르기 전부 X. 4K 장면을 1080x1920으로 줄이기만 함(형 편집본도 화면 크기·위치가 원본 그대로였음, 재 보니 크기 0.993~0.999·기울기 0도)
K4=.. python3 remake.py frames <작업폴더> [A|B]                      원본 장면을 줄여서 뽑기
python3 remake.py fill <작업폴더> <rife49.onnx> [A|B]                 아주 느린 구간의 사이 장면 채우기(앞뒤 진짜 장면 사이만)
python3 remake.py out <작업폴더> <형이 보낸 영상> <out.mp4> A|B        전환 효과 + 원래 노래
원본 번호와 효과 세기는 형 편집본에서 잰 값(60장/초)."""
import sys, os, subprocess as sp, multiprocessing as mp, numpy as np, cv2
W, H, FPS = 1080, 1920, 60
# (원본, 시작 때, [(때, 원본 번호)...] = 이 사이는 고르게). 형 편집본 한 장 한 장을 원본 전부와 견줘서 찾은 값(srcmap)
CUT = {
    'A': dict(end=9.8, s=[('74', 0., [(0, 237), (2.8, 405), (3.054, 406), (3.21, 407), (3.386, 408), (3.53, 409), (3.665, 410), (3.8, 411), (3.9333, 412.1)]),
                          ('73', 3.9333, [(3.9333, 38), (5.2667, 118), (9.8, 148.83)])]),      # 한 바퀴 → 두 팔 벌리고 느리게 → 번쩍 → 하늘 보며 걷기 → 흐려졌다가 돌아서며 아주 느리게
    'B': dict(end=10.9167, s=[('74', 0., [(0, 135), (1.0667, 199), (1.259, 201), (1.42, 203), (1.564, 205), (1.686, 207), (1.785, 209), (1.87, 211), (1.953, 213), (2.025, 215), (2.098, 217), (2.163, 219), (2.225, 221), (2.288, 223), (2.347, 225), (2.4, 227), (2.9833, 250.3)]),
                              ('73', 2.9833, [(2.9833, 0), (4.7667, 107), (4.85, 108), (4.97, 109), (5.09, 110), (5.262, 112), (6.7667, 129.6)]),
                              ('74', 6.7667, [(6.7667, 319), (8.6, 429), (8.757, 430), (8.985, 432), (10.9333, 451.1)])]),      # 걸어오기 → 느려졌다 점점 빨라짐 → 어두워짐 → 하늘 보기 → 돌아서기 → 어두워짐 → 뒤에서 돌아 두 팔 벌리기
}
MISS = {('73', 360), ('74', 600)}


def plan(v):                                                  # 나가는 장면마다 (구간, 원본 번호). 느린 구간(1/4 속도 이하)은 1/30초에 한 번씩만 바뀜(형 편집본과 같음)
    P = []; S = CUT[v]['s']
    for j in range(int(round(CUT[v]['end'] * FPS))):
        c = max(i for i, q in enumerate(S) if j >= round(q[1] * FPS)); T, X = zip(*S[c][2]); x = lambda n: float(np.interp(n / FPS, T, X)); slow = x(j + 1) - x(j) <= .25 and x(j) - X[0] > 1; P.append((c, round(x(j // 2 * 2 if slow else j) * 8) / 8))
    return P


def need(v):
    N = {}
    for c, s in plan(v): N.setdefault(c, set()).update({int(np.floor(s)), int(np.ceil(s))})
    return N


def shrink(a):
    src, fn = a; cv2.setNumThreads(1); im = cv2.imread(src); assert im is not None and im.shape[:2] == (H * 2, W * 2), src; cv2.imwrite(fn, cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA), [1, 98])


def frames(D, vs):
    for v in vs:
        os.makedirs(f'{D}/{v}', exist_ok=True); J = [(f"{os.environ['K4']}/f{CUT[v]['s'][c][0]}/{i:04d}.jpg", f'{D}/{v}/{c}_{i * 8:05d}.jpg') for c, ids in need(v).items() for i in sorted(ids)]; J = [j for j in J if not os.path.exists(j[1])]
        with mp.get_context('fork').Pool(4) as p: list(p.imap(shrink, J, chunksize=4))
        print(v, '뽑은 장면', len(J), flush=True)


def rife(a):                                                  # 앞뒤 장면 사이 채우기(두 줄로 나눠서)
    model, L = a; import onnxruntime as ort
    o = ort.SessionOptions(); o.intra_op_num_threads = 2; s = ort.InferenceSession(model, o, providers=['CPUExecutionProvider']); T = lambda fn: np.pad(cv2.imread(fn)[..., ::-1].astype(np.float32).transpose(2, 0, 1)[None] / 255, ((0, 0), (0, 0), (0, 0), (0, 8)), 'edge')
    for fn, f0, f1, t in L:
        r = s.run(None, {'img0': T(f0), 'img1': T(f1), 'timestep': np.array([t], np.float32)})[0][0].transpose(1, 2, 0)[:H, :W, ::-1]; cv2.imwrite(fn + '.tmp.jpg', (r.clip(0, 1) * 255).round().astype(np.uint8), [1, 98]); os.replace(fn + '.tmp.jpg', fn)


def fill(D, model, vs):
    for v in vs:
        n = lambda c, x: f'{D}/{v}/{c}_{int(round(x * 8)):05d}.jpg'; L = [(n(c, x), n(c, np.floor(x)), n(c, np.ceil(x)), x % 1) for c, x in sorted({q for q in plan(v) if q[1] % 1})]; L = [q for q in L if not os.path.exists(q[0])]
        with mp.get_context('spawn').Pool(2) as p: p.map(rife, [(model, L[0::2]), (model, L[1::2])])
        print(v, '채운 장면', len(L), flush=True)


# ---- 전환 효과(형 편집본에서 잰 값)
BURN = [(3.39, 255), (3.406, 248), (3.439, 234), (3.473, 212), (3.506, 200), (3.539, 189), (3.573, 177), (3.606, 162), (3.639, 146), (3.673, 128), (3.706, 108), (3.739, 86), (3.773, 63), (3.806, 40), (3.839, 16), (3.856, 0), (3.956, 0), (3.989, 10), (4.023, 35), (4.056, 58), (4.089, 82), (4.123, 104), (4.156, 126), (4.189, 144), (4.223, 162), (4.256, 176), (4.289, 189), (4.323, 201), (4.356, 210), (4.389, 224), (4.423, 243), (4.456, 255)]      # 번쩍: (때, 문턱). 문턱보다 밝은 만큼만 골라 번지게(14) 해서 10배로 더함 → 빨강·노랑·하양 순서로 타오름
PULSE = {'A': [4.85], 'B': [.7333, 4.4833, 8.2833]}      # 흐림이 두 번: 시작 때부터 0.133초는 화면 아래 절반만(세로 880~1300 사이에서 부드럽게 바뀜), 그다음 전체가 확 흐려졌다가 또렷해짐
SOFT = [(0, 10.1), (.033, 8.7), (.083, 7.2), (.133, 5.6), (.183, 4.), (.25, 2.1), (.3, 1.3), (.38, .5), (.45, 0)]
HALF = np.clip((np.arange(H, dtype=np.float32) - 880) / 420, 0, 1); HALF = (HALF * HALF * (3 - 2 * HALF))[:, None, None]
FADE = [(0, 1), (2.48, 1), (2.6, .82), (2.7, .57), (2.8, .33), (2.9, .13), (2.965, 0), (2.985, .04), (3.07, .33), (3.13, .57), (3.2, .81), (3.28, 1), (6.27, 1), (6.37, .78), (6.5, .5), (6.6, .3), (6.7, .1), (6.755, 0), (6.785, .06), (6.87, .35), (6.93, .57), (7.0, .8), (7.08, 1), (10.28, 1), (10.9, .745), (11, .7)]


def fx(a):
    fn, v, t = a; cv2.setNumThreads(1); im = cv2.imread(fn)
    if int(fn[-9:-4]) % 8: im = cv2.addWeighted(im, 1.36, cv2.GaussianBlur(im, (0, 0), .8), -.36, 0)      # 채운 장면이 진짜 장면보다 18% 흐려서 1초에 7번쯤 깜빡이는 것 → 또렷함을 똑같이
    if v == 'A' and 3.39 < t < 4.456:
        T = float(np.interp(t, *zip(*BURN))); q = cv2.GaussianBlur(np.maximum(cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA).astype(np.float32) - T, 0), (0, 0), 7.); im = np.minimum(im + 10 * cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR), 250).round().astype(np.uint8)
    for t0 in PULSE[v]:
        if t0 - 1e-3 <= t < t0 + .132: im = (im + (cv2.GaussianBlur(im, (0, 0), 10.) - im.astype(np.float32)) * HALF).round().astype(np.uint8)
        elif t0 + .132 <= t < t0 + .583:
            z = float(np.interp(t - t0 - .1333, *zip(*SOFT)))
            if z > .25: im = cv2.GaussianBlur(im, (0, 0), z)
    if v == 'B':
        m = float(np.interp(t, *zip(*FADE)))
        if m < 1: im = (im.astype(np.float32) * m).round().astype(np.uint8)
    return im.tobytes()


def out(D, src, fn, v):
    P = plan(v); J = [(f'{D}/{v}/{c}_{int(round(x * 8)):05d}.jpg', v, j / FPS) for j, (c, x) in enumerate(P)]; miss = {a[0] for a in J if not os.path.exists(a[0])}; assert not miss, sorted(miss)[:3]
    e = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '18', '-maxrate', '20M', '-bufsize', '40M', '-preset', 'medium',
                  '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'copy', '-t', f"{CUT[v]['end']:.3f}", '-movflags', '+faststart', fn], stdin=sp.PIPE)
    with mp.get_context('fork').Pool(3) as p:
        for b in p.imap(fx, J, chunksize=4): e.stdin.write(b)
    e.stdin.close(); assert e.wait() == 0; print(fn, len(P), '장')


if __name__ == '__main__':
    c, D = sys.argv[1:3]
    if c == 'frames': frames(D, sys.argv[3:] or ['A', 'B'])
    elif c == 'fill': fill(D, sys.argv[3], sys.argv[4:] or ['A', 'B'])
    elif c == 'plan':
        for v in 'AB': P = plan(v); print(v, len(P), {c: (min(n), max(n), len(n)) for c, n in need(v).items()}, '채울 장면', len({q for q in P if q[1] % 1}), '빠진 번호', [(CUT[v]['s'][c][0], i) for c, n in need(v).items() for i in n if (CUT[v]['s'][c][0], i) in MISS])
    else: out(D, *sys.argv[3:6])
