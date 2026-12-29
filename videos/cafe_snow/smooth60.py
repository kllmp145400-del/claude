#!/usr/bin/env python3
"""me.py 장면을 1초 60장으로 부드럽게 — 원본 한 장을 sub장(보통 2, 걷는 장면은 3)으로 늘림
사이 장면: 원본에 진짜 장면이 있으면 그걸 뽑고(한 바퀴 도는 진짜 속도 구간), 없으면 앞뒤 진짜 장면 사이를 채움. 확 당기는 구간은 같은 원본을 중간 크기로 뽑음
BEAUTY_CACHE=.. K4=.. python3 smooth60.py render <폴더> [장면...]  →  python3 smooth60.py fill <폴더> <rife49.onnx> [장면...] (장면마다 <폴더>/<장면>.mp4, 60장/초)"""
import sys, os, json, multiprocessing as mp, numpy as np, cv2, me
from remake import MISS                                      # 조각 사이에서 빠진 장면
W, H = 1080, 1920


def render(D, names):
    J = []; T = json.load(open(f'{D}/plan.json')) if os.path.exists(f'{D}/plan.json') else {}
    for s in names:
        S = dict(me.SHOTS[s]); C = me.look3.Clip4(S['k']); S['f'] = f = S['f'] + [S['f'][-1] + 1]; M = me.path(C, S); n = S.get('sub', 2); T[s] = dict(sub=n, q=[]); os.makedirs(f'{D}/{s}', exist_ok=True)
        for t, i in enumerate(f):                             # 마지막 한 장은 사이를 채우는 데만 씀
            J.append((s, n * t, S['k'], i, M[t]))
            if t + 1 == len(f): break
            m = (i + f[t + 1]) / 2; z = np.hypot(*M[t + 1][0, :2]) / np.hypot(*M[t][0, :2]); q = 'real' if n == 2 and m % 1 == 0 and (S['k'], int(m)) not in MISS else 'zoom' if abs(np.log(z)) > .012 else 'fill'; T[s]['q'].append(q)
            if q != 'fill': J.append((s, n * t + 1, S['k'], int(m) if q == 'real' else i, ((M[t] + M[t + 1]) / 2).astype(np.float32)))
    json.dump(T, open(f'{D}/plan.json', 'w')); print({s: {q: v['q'].count(q) for q in set(v['q'])} for s, v in T.items()}, flush=True)
    with mp.get_context('fork').Pool(4) as p:
        for (s, n, *_), b in zip(J, p.imap(me.job, [(k, i, m, i, {}) for _, _, k, i, m in J], chunksize=2)): cv2.imwrite(f'{D}/{s}/{n:04d}.jpg', np.frombuffer(b, np.uint8).reshape(H, W, 3), [1, 98])
    print('뽑음', len(J), flush=True)


def fill(D, model, names):
    import onnxruntime as ort
    o = ort.SessionOptions(); o.intra_op_num_threads = 4; N = ort.InferenceSession(model, o, providers=['CPUExecutionProvider']); X = lambda im: np.pad(im[..., ::-1].astype(np.float32).transpose(2, 0, 1)[None] / 255, ((0, 0), (0, 0), (0, 0), (0, 8)), 'edge'); T = json.load(open(f'{D}/plan.json'))
    for s in names:
        n, Q = T[s]['sub'], T[s]['q']; e = me.enc(f'{D}/{s}.mp4', 60, 8)
        for t, q in enumerate(Q):
            a, b = (cv2.imread(f'{D}/{s}/{n * (t + d):04d}.jpg') for d in (0, 1)); e.stdin.write(a.tobytes())
            for j in range(1, n):
                fn = f'{D}/{s}/{n * t + j:04d}.jpg'
                if q == 'fill' and not os.path.exists(fn):
                    r = N.run(None, {'img0': X(a), 'img1': X(b), 'timestep': np.array([j / n], np.float32)})[0][0].transpose(1, 2, 0)[:H, :W, ::-1]; r = (r.clip(0, 1) * 255).round().astype(np.uint8); cv2.imwrite(fn, cv2.addWeighted(r, 1.36, cv2.GaussianBlur(r, (0, 0), .8), -.36, 0), [1, 98])      # 채운 장면의 또렷함을 진짜 장면과 같게
                e.stdin.write(cv2.imread(fn).tobytes())
        e.stdin.close(); assert e.wait() == 0; print(s, n * len(Q), '장', flush=True)


if __name__ == '__main__':
    c, D = sys.argv[1:3]
    if c == 'render': render(D, sys.argv[3:] or list(me.SHOTS))
    else: fill(D, sys.argv[3], sys.argv[4:] or list(me.SHOTS))
