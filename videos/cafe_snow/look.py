"""더우인 왕홍 느낌 보정(12/29 사용자: 「더우인 틱톡 필터처럼 잘생기게」「옷 핏 잘 나오게, 뚱뚱해 보이지 않게」「전문가 퀄리티」)
- 얼굴·몸 모양은 절대 밀거나 줄이지 않음(진짜 사람 모양은 그대로). 대신 빛·색·화장 같은 음영·배경 흐림·구도로 멋있게.
- 피부: 얼룩만 고르게 + 맑고 밝은 톤 + 눈 밑 밝게 + 턱선 아래·볼 뒤쪽 음영 + 입술 혈색 / 옷: 누렇고 푸른 얼룩을 빼고 깊은 검정 + 가죽 윤기 / 배경: 발 근처는 또렷하게, 뒤로 갈수록 흐리게(눈송이는 또렷하게 남김) / 전체: 은은한 빛 번짐·필름 색.
준비 자료(cache)는 prep.py가 만듦. render(k, i, M) = k번 영상의 i번째 장면을 자리 M(원본→1080x1920)으로 잘라 보정한 그림."""
import os
import numpy as np, cv2

CACHE = os.environ.get('BEAUTY_CACHE', '')
W, H = 1080, 1920
OVAL = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109]
LIP_O = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185]
LIP_I = [78, 95, 88, 178, 87, 14, 317, 402, 318, 324, 308, 415, 310, 311, 312, 13, 82, 81, 80, 191]
EYE = ([33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246], [263, 249, 390, 373, 374, 380, 381, 382, 362, 398, 384, 385, 386, 387, 388, 466])
BROW = ([70, 63, 105, 66, 107, 55, 65, 52, 53, 46], [300, 293, 334, 296, 336, 285, 295, 282, 283, 276])


def ss(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


class Clip:
    def __init__(s, k):
        L = lambda n: np.load(f'{CACHE}/{n}{k}.npy', mmap_mode='r')
        s.F, s.A, s.HM = L('fu'), L('al'), L('hm'); s.N = len(s.F)
        h = np.load(f'{CACHE}/head{k}.npz'); s.head = h['sm']; s.bx = h['bx']
        f = np.load(f'{CACHE}/face{k}.npz'); s.O = f['O'].astype(np.float32); P = f['P']; rel = P - s.O[:, None]; ok = ~np.isnan(P[:, 0, 0])
        # 얼굴 자리·확신도는 앞뒤 장면과 섞어 떨림을 없앰
        s.P = np.full_like(P, np.nan); s.c = np.zeros(s.N, np.float32); g = np.exp(-(np.arange(-3, 4) / 1.6) ** 2 / 2)
        for i in range(s.N):
            a = [(j, w) for j, w in zip(range(i - 3, i + 4), g) if 0 <= j < s.N and ok[j]]
            if a:
                ws = sum(w for _, w in a); s.P[i] = sum(rel[j] * w for j, w in a) / ws + s.O[i]
        q = np.convolve(np.pad(ok.astype(np.float32), 8, 'edge'), np.ones(17) / 17, 'valid'); s.c = ss(q, .45, 1.0).astype(np.float32)

    def head_mask(s, i):
        a = [(j, w) for j, w in ((i - 2, .5), (i - 1, .8), (i, 1), (i + 1, .8), (i + 2, .5)) if 0 <= j < s.N]
        return sum(s.HM[j].astype(np.float32) * w for j, w in a) / sum(w for _, w in a) / 255


def poly(P, idx, M, k, blur):
    q = P[idx] @ M[:, :2].T + M[:, 2]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(q * 8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    return cv2.GaussianBlur(m, (0, 0), max(.6, blur * k)).astype(np.float32) / 255


def nblur(x, m, s):                                        # 가려진 곳을 빼고 흐리기
    n = cv2.GaussianBlur(m, (0, 0), s) + 1e-4; y = cv2.GaussianBlur(x * (m[..., None] if x.ndim == 3 else m), (0, 0), s)
    return y / (n[..., None] if x.ndim == 3 else n)


def render(C, i, M, amt=1.0, seed=0, bgblur=1.0):
    k = float(np.hypot(M[0, 0], M[0, 1])); src = np.asarray(C.F[i]); src = cv2.addWeighted(cv2.bilateralFilter(src, 5, 14, 2), .7, src, .3, 0)
    im = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255
    al = np.asarray(C.A[max(0, i - 1):i + 2]).astype(np.float32); al = al.mean(0) * .4 + np.asarray(C.A[i]).astype(np.float32) * .6
    A = cv2.warpAffine(al / 255, M, (W, H), flags=cv2.INTER_CUBIC); A = ss(A, .22, .86); A = cv2.GaussianBlur(A, (0, 0), .45 * k)
    O = C.O[i]; T = M.copy(); T[:, 2] += M[:, :2] @ O; hm = np.clip(cv2.warpAffine(C.head_mask(i), T, (W, H), flags=cv2.INTER_CUBIC), 0, 1); S, HR, FS = (hm[..., j] * A for j in range(3))
    lab = cv2.cvtColor(im.clip(0, 1), cv2.COLOR_BGR2LAB); L, a, b = lab[..., 0].copy(), lab[..., 1].copy(), lab[..., 2].copy(); L0 = L.copy()
    yy, xx = np.mgrid[:H, :W].astype(np.float32); head = M[:, :2] @ C.head[i, :2] + M[:, 2]; fy = float((M[:, :2] @ np.array([C.head[i, 0], C.head[i, 2]]) + M[:, 2])[1]); body = fy - head[1]
    c = np.hypot(a, b); hue = np.degrees(np.arctan2(b, a))
    hand = A * (1 - ss(S + HR, .1, .5)) * ss(a, 5, 9) * ss(c, 12, 18) * (1 - ss(c, 36, 44)) * (1 - ss(hue, 66, 74)) * (1 - ss(yy, fy - .30 * body, fy - .22 * body)); hand = cv2.GaussianBlur(hand, (0, 0), .8 * k)
    SK = np.clip(S + hand, 0, 1)
    # ── 옷: 얼룩 색을 빼고 깊은 검정 + 윤기, 바깥쪽은 살짝 그늘(실제 옷 모양은 그대로)
    CL = A * (1 - SK) * (1 - HR); q = 1 - CL * (1 - (.16 + .84 * ss(c, 13, 27))) * amt; a *= q; b *= q
    dark = 100 * (np.clip(L, 0, 100) / 100) ** 1.30; hi = ss(L, 46, 74); Lc = dark * (1 - hi) + (L * 1.03 + 1.2) * hi
    Lc += (L - cv2.GaussianBlur(L, (0, 0), 5 * k)) * .42 * (1 - hi)                                       # 가죽 주름·윤기
    d = cv2.distanceTransform((A > .5).astype(np.uint8), cv2.DIST_L2, 5); edge = 1 - ss(d, 1.5 * k, 21 * k); Lc *= 1 - .30 * edge * (1 - .55 * hi)
    L += (Lc - L) * CL * amt
    # ── 머리: 진한 검정, 결 살리기
    L += (L * .90 + (L - cv2.GaussianBlur(L, (0, 0), 2.2 * k)) * .55 - L) * HR * amt; a *= 1 - .5 * HR * amt; b *= 1 - .55 * HR * amt
    # ── 피부
    x0, x1, y0, y1 = 0, W, 0, H
    bl = cv2.bilateralFilter(L, 0, 6.5, 2.1 * k) if SK.max() > .1 else L
    L += (bl - L) * .72 * S * amt; L += (bl - L) * .45 * hand * amt; m = SK + 1e-3
    a += (nblur(a, m, 2.6 * k) - a) * .8 * SK * amt; b += (nblur(b, m, 2.6 * k) - b) * .8 * SK * amt
    if S.sum() > 50:
        ml = float((L * S).sum() / S.sum()); lo = nblur(L, S + 1e-3, 7 * k); L += (ml - lo) * .22 * S * amt                    # 빛 얼룩 고르게
        aim = 74.0; up = np.clip((aim - ml), 0, 14); L += up * S * (1 - ss(L, 80, 95)) * amt
    L += 4.5 * hand * (1 - ss(L, 74, 92)) * amt
    a += (a * .80 + .8 - a) * SK * amt; b += (b * .66 - b) * SK * amt
    w = float(C.c[i]) * amt
    if w > .02 and not np.isnan(C.P[i, 0, 0]):
        P = C.P[i]; pm = lambda ix, bl_: poly(P, ix, M, k, bl_); q = P @ M[:, :2].T + M[:, 2]
        e0, e1 = q[EYE[0]].mean(0), q[EYE[1]].mean(0); ax = (e1 - e0) / np.hypot(*(e1 - e0)); ay = np.array([-ax[1], ax[0]]); mid = (e0 + e1) / 2; chin = q[152]; fh = max(1., float((chin - mid) @ ay))
        ov = q[OVAL]; u0, u1 = ((ov - mid) @ ax).min(), ((ov - mid) @ ax).max(); X, Y = xx - mid[0], yy - mid[1]; u = (X * ax[0] + Y * ax[1] - (u0 + u1) / 2) / ((u1 - u0) / 2); v = (X * ay[0] + Y * ay[1]) / fh
        FO = pm(OVAL, .9); side = ss(np.abs(u), .50, .98)
        L -= 7.0 * side * ss(v, .22, .62) * S * w                                                            # 볼 뒤쪽~턱 옆 음영(화장)
        L -= 9.0 * ss(v, .93, 1.10) * S * w                                                                  # 턱선 바로 아래 그늘
        L += 2.6 * np.exp(-(u / .16) ** 2 / 2) * np.exp(-((v - .20) / .26) ** 2 / 2) * S * w                 # 콧대 빛
        L += 3.2 * np.exp(-((np.abs(u) - .40) / .17) ** 2 / 2) * np.exp(-((v - .27) / .13) ** 2 / 2) * S * w   # 눈 밑 밝게
        lip = np.clip(pm(LIP_O, .35) - pm(LIP_I, .25), 0, 1) * w; a += 7.0 * lip; b += 1.2 * lip; L -= 1.5 * lip
        br = sum(pm(ix, .5) for ix in BROW) * w; L -= 5.0 * br * (1 - ss(L, 70, 88)); eye = np.clip(sum(pm(ix, 1.0) for ix in EYE), 0, 1) * w
        L += (L - cv2.GaussianBlur(L, (0, 0), 1.5 * k)) * .8 * eye; L -= 3.0 * eye * (1 - ss(L, 34, 56))
    lab = np.dstack([np.clip(L, 0, 100), a, b]).astype(np.float32); per = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    # ── 배경: 눈송이는 따로 떼어 또렷하게, 나머지는 발에서 멀수록 흐리게 + 살짝 어둡고 차분하게
    BL = L0; med = cv2.resize(cv2.medianBlur(cv2.resize(BL, (W // 3, H // 3), interpolation=cv2.INTER_AREA).round().clip(0, 255).astype(np.uint8), max(5, int(2.6 * k) | 1)), (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    fl = ss(L0 - med, 13, 34) * (1 - A); keep = np.clip(1 - A - .6 * fl, 0, 1); bg = im
    s1, s2 = 2.2 * k * bgblur, 5.2 * k * bgblur; sm = lambda z, s: cv2.resize(nblur(cv2.resize(z, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.resize(keep, (W // 2, H // 2), interpolation=cv2.INTER_AREA), s / 2), (W, H), interpolation=cv2.INTER_LINEAR)
    b1, b2 = sm(bg, s1), sm(bg, s2); far = 1 - ss(yy, fy - .42 * body, fy - .02 * body); z = far[..., None]; bb = bg * (1 - ss(z, 0, .35)) + b1 * ss(z, 0, .35); bb = bb * (1 - ss(z, .35, 1)) + b2 * ss(z, .35, 1)
    bb = bb * (A[..., None] < .999) + b1 * (A[..., None] >= .999); lb = cv2.cvtColor(bb.clip(0, 1).astype(np.float32), cv2.COLOR_BGR2LAB); lb[..., 0] = lb[..., 0] * .90 - 1.0 * (1 - ss(lb[..., 0], 10, 40)); g = ss(lb[..., 2], 3, 16) * ss(-lb[..., 1], 0, 8)
    lb[..., 1] = lb[..., 1] * (1 - .30 * g) ; lb[..., 2] = lb[..., 2] * (1 - .42 * g) - 1.2; bb = cv2.cvtColor(np.clip(lb, [0, -127, -127], [100, 127, 127]).astype(np.float32), cv2.COLOR_LAB2BGR)
    fw = np.clip(fl * 1.05, 0, 1)[..., None]; bb = bb * (1 - fw) + np.maximum(bb, np.array([.98, .97, .95], np.float32) * (.70 + .30 * ss(L0, 55, 90)[..., None])) * fw
    out = per * A[..., None] + bb * (1 - A[..., None])
    # ── 전체: 형 쪽에 부드러운 빛, 필름 색, 은은한 번짐, 가장자리 어둡게
    cx, cy = head[0], head[1] + .24 * body; r = np.hypot((xx - cx) / (.80 * W), (yy - cy) / (.62 * H)); out *= (1.055 - .30 * ss(r, .45, 1.35))[..., None]
    out *= (1 + .07 * np.exp(-(((xx - head[0]) / (.26 * W)) ** 2 + ((yy - head[1] - .05 * body) / (.14 * H)) ** 2) / 2) * A)[..., None]
    out = out.clip(0, 1.2); lum = out @ np.array([.114, .587, .299], np.float32); hiL = out * ss(lum, .52, .95)[..., None]; h4 = cv2.resize(hiL, (W // 4, H // 4), interpolation=cv2.INTER_AREA); gl = cv2.resize(cv2.GaussianBlur(h4, (0, 0), 7) * .6 + cv2.GaussianBlur(h4, (0, 0), 18) * .4, (W, H), interpolation=cv2.INTER_LINEAR)
    out = 1 - (1 - out.clip(0, 1)) * (1 - gl * .30); t = out; out = t + .085 * np.sin(2 * np.pi * (t - .5)) * .9; out = out.clip(0, 1); lum = (out @ np.array([.114, .587, .299], np.float32))[..., None]
    out += (1 - ss(lum, 0, .45)) * np.array([.014, .005, -.006], np.float32) + ss(lum, .5, 1) * np.array([-.004, -.001, .009], np.float32)      # 그늘은 살짝 푸르게, 밝은 곳은 따뜻하게
    pr = cv2.GaussianBlur(out.astype(np.float32), (0, 0), 1.9); out = out + (out - pr) * (.55 * A + .10)[..., None]
    rng = np.random.default_rng(seed); n = cv2.GaussianBlur(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), .6); n = cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC); out += (n * .0125 * (1 - .5 * lum[..., 0]))[..., None]
    return (out.clip(0, 1) * 255 + .5).astype(np.uint8)
