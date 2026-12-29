#!/usr/bin/env python3
"""형이 앱으로 편집한 영상의 한 장 한 장이 4K 원본의 몇 번째 장면인지 찾기 → remake.py의 CUT 표(때, 원본 번호)를 적는 데 씀
K4=<f73·f74가 있는 폴더> python3 srcmap.py <영상> 73 74      0.1초마다 「때 원본:번호 닮음 또렷함」을 출력. 또렷함이 뚝 떨어지는 곳 = 흐림·번쩍임·어두워지는 효과
주의: 앱이 저장한 영상은 1초 장수가 들쭉날쭉해서 cv2로 시간을 찾으면 어긋남 → 반드시 ffprobe의 pts_time으로."""
import subprocess as sp, sys, os, numpy as np, cv2
from multiprocessing.pool import ThreadPool
w, h = 270, 480; K = os.environ.get('K4', '.')


def feat(g):                                                  # 색·밝기와 상관없이 무늬(눈송이까지)만 남김
    g = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 1.3); g = (g - cv2.GaussianBlur(g, (0, 0), 7))[12:-12, 8:-8].ravel(); g = g - g.mean(); return (g / (np.linalg.norm(g) + 1e-6)).astype(np.float32)


def source(k):
    n = max(int(f[:4]) for f in os.listdir(f'{K}/f{k}') if f.endswith('.jpg')) + 1; one = lambda i: feat(cv2.resize(cv2.imread(p, cv2.IMREAD_REDUCED_GRAYSCALE_4), (w, h), interpolation=cv2.INTER_AREA)) if os.path.exists(p := f'{K}/f{k}/{i:04d}.jpg') else np.zeros((h - 24) * (w - 16), np.float32)
    with ThreadPool(4) as p: return np.stack(p.map(one, range(n)))


def video(f):
    P = np.array([float(x.strip(',')) for x in sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'frame=pts_time', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.split() if x.strip(',')])
    r = sp.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale={w}:{h}:flags=area,format=gray', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], capture_output=True).stdout; return P, np.frombuffer(r, np.uint8).reshape(-1, h, w)


def track(S, P):                                              # 앞으로만 가는 길 가운데 가장 닮은 길(동적 계획) + 소수점
    m = S.shape[1]; D = np.full(S.shape, -1e9); B = np.zeros(S.shape, int); D[0] = S[0]
    for i in range(1, len(S)):
        st = np.stack([np.concatenate([np.full(d, -1e9), D[i - 1][:m - d]]) for d in range(int(np.ceil((P[i] - P[i - 1]) * 60)) + 2)]); q = st.argmax(0); D[i] = st.max(0) + S[i]; B[i] = np.arange(m) - q
    j = [int(D[-1].argmax())]
    for i in range(len(S) - 1, 0, -1): j.append(int(B[i][j[-1]]))
    out = []
    for i, x in enumerate(j[::-1]):
        d = S[i][x - 1] - 2 * S[i][x] + S[i][x + 1] if 0 < x < m - 1 else 0; out.append((x + (np.clip(.5 * (S[i][x - 1] - S[i][x + 1]) / d, -.5, .5) if d < -1e-6 else 0), S[i][x]))
    return out


if __name__ == '__main__':
    cv2.setNumThreads(1); P, A = video(sys.argv[1]); F = np.stack([feat(a) for a in A]); C = {k: F @ source(k).T for k in sys.argv[2:]}; best = np.array(list(C))[np.argmax([c.max(1) for c in C.values()], 0)]; a = 0; last = -1
    for b in range(1, len(P) + 1):
        if b < len(P) and best[b] == best[a]: continue
        if b - a > 3:
            for t, g, (x, s) in zip(P[a:b], A[a:b], track(C[best[a]][a:b], P[a:b])):
                if t - last >= .0999: print(f'{t:6.3f} {best[a]}:{x:7.2f} 닮음 {s:.3f} 또렷 {cv2.Laplacian(g.astype(np.float32), cv2.CV_32F).std():5.1f}'); last = t
        a = b
