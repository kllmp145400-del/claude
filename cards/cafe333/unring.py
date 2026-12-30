#!/usr/bin/env python3
"""지하철 거울 사진: 문에 붙은 ▶ 스티커(재생 버튼으로 착각함)만 바닥으로 메우기. 사람은 건드리지 않음.  python3 unring.py <b_main.jpg> <out.jpg> [비교.jpg]
옆에 보이는 진짜 바닥을 줄눈 기울기(-1.8도)대로 이어 붙이고, 깨끗한 바닥에서 뽑은 결을 얹음"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]).astype(np.float32); H, W = im.shape[:2]; yy, xx = np.mgrid[:H, :W].astype(np.float32); g = im.mean(-1)
m = ((((xx - 392) / 80) ** 2 + ((yy - 1117) / 82) ** 2 < 1) & (g > 150)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(l, [i for i in range(1, n) if st[i, 4] > 400]).astype(np.uint8)
m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); m[1078:1102, 326:360] = 1; m = m.astype(bool)                       # 스티커 + 그 사이에 잘려 보이는 파란 표지
u = np.array([-72., 197.]) / np.hypot(72, 197); ld = np.abs((xx - 374) * u[1] - (yy - 1248) * u[0])                                        # 바닥 줄눈까지의 거리
bad = (im[..., 2] - im[..., 1] > 13) | (g < 62) | ((g > 150) & (yy > 1180)); bad[1015:1070, 432:490] = True; bad = cv2.dilate(bad.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool) | (ld < 5)      # 끌어오면 안 되는 곳: 반사 빛·옷·손·줄눈
base = cv2.GaussianBlur(im, (0, 0), 1.1); F = im.copy()
for y, x in zip(*np.where(m)):
    v = []
    for d in (-1, 1):
        for k in range(1, 170):
            X = x + d * k; Y = int(round(y - .032 * d * k))
            if not m[Y, X] and not bad[Y, X]: v.append((k, np.mean([base[int(round(y - .032 * d * (k + j))), X + d * j] for j in range(0, 5) if not m[int(round(y - .032 * d * (k + j))), X + d * j]], 0))); break
            if d > 0 and X > 482: break
    F[y, x] = v[0][1] if len(v) == 1 else (v[0][1] * v[1][0] + v[1][1] * v[0][0]) / (v[0][0] + v[1][0])
F = np.where(m[..., None], cv2.GaussianBlur(F, (0, 0), sigmaX=3., sigmaY=.9), F)
T = g[1206:1270, 284:348]; t = T - cv2.GaussianBlur(T, (0, 0), 4); z = np.fft.fft2(t); r = np.random.default_rng(3); t = np.real(np.fft.ifft2(np.abs(z) * np.exp(1j * np.angle(np.fft.fft2(r.normal(size=t.shape)))))); tex = np.tile(t, (H // 64 + 1, W // 64 + 1))[:H, :W] * np.interp(yy, [1035, 1110, 1200], [.3, .45, .8])      # 위쪽 바닥은 더 매끈함
line = np.interp(yy, [1045, 1098, 1160, 1197], [12, 18, 42, 52]) * np.exp(-(ld / 1.15) ** 2) * (yy > 1045); w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .9)[..., None]
o = (im * (1 - w) + (F + (tex - line)[..., None]) * w).clip(0, 255).round().astype(np.uint8); cv2.imwrite(sys.argv[2], o, [1, 97]); d = np.abs(o.astype(float) - im).max(-1) > 6; print('바뀐 자리: 가로', *np.where(d.any(0))[0][[0, -1]], '세로', *np.where(d.any(1))[0][[0, -1]])
if len(sys.argv) > 3: c = slice(1000, 1250), slice(280, 520); cv2.imwrite(sys.argv[3], np.hstack([cv2.resize(q[c], None, fx=3.5, fy=3.5, interpolation=cv2.INTER_CUBIC) for q in (im.astype(np.uint8), o)]), [1, 95])
