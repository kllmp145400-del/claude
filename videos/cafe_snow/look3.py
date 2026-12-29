"""원본 4K용 담백한 보정(12/29 밤) — 형 원본이 4K 60프레임으로 오면 이걸 씀. 화질을 살리는 일은 전혀 안 하고(이미 또렷함) 색과 빛만 살짝.
장면 자리·형 모양·얼굴 자리는 720p 판에서 만든 것을 그대로 씀(k4 폴더에 f73/0510.jpg 처럼 720p와 같은 번호로 풀어 둠). 얼굴·몸 모양은 바꾸지 않음."""
import os, numpy as np, cv2
from look import Clip, ss, poly, EYE, BROW, LIP_O, LIP_I, OVAL, W, H

K4 = os.environ.get('K4', '')
DEF = dict(bg_l=.97, bg_c=.94, cloth=.9, black=1.28, skin=.42, contour=2.2, curve=.5, vig=.05, sat=.98, band=0., teeth=.45)      # band=0: 볼·턱에 붙인 밴드는 가리지 않음(12/29 사용자 「가리지마」)
BANDS = [([(358, 371, .5), (329, 330, .55), (347, 280, .35), (345, 352, .42), (352, 376, .30), (280, 411, .62), (425, 425, 0), (358, 423, .62)], 1.),      # 왼쪽 볼 밴드 자리(얼굴 점 두 개 사이, 밝기까지 맞추는 세기)
         ([(172, 138, .4), (135, 138, .35), (135, 210, .45), (169, 211, .35), (170, 170, 0), (150, 150, 0), (136, 136, 0)], .6)]                            # 오른쪽 턱 밴드 자리


class Clip4(Clip):                                           # 얼굴 자리를 4K에서 다시 잰 것으로 바꿈(prep/face4.py)
    def __init__(s, k):
        super().__init__(k); P = np.load(f'{K4}/face4_{k}.npz')['P']; ok = ~np.isnan(P[:, 0, 0]); rel = P - s.O[:, None]; s.P = np.full_like(P, np.nan); s.c = np.zeros(s.N, np.float32)
        for i in np.where(ok)[0]:
            a = [(j, w) for j, w in ((i - 1, .5), (i, 1.), (i + 1, .5)) if 0 <= j < s.N and ok[j]]; s.P[i] = sum(rel[j] * w for j, w in a) / sum(w for _, w in a) + s.O[i]
        s.c = np.convolve(np.pad(ok.astype(np.float32), 3, 'edge'), np.ones(7) / 7, 'valid').astype(np.float32) * ok


def source(k, i, M):                                         # 4K 장면을 화면 자리로 줄여 옮기기(두 배로 크게 옮긴 뒤 반으로 줄여 계단이 안 생기게)
    im = cv2.imread(f'{K4}/f{k}/{i:04d}.jpg'); assert im is not None, (k, i); A = M[:, :2] / 3; T = np.hstack([A, (M[:, 2] - A.sum(1))[:, None]]) * 2; T[:, 2] += .5
    return cv2.resize(cv2.warpAffine(im, T.astype(np.float32), (W * 2, H * 2), flags=cv2.INTER_LINEAR if np.hypot(*A[0]) < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), (W, H), interpolation=cv2.INTER_AREA)


def render(C, i, M, seed=0, **kw):
    q = {**DEF, **kw}; k = float(np.hypot(M[0, 0], M[0, 1])); o = source(C.k, i, M); im = o.astype(np.float32) / 255
    A = np.clip(cv2.warpAffine(C.matte(i).astype(np.float32), M, (W, H)), 0, 1); wide = lambda x, s: cv2.resize(cv2.GaussianBlur(cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), s * k / 4), (W, H), interpolation=cv2.INTER_LINEAR)
    As, Aw = cv2.GaussianBlur(A, (0, 0), 1.6 * k), wide(A, 9.); O = C.O[i]; T = M.copy(); T[:, 2] += M[:, :2] @ O; hm = np.clip(cv2.warpAffine(C.head_mask(i), T, (W, H)), 0, 1); S = cv2.GaussianBlur(hm[..., 0] * A, (0, 0), 1.0 * k); HR = cv2.GaussianBlur(hm[..., 1] * A, (0, 0), 1.0 * k)
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB); L, a, b = lab[..., 0].copy(), lab[..., 1].copy(), lab[..., 2].copy(); c = np.hypot(a, b); hue = np.degrees(np.arctan2(b, a)); cb = cv2.GaussianBlur(c, (0, 0), 1.2 * k)
    skin = np.clip(S + As * ss(a, 6, 11) * ss(c, 14, 20) * (1 - ss(hue, 66, 74)) * ss(L, 34, 46) * (1 - ss(c, 36, 44)), 0, 1)
    L *= 1 - (1 - q['bg_l']) * (1 - Aw); m = 1 - (1 - q['bg_c']) * (1 - Aw); a *= m; b *= m                    # 배경만 아주 조금 차분하게
    CL = As * (1 - skin) * (1 - HR) * (1 - ss(cb, 14, 24)) * q['cloth']; g = np.clip(L, 0, 100) / 100; t = ss(L, 46, 74); L += (100 * g ** q['black'] * (1 - t) + L * t - L) * CL; a *= 1 - .45 * CL; b *= 1 - .45 * CL      # 검은 옷만 살짝 진하게(가죽 윤기·흰 글자는 그대로)
    if S.sum() > 50:
        P = C.P[i]; w = float(C.c[i]); ok = w > .02 and not np.isnan(P[0, 0]); feat = np.zeros((H, W), np.float32)
        if ok: feat = np.clip(sum(poly(P, ix, M, k, 1.4) for ix in EYE + BROW) + poly(P, LIP_O, M, k, 1.4) + poly(P, [48, 115, 220, 45, 4, 275, 440, 344, 278, 294, 327, 2, 98, 64], M, k, 1.4), 0, 1)
        if ok and q['band'] > 0:                             # 볼·턱에 붙인 밴드: 둘레 피부의 색·밝기로 이어서 티 안 나게
            snow = ss(L - cv2.GaussianBlur(L, (0, 0), 1.5 * k), 8, 16); base = np.clip(S, 0, 1) * (1 - feat) * ss(L, 40, 52) * (1 - ss(L, 86, 92))
            for pts, lv in BANDS:
                b0 = np.zeros((H, W), np.uint8); z = np.array([P[i0] * (1 - t0) + P[i1] * t0 for i0, i1, t0 in pts]) @ M[:, :2].T + M[:, 2]; cv2.fillPoly(b0, [np.round(z * 8).astype(np.int32)], 255, cv2.LINE_AA, 3); g = lambda n, s: cv2.GaussianBlur(cv2.dilate(b0, np.ones((n, n), np.uint8)), (0, 0), s * k).astype(np.float32) / 255
                B = np.clip(g(3, .55) * 1.15, 0, 1) * np.clip(S * 1.2, 0, 1) * w * q['band'] * (1 - snow); keep = base * (1 - np.clip(g(5, .4) * 1.3, 0, 1)) + 1e-4; fill = lambda x: cv2.GaussianBlur(x * keep, (0, 0), 3.6 * k) / cv2.GaussianBlur(keep, (0, 0), 3.6 * k)
                fine = L - cv2.GaussianBlur(L, (0, 0), 1.3 * k); a += (fill(a) - a) * B; b += (fill(b) - b) * B; L += (fill(L) + .25 * fine - L) * B * lv
        if ok and q['teeth'] > 0:                            # 이는 노란 기만 조금 빼기
            t = poly(P, LIP_I, M, k, .5) * w * ss(L, 42, 58) * (1 - ss(a, 14, 22)); b *= 1 - q['teeth'] * t; L += 2.5 * t
        n = lambda x, s: cv2.GaussianBlur(x * (skin + 1e-3), (0, 0), s) / cv2.GaussianBlur(skin + 1e-3, (0, 0), s)
        a += (n(a, 2.6 * k) - a) * .55 * skin * (1 - .6 * feat); b += (n(b, 2.6 * k) - b) * .55 * skin * (1 - .6 * feat); L += (cv2.bilateralFilter(L, 0, 6., 1.6 * k) - L) * q['skin'] * S * (1 - feat)      # 붉은 얼룩만 고르게, 결은 남김
        if ok:                                               # 턱 옆·턱 아래에만 화장 정도의 옅은 그늘
            yy, xx = np.mgrid[:H, :W].astype(np.float32); p = P @ M[:, :2].T + M[:, 2]; e0, e1 = p[EYE[0]].mean(0), p[EYE[1]].mean(0); ax = (e1 - e0) / np.hypot(*(e1 - e0)); ay = np.array([-ax[1], ax[0]]); mid = (e0 + e1) / 2; fh = max(1., float((p[152] - mid) @ ay)); ov = p[OVAL]; u0, u1 = ((ov - mid) @ ax).min(), ((ov - mid) @ ax).max()
            X, Y = xx - mid[0], yy - mid[1]; u = (X * ax[0] + Y * ax[1] - (u0 + u1) / 2) / ((u1 - u0) / 2); v = (X * ay[0] + Y * ay[1]) / fh; au = np.abs(u); Sf = S * (1 - ss(np.abs(X * ax[0] + Y * ax[1]) / fh, 1.3, 1.55)) * (1 - ss(v, 2.2, 2.6)) * w * q['contour']
            L -= (4.5 * ss(au, .5, 1.02) * ss(v, .05, .55) + 6.5 * ss(v - (.38 + .60 * (1 - np.clip(au, 0, 1))), -.06, .34) * ss(au, .36, .90) + 8.0 * ss(v, .94, 1.16)) * Sf
    im = cv2.cvtColor(np.dstack([np.clip(L, 0, 100), a * q['sat'], b * q['sat']]).astype(np.float32), cv2.COLOR_LAB2BGR)
    yy, xx = np.mgrid[:H, :W].astype(np.float32); hd = M[:, :2] @ C.head[i, :2] + M[:, 2]; im *= (1 - q['vig'] * ss(np.hypot((xx - hd[0]) / (.95 * W), (yy - hd[1] - .22 * H) / (.72 * H)), .45, 1.25))[..., None]; im = im.clip(0, 1); im = im + .045 * q['curve'] * np.sin(2 * np.pi * (im - .5))
    ms = S > .7
    if ms.sum() > 200: y = np.array([.114, .587, .299], np.float32); g0 = float((o[ms] @ y).mean()) / 255; g1 = float((im[ms] @ y).mean()); im = im * (1 + (g0 / g1 - 1) * skin)[..., None]      # 피부 밝기는 원본 그대로
    return (im.clip(0, 1) * 255 + .5).astype(np.uint8)
