#!/usr/bin/env python3
"""형이 앱으로 편집한 눈 영상 두 개(A=2132, B=2114)를 4K 원본에서 똑같이 다시 만들기 — 자막 없음, 순서·속도·전환·노래 그대로(12/29 밤 사용자 「자막은 넣지 말고 그냥 원본 화질로만」)
BEAUTY_CACHE=.. K4=.. python3 remake.py frames <작업폴더> [A|B]      원본 장면 뽑기(담백한 보정 look3, 손 떨림만 뺌)
python3 remake.py fill <작업폴더> <rife49.onnx> [A|B]                 아주 느린 구간의 사이 장면 채우기(앞뒤 진짜 장면 사이만)
python3 remake.py out <작업폴더> <형이 보낸 영상> <out.mp4> A|B        전환 효과 + 원래 노래
원본 번호와 효과 세기는 형 편집본에서 잰 값(60장/초)."""
import sys, os, subprocess as sp, multiprocessing as mp, numpy as np, cv2
W, H, FPS = 1080, 1920, 60
# (영상, 시작 때, 원본 시작 번호, [(끝 때, 1/60초마다 넘어가는 원본 장면 수)...], 화면 폭, 기울기)
CUT = {
    'A': dict(end=9.8, s=[('74', 0., 237, [(2.80, 1), (3.89, .125)], 704, -.5), ('73', 3.89, 34, [(5.20, 1), (9.80, .125)], 694, -.7)]),      # 한 바퀴 → 두 팔 벌리고 느리게 → 번쩍 → 하늘 보며 걷기 → 돌아서며 아주 느리게
    'B': dict(end=10.9333, s=[('74', 0., 135, [(1.0667, 1), (1.7667, .125), (2.9667, .5)], 690, -.9), ('73', 2.9667, 0, [(4.80, 1), (6.7667, .25)], 694, -.7), ('74', 6.7667, 319, [(8.5333, 1), (10.9333, .25)], 704, -.5)]),      # 걸어오기 → 멈춰 느리게 → 어두워짐 → 하늘 보기 → 돌아서기 → 어두워짐 → 돌며 두 팔 벌리기 → 느리게
}
MISS = {('73', 360), ('74', 600)}


def plan(v):                                                  # 나가는 장면마다 (구간, 원본 번호). 느린 구간(.25 이하)은 1/30초에 한 번씩만 바뀜
    P = []; n = int(round(CUT[v]['end'] * FPS))
    for c, (k, t0, i0, seg, w, r) in enumerate(CUT[v]['s']):
        s = float(i0); j = int(round(t0 * FPS))
        for t1, st in seg:
            e = int(round(t1 * FPS)); m = 0
            while j < e: P.append((c, round((s + (m // 2 * 2 if st <= .25 else m) * st) * 8) / 8)); j += 1; m += 1
            s += m * st
    assert len(P) == n, (len(P), n); return P


def need(v):
    N = {}
    for c, s in plan(v): N.setdefault(c, set()).update({int(np.floor(s)), int(np.ceil(s))})
    return N


def frames(D, vs):
    import me
    for v in vs:
        os.makedirs(f'{D}/{v}', exist_ok=True); J = []
        for c, ids in need(v).items():
            k, _, _, _, w, r = CUT[v]['s'][c]; C = me.look3.Clip4(k); f = list(range(min(ids), max(ids) + 1)); g = me.steady(C); h = 1920 * w / 1080
            M = me.path(C, dict(f=f, w=(w, w), left=((720 - w) / 2,) * 2, top=(0, 0), y=(1280 - h) / 2, roll=r)); J += [(c, k, i, m, i, {}) for i, m in zip(f, M) if i in ids]
        with mp.get_context('fork').Pool(4) as p:
            for (c, k, i, _, _, _), b in zip(J, p.imap(me.job, [x[1:] for x in J], chunksize=2)): cv2.imwrite(f'{D}/{v}/{c}_{i * 8:05d}.jpg', np.frombuffer(b, np.uint8).reshape(H, W, 3), [1, 98])
        print(v, '뽑은 장면', len(J), flush=True)


def fill(D, model, vs):
    import onnxruntime as ort
    o = ort.SessionOptions(); o.intra_op_num_threads = 4; s = ort.InferenceSession(model, o, providers=['CPUExecutionProvider']); T = lambda im: np.pad(im[..., ::-1].astype(np.float32).transpose(2, 0, 1)[None] / 255, ((0, 0), (0, 0), (0, 0), (0, 8)), 'edge')
    for v in vs:
        L = sorted({(c, x) for c, x in plan(v) if x % 1}); n = 0
        for c, x in L:
            fn = f'{D}/{v}/{c}_{int(round(x * 8)):05d}.jpg'
            if os.path.exists(fn): continue
            a, b = (cv2.imread(f'{D}/{v}/{c}_{int(q) * 8:05d}.jpg') for q in (np.floor(x), np.ceil(x)))
            r = s.run(None, {'img0': T(a), 'img1': T(b), 'timestep': np.array([x % 1], np.float32)})[0][0].transpose(1, 2, 0)[:H, :W, ::-1]; cv2.imwrite(fn, (r.clip(0, 1) * 255).round().astype(np.uint8), [1, 98]); n += 1
        print(v, '채운 장면', n, '/', len(L), flush=True)


# ---- 전환 효과(형 편집본에서 잰 값)
BURN = [(3.40, .02), (3.47, .30), (3.56, 1.05), (3.64, 4.3), (3.72, 32), (3.78, 200), (3.82, 700), (3.86, 6e3), (3.90, 3e5), (3.96, 3e5), (4.01, 2.5e3), (4.06, 140), (4.10, 48), (4.14, 17), (4.22, 2.7), (4.31, .7), (4.39, .2), (4.47, .02)]      # 번쩍: 빛의 세기로 바꿔 y = 원본 + 세기 × (번진 원본)² → 밝은 곳부터 타고 살색·나무가 주황으로 남음(형 편집본에서 잰 세기)
LIN = (np.arange(256) / 255.) ** 2.2; LIN = LIN.astype(np.float32)
PULSE = [(.73, .87, 3.2, .10), (.87, 1.32, 7.5, .13), (4.50, 4.62, 3.4, .10), (4.62, 5.12, 8.5, .14)]      # (시작, 끝, 세기, 사라지는 빠르기)
FADE = [(0, 1), (2.48, 1), (2.6, .82), (2.7, .57), (2.8, .33), (2.9, .13), (2.965, 0), (2.985, .04), (3.07, .33), (3.13, .57), (3.2, .81), (3.28, 1), (6.27, 1), (6.37, .78), (6.5, .5), (6.6, .3), (6.7, .1), (6.755, 0), (6.785, .06), (6.87, .35), (6.93, .57), (7.0, .8), (7.08, 1), (10.35, 1), (10.90, 0), (11, 0)]


def fx(a):
    fn, v, t = a; cv2.setNumThreads(1); im = cv2.imread(fn)
    if int(fn[-9:-4]) % 8: im = cv2.addWeighted(im, 1.36, cv2.GaussianBlur(im, (0, 0), .8), -.36, 0)      # 채운 장면이 진짜 장면보다 18% 흐려서 1초에 7번쯤 깜빡이는 것 → 또렷함을 똑같이
    if v == 'A' and 3.40 < t < 4.47:
        k, z = zip(*BURN); g = float(np.exp(np.interp(t, k, np.log(z)))); x = LIN[im]; q = cv2.GaussianBlur(cv2.resize(x, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), 4.8); q = cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR)
        im = (252 * np.minimum(x + g * q * q, 1) ** (1 / 2.2)).round().astype(np.uint8)
    if v == 'B':
        for a0, a1, s, tau in PULSE:
            if a0 - 1e-6 <= t < a1:
                z = s * np.exp(-(t - a0) / tau)
                if z > .3: im = cv2.GaussianBlur(im, (0, 0), z)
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
