"""담백한 보정(12/29 밤 사용자: 「얼굴은 작게, 자연스럽게」「왜 이렇게 AI가 한 티를 내」) — look.py(센 보정)는 폐기
AI 티가 나던 것 = 배경만 오려 흐리기 · 눈송이 다시 그리기 · 옷을 새로 그린 듯한 화질 살리기 · 피부 뭉개기 → 전부 뺌.
대신 카메라로 찍은 그대로의 결을 남기고, 색감과 빛만 넓고 부드럽게(가장자리가 보이지 않게) 손봄. 얼굴·몸 모양은 바꾸지 않음."""
import numpy as np, cv2
from look import Clip, ss, poly, EYE, BROW, LIP_O, LIP_I, OVAL, W, H

DEF = dict(raw=.35, bg_l=.90, bg_c=.86, blur=.9, cloth=1.1, skin=.45, contour=1.7, eye=1., sharp=.32, grain=.007, black=1.36, curve=.7, vig=.14, light=0.)


def render(C, i, M, seed=0, **kw):
    q = {**DEF, **kw}; k = float(np.hypot(M[0, 0], M[0, 1])); r = np.asarray(C.R[i]).astype(np.float32); f = np.asarray(C.F[i]).astype(np.float32); src = r * q['raw'] + f * (1 - q['raw'])      # 진짜 장면의 결을 남김(앞뒤 장면을 겹친 그림은 잡음 줄이는 만큼만)
    im = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) / 255 * C.G[i]; im = im.clip(0, 1).astype(np.float32); im0 = im
    A = np.clip(cv2.warpAffine(C.matte(i).astype(np.float32), M, (W, H)), 0, 1); wide = lambda x, s: cv2.resize(cv2.GaussianBlur(cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), s * k / 4), (W, H), interpolation=cv2.INTER_LINEAR)
    As = cv2.GaussianBlur(A, (0, 0), 1.6 * k); Aw = wide(A, 9.)                                                 # 가장자리가 보이지 않게 넓게 번진 자리
    O = C.O[i]; T = M.copy(); T[:, 2] += M[:, :2] @ O; hm = np.clip(cv2.warpAffine(C.head_mask(i), T, (W, H)), 0, 1); S = cv2.GaussianBlur(hm[..., 0] * A, (0, 0), 1.0 * k); HR = cv2.GaussianBlur(hm[..., 1] * A, (0, 0), 1.0 * k)
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB); L, a, b = lab[..., 0].copy(), lab[..., 1].copy(), lab[..., 2].copy(); L0 = L.copy(); c = np.hypot(a, b); hue = np.degrees(np.arctan2(b, a))
    skin = np.clip(S + As * ss(a, 6, 11) * ss(c, 14, 20) * (1 - ss(hue, 66, 74)) * ss(L, 34, 46) * (1 - ss(c, 36, 44)), 0, 1)
    # 배경: 아주 조금만 어둡고 차분하게(넓게 번진 자리로 이어서 오려 붙인 티가 안 나게)
    L *= 1 - (1 - q['bg_l']) * (1 - Aw); m = 1 - (1 - q['bg_c']) * (1 - Aw); a *= m; b *= m
    # 옷: 뿌옇게 뜬 회색을 검정 쪽으로 누르고 푸른·누런 기운만 빼기(결은 그대로)
    CL = As * (1 - skin) * (1 - HR) * (1 - ss(cv2.GaussianBlur(c, (0, 0), 1.2 * k), 14, 24)) * q['cloth']; g = np.clip(L, 0, 100) / 100; dark = 100 * g ** q['black']; t = ss(L, 50, 78); L += (dark * (1 - t) + L * t - L) * CL; a *= 1 - .62 * CL; b *= 1 - .62 * CL
    a *= 1 - .35 * HR; b *= 1 - .35 * HR; L += (100 * (np.clip(L, 0, 100) / 100) ** 1.10 - L) * HR
    # 피부: 색 얼룩만 고르게, 눈·코·입은 건드리지 않고 볼·이마의 자잘한 얼룩만 살짝
    if S.sum() > 50:
        P = C.P[i]; w = float(C.c[i]); ok = w > .02 and not np.isnan(P[0, 0]); feat = np.zeros((H, W), np.float32)
        if ok:
            nose = [168, 6, 197, 195, 5, 4, 1, 19, 94, 2, 98, 97, 326, 327, 294, 64]; feat = np.clip(sum(poly(P, ix, M, k, 1.4) for ix in EYE + BROW) + poly(P, LIP_O, M, k, 1.4) + poly(P, [48, 115, 220, 45, 4, 275, 440, 344, 278, 294, 327, 2, 98, 64], M, k, 1.4), 0, 1)
        n = lambda x, s: cv2.GaussianBlur(x * (skin + 1e-3), (0, 0), s) / cv2.GaussianBlur(skin + 1e-3, (0, 0), s)
        a += (n(a, 2.6 * k) - a) * .55 * skin * (1 - .5 * feat); b += (n(b, 2.6 * k) - b) * .55 * skin * (1 - .5 * feat); bl = cv2.bilateralFilter(L, 0, 6., 1.9 * k); L += (bl - L) * q['skin'] * S * (1 - feat); a *= 1 - .07 * skin; b *= 1 - .10 * skin
        if ok:
            yy, xx = np.mgrid[:H, :W].astype(np.float32); p = P @ M[:, :2].T + M[:, 2]; e0, e1 = p[EYE[0]].mean(0), p[EYE[1]].mean(0); ax = (e1 - e0) / np.hypot(*(e1 - e0)); ay = np.array([-ax[1], ax[0]]); mid = (e0 + e1) / 2; fh = max(1., float((p[152] - mid) @ ay)); ov = p[OVAL]; u0, u1 = ((ov - mid) @ ax).min(), ((ov - mid) @ ax).max()
            X, Y = xx - mid[0], yy - mid[1]; u = (X * ax[0] + Y * ax[1] - (u0 + u1) / 2) / ((u1 - u0) / 2); v = (X * ay[0] + Y * ay[1]) / fh; au = np.abs(u); near = (1 - ss(np.abs(X * ax[0] + Y * ax[1]) / fh, 1.3, 1.55)) * (1 - ss(v, 2.2, 2.6)); Sf = S * near * w * q['contour']
            under = ss(v - (.38 + .60 * (1 - np.clip(au, 0, 1))), -.06, .34) * ss(au, .36, .90); L -= (4.5 * ss(au, .5, 1.02) * ss(v, .05, .55) + 6.5 * under + 8.0 * ss(v, .94, 1.16)) * Sf      # 턱 옆·턱 아래에만 옅은 그늘(화장 쉐딩 세기)
            L += 1.6 * np.exp(-(u / .40) ** 2 / 2) * np.exp(-((v - .28) / .42) ** 2 / 2) * Sf; e = cv2.GaussianBlur(feat, (0, 0), .8 * k) * S * w * q['eye']; L += (L - cv2.GaussianBlur(L, (0, 0), 2.0 * k)) * .55 * e                                       # 눈·코·입 결을 또렷하게(새로 그리지 않고 있는 것만)
    im = cv2.cvtColor(np.dstack([np.clip(L, 0, 100), a, b]).astype(np.float32), cv2.COLOR_LAB2BGR)
    if q['blur'] > 0:                                        # 렌즈처럼: 형에게서 멀어질수록 아주 조금 부드럽게(윤곽선을 따라 자르지 않음)
        far = 1 - ss(wide(A, 16.), .02, .22); im += (cv2.GaussianBlur(im, (0, 0), q['blur'] * k) - im) * far[..., None]
    # 전체: 형 쪽에 창가 같은 넓은 빛, 필름 느낌의 얕은 곡선, 가장자리 살짝 어둡게, 고른 선명도와 고운 입자(화면 전체에 똑같이 → 한 카메라로 찍은 느낌)
    yy, xx = np.mgrid[:H, :W].astype(np.float32); hd = M[:, :2] @ C.head[i, :2] + M[:, 2]; im *= (1 + .07 * q['light'] * np.exp(-(((xx - hd[0]) / (.34 * W)) ** 2 + ((yy - hd[1] - .10 * H) / (.20 * H)) ** 2) / 2))[..., None]; im *= (1 - q['vig'] * ss(np.hypot((xx - hd[0]) / (.95 * W), (yy - hd[1] - .22 * H) / (.72 * H)), .45, 1.25))[..., None]; im = im.clip(0, 1)
    im = im + .045 * q['curve'] * np.sin(2 * np.pi * (im - .5)); lum = (im @ np.array([.114, .587, .299], np.float32))[..., None]; im = im + (1 - ss(lum, 0, .4)) * np.array([.012, .006, 0], np.float32) + ss(lum, .5, 1) * np.array([-.006, 0, .006], np.float32)
    ms = S > .7
    if ms.sum() > 200: g0 = float((im0[ms] @ np.array([.114, .587, .299], np.float32)).mean()); g1 = float((im[ms] @ np.array([.114, .587, .299], np.float32)).mean()); im = im * (1 + (g0 / g1 - 1) * skin)[..., None]      # 피부 밝기는 받은 그대로(하얘지지 않게)
    d = im - cv2.GaussianBlur(im, (0, 0), 1.7); im = im + np.clip(np.sign(d) * np.maximum(np.abs(d) - .005, 0) * q['sharp'], -.05, .035)      # 눈송이·글자 둘레에 테두리가 생기지 않게 세기를 막아 둠
    rng = np.random.default_rng(seed); n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .85); n /= n.std(); im = im + (n * q['grain'] * (1.15 - .6 * lum[..., 0]))[..., None]
    return (im.clip(0, 1) * 255 + .5).astype(np.uint8)
