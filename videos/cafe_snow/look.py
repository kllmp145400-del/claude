"""[폐기한 센 보정 — AI 티가 난다는 말을 들음. 지금은 look2.py. 공통 도구(Clip·poly 등)만 여기서 가져다 씀]
더우인 왕홍 느낌 보정(12/29 사용자: 「더우인 틱톡 필터처럼 잘생기게」「옷 핏 잘 나오게, 뚱뚱해 보이지 않게」「전문가 퀄리티」)
- 얼굴·몸 모양은 절대 밀거나 줄이지 않음(진짜 사람 모양은 그대로). 대신 빛·색·화장 같은 음영·배경 흐림·구도로 멋있게.
- 피부: 하얗게 만들지 않기(12/29 사용자 「하얗게 말고 얼굴 보정」) = 원래 피부색 그대로 얼룩만 고르게 + 얼굴 가운데는 살짝 밝게·볼 옆과 턱선 아래는 그늘(갸름해 보이는 화장 음영) + 눈썹·눈매 또렷하게 + 입술 혈색 / 옷: 누렇고 푸른 얼룩을 빼고 깊은 검정 + 가죽 윤기 / 배경: 발 근처는 또렷하게, 뒤로 갈수록 흐리게(눈송이는 또렷하게 남김) / 전체: 은은한 빛 번짐·필름 색.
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
        s.F, s.R, s.SM, s.HM = L('fu'), L('raw'), L('sm'), L('hm'); s.N = len(s.F)
        s.k = k; s.hs = {}; s.cam = np.load(f'{CACHE}/cam{k}.npy'); s.dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
        g = f'{CACHE}/gain{k}.npy'; s.G = np.load(g) if os.path.exists(g) else np.ones((s.N, 3), np.float32)   # 밝기가 톡톡 튀는 것 펴기(prep/gain.py)
        h = np.load(f'{CACHE}/head{k}.npz'); s.head = h['sm']; s.bx = h['bx']
        f = np.load(f'{CACHE}/face{k}.npz'); s.O = f['O'].astype(np.float32); P = f['P']; rel = P - s.O[:, None]; ok = ~np.isnan(P[:, 0, 0])
        q = np.stack([P[:, :, 0].mean(1), P[:, :, 1].mean(1), np.hypot(*(P[:, 10] - P[:, 152]).T)], 1)               # 얼굴 자리를 엉뚱하게 읽은 장면 버리기(앞뒤와 11px 넘게 튀는 것)
        for i in np.where(ok)[0]:
            n = [j for j in range(max(0, i - 6), min(s.N, i + 7)) if j != i and not np.isnan(q[j, 0])]
            if len(n) < 3 or np.abs(q[i] - np.median(q[n], 0)).max() > 11: ok[i] = False
        # 얼굴 자리·확신도는 앞뒤 장면과 섞어 떨림을 없앰
        s.P = np.full_like(P, np.nan); s.c = np.zeros(s.N, np.float32); g = np.exp(-(np.arange(-3, 4) / 1.6) ** 2 / 2)
        for i in range(s.N):
            a = [(j, w) for j, w in zip(range(i - 3, i + 4), g) if 0 <= j < s.N and ok[j]]
            if a:
                ws = sum(w for _, w in a); s.P[i] = sum(rel[j] * w for j, w in a) / ws + s.O[i]
        q = np.convolve(np.pad(ok.astype(np.float32), 8, 'edge'), np.ones(17) / 17, 'valid'); s.c = ss(q, .45, 1.0).astype(np.float32)

    def to(s, j, i):                                          # j번째 장면 → i번째 장면으로 맞추는 배경 움직임
        T = np.eye(3); c = np.array([360., 640.]); lo, hi = min(i, j), max(i, j)
        for n in range(lo + 1, hi + 1):
            dx, dy, th, ls = s.cam[n]; z = np.exp(ls); R = z * np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]); t = c + (dx, dy) - R @ c; T = np.array([[*R[0], t[0]], [*R[1], t[1]], [0, 0, 1]]) @ T
        return (T if j < i else np.linalg.inv(T))[:2]

    def gray(s, i, q=2):
        g = cv2.cvtColor(np.asarray(s.F[i]), cv2.COLOR_BGR2GRAY); return cv2.resize(g, (720 // q, 1280 // q), interpolation=cv2.INTER_AREA)

    def has(s, j):
        if j not in s.hs: s.hs[j] = bool(s.SM[j, ::20, ::20].any())
        return s.hs[j]

    def matte(s, i):                                          # 모양을 따 둔 앞뒤 장면 3~4장을 움직임에 맞춰 겹쳐 가운데 값 → 한 장만 잘못 딴 모양은 빠짐
        me = [i] if s.has(i) else []; lo = [j for j in range(i - 1, max(-1, i - 13), -1) if s.has(j)][:3]; hi = [j for j in range(i + 1, min(s.N, i + 13)) if s.has(j)][:3]; n = 1 if me else 2; V = []
        js = me + (lo[:n] + hi[:n] if len(lo) >= n and len(hi) >= n else (lo + hi)[:3 - len(me)] if not (lo and hi) else (lo[:1] + hi[:2] if len(hi) > len(lo) else lo[:2] + hi[:1])); assert js, i
        for j in js:
            v = s.SM[j].astype(np.float32) / 255
            if j != i:
                f = cv2.resize(s.dis.calc(s.gray(i), s.gray(j), None), (720, 1280)) * 2; Y, X = np.mgrid[:1280, :720].astype(np.float32); v = cv2.remap(v, X + f[..., 0], Y + f[..., 1], cv2.INTER_LINEAR)
            V.append(v)
        m = np.median(np.stack(V), 0).astype(np.float32)
        if s.k == '74' and 436 <= i <= 540: m = s.trim(m, i)
        if s.k == '73' and 554 <= i <= 575: m = s.unghost(m, i)
        g = np.asarray(s.F[i]).astype(np.float32) / 255; m = cv2.GaussianBlur(m, (0, 0), .8); f = guided(g, m, 5, 3e-4); return np.clip(f, 0, 1) * ss(m, .04, .30) + (1 - (1 - np.clip(f, 0, 1)) * (1 - ss(m, .72, .96)) - np.clip(f, 0, 1)) * (m > .5)

    def unghost(s, m, i):                                     # 영상이 눌리면서 머리 왼쪽에 남은 잔상 떼기: 잔상이 없는 두 장면의 머리 윤곽을 얼굴 자리에 맞춰 그 바깥만 지움
        t = np.ones((1280, 720), np.float32); b = s.P[i][OVAL]
        for j in (548, 576):
            a = s.P[j][OVAL]; q = a - a.mean(0), b - b.mean(0); z = np.sqrt((q[1] ** 2).sum() / (q[0] ** 2).sum()); T = np.float32([[z, 0, 0], [0, z, 0]]); T[:, 2] = b.mean(0) - z * a.mean(0); t = np.minimum(t, cv2.warpAffine(s.SM[j].astype(np.float32) / 255, T, (720, 1280)))
        c = b.mean(0); Y, X = np.mgrid[:1280, :720].astype(np.float32); h = np.ptp(b[:, 1]); up = (1 - ss(Y, c[1] - .25 * h, c[1] - .05 * h)); r = int(.40 * h) | 1
        o = cv2.morphologyEx(np.where(Y < c[1] + .5 * h, t, 0).astype(np.float32), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))); t = t * (1 - up) + np.minimum(t, o) * up; t = ss(cv2.GaussianBlur(t, (0, 0), .8), .30, .80)
        w = (1 - ss(X, c[0] - .30 * h, c[0] - .10 * h)) * (1 - ss(Y, c[1] + .30 * h, c[1] + .45 * h)) * ss(X, c[0] - 1.5 * h, c[0] - 1.3 * h); n = m * (1 - w) + np.minimum(m, t) * w; s.gh = i, np.clip(m - n, 0, 1); return n

    def trim(s, m, i):                                        # 형 어깨 뒤에 있는 흰 리본 장식이 어깨에 뿔처럼 붙는 것 떼기(리본 자리는 500번째 장면 기준)
        T = s.to(500, i); dx, dy = T @ np.array([356., 632., 1.]) - (356., 632.); xl, xr = int(round(335 + dx)), int(round(374 + dx)); y0, y1 = int(590 + dy), int(690 + dy)
        yb = int(666 + dy); top = lambda x: np.median([yb - int(np.argmax(np.r_[m[y0 - 40:yb, q][::-1], 0] <= .5)) for q in range(x - 1, x + 2)]); a = top(xl)
        while xr > xl + 22 and top(xr) < 610 + dy: xr -= 1          # 목·턱에 닿으면 어깨가 나올 때까지 안쪽으로
        b = top(xr); n = np.arange(xl, xr + 1); t = (n - xl) / (xr - xl); ln = a + (b - a) * t - 3 * 4 * t * (1 - t); Y = np.arange(y0 - 12, y1)[:, None]
        m = m.copy(); m[y0 - 12:y1, xl:xr + 1] *= ss(Y.astype(np.float32), ln - 1.2, ln + 1.2).astype(np.float32); return m

    def flakes(s, i):                                         # 앞뒤 장면에는 없고 지금만 있는 밝은 점 = 떨어지는 눈송이
        g = s.R[i].max(2).astype(np.float32); o = np.zeros_like(g)
        for j in (i - 5, i + 5, i + 9 if i < 9 else i - 9):
            if 0 <= j < s.N:
                w = cv2.warpAffine(cv2.dilate(s.R[j].max(2), np.ones((3, 3), np.uint8)), s.to(j, i), (720, 1280), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); o = np.maximum(o, w) if j != i - 5 or i < 5 else w
        return ss(cv2.GaussianBlur(g - o, (0, 0), .6), 9, 34)

    def sr(s, i):
        f = f'{CACHE}/sr{s.k}/{i}.npz'
        if not os.path.exists(f): return None
        z = np.load(f); return float(z['x']), float(z['y']), z['im']

    def head_mask(s, i):
        a = [(j, w) for j, w in ((i - 2, .5), (i - 1, .8), (i, 1), (i + 1, .8), (i + 2, .5)) if 0 <= j < s.N]
        return sum(s.HM[j].astype(np.float32) * w for j, w in a) / sum(w for _, w in a) / 255


def guided(I, p, r, eps):                                  # 사진 결을 따라 가장자리를 자연스럽게(머리카락·옷 끝)
    b = lambda x: cv2.blur(x, (2 * r + 1, 2 * r + 1), borderType=cv2.BORDER_REPLICATE); g = I.mean(2); mg, mp = b(g), b(p); a = (b(g * p) - mg * mp) / (b(g * g) - mg * mg + eps); c = mp - a * mg
    return b(a) * g + b(c)


def poly(P, idx, M, k, blur):
    q = P[idx] @ M[:, :2].T + M[:, 2]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(q * 8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    return cv2.GaussianBlur(m, (0, 0), max(.6, blur * k)).astype(np.float32) / 255


def nblur(x, m, s):                                        # 가려진 곳을 빼고 흐리기
    n = cv2.GaussianBlur(m, (0, 0), s) + 1e-4; y = cv2.GaussianBlur(x * (m[..., None] if x.ndim == 3 else m), (0, 0), s)
    return y / (n[..., None] if x.ndim == 3 else n)


def render(C, i, M, amt=1.0, seed=0, bgblur=1.0, sr=True):
    k = float(np.hypot(M[0, 0], M[0, 1])); src = np.asarray(C.F[i]); src = cv2.addWeighted(cv2.bilateralFilter(src, 7, 17, 2.4), .82, src, .18, 0)
    im = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255 * C.G[i]; im0 = im
    q = C.sr(i) if sr else None                                               # 옷만 화질을 살린 그림(얼굴·머리카락·손은 원래 장면 그대로 — 얼굴 생김새가 바뀌지 않게, 머리는 모자처럼 뭉개지지 않게)
    if q is not None:
        sx, sy, si = q; T2 = np.float32([[M[0, 0] / 2, M[0, 1] / 2, M[0, 0] * (sx - .25) + M[0, 1] * (sy - .25) + M[0, 2]], [M[1, 0] / 2, M[1, 1] / 2, M[1, 0] * (sx - .25) + M[1, 1] * (sy - .25) + M[1, 2]]]); im_sr = cv2.warpAffine(si, T2, (W, H), flags=cv2.INTER_CUBIC).astype(np.float32) / 255 * C.G[i]; ok_sr = cv2.warpAffine(np.pad(np.ones((si.shape[0] - 24, si.shape[1] - 24), np.float32), 12), T2, (W, H))
    A = np.clip(cv2.warpAffine(C.matte(i).astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC), 0, 1); A = ss(cv2.GaussianBlur(A, (0, 0), .55 * k), .20, .86)
    O = C.O[i]; T = M.copy(); T[:, 2] += M[:, :2] @ O; hm = np.clip(cv2.warpAffine(C.head_mask(i), T, (W, H), flags=cv2.INTER_CUBIC), 0, 1); S, HR, FS = (hm[..., j] * A for j in range(3))
    if q is not None:
        l0 = cv2.cvtColor(im.clip(0, 1), cv2.COLOR_BGR2LAB); sk0 = ss(l0[..., 1], 6, 10) * ss(np.hypot(l0[..., 1], l0[..., 2]), 14, 20) * ss(l0[..., 0], 28, 42); nos = 1 - np.clip(cv2.GaussianBlur(cv2.dilate(np.maximum(S, sk0 * A), np.ones((9, 9), np.uint8)), (0, 0), 1.2 * k), 0, 1); im = im + (im_sr - im) * (.80 * A * nos * ok_sr * (1 - np.clip(1.3 * HR, 0, 1)))[..., None]
    lab = cv2.cvtColor(im.clip(0, 1), cv2.COLOR_BGR2LAB); L, a, b = lab[..., 0].copy(), lab[..., 1].copy(), lab[..., 2].copy(); L0 = L.copy()
    yy, xx = np.mgrid[:H, :W].astype(np.float32); head = M[:, :2] @ C.head[i, :2] + M[:, 2]; fy = float((M[:, :2] @ np.array([C.head[i, 0], C.head[i, 2]]) + M[:, 2])[1]); body = fy - head[1]
    c = np.hypot(a, b); hue = np.degrees(np.arctan2(b, a))
    # 빨리 움직이는 손끝은 모양 따기에서 빠지고 눈송이로 착각하기 쉬움 → 형 바로 옆에서 움직이는 살색은 형으로
    f0 = np.clip(cv2.warpAffine(C.flakes(i).astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC), 0, 1); sc = (ss(a, 4, 9) * ss(c, 9, 16) * (1 - ss(c, 40, 50)) * (1 - ss(hue, 68, 78)) * ss(L, 30, 42)).astype(np.float32)
    e9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(3 * k) | 1,) * 2); nr = cv2.resize(cv2.dilate(cv2.resize((A > .5).astype(np.float32), (W // 4, H // 4), interpolation=cv2.INTER_AREA), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(9 * k) | 1,) * 2)), (W, H)); hx = cv2.morphologyEx(((f0 > .25) & (sc > .35) & (nr > .3) & (yy > head[1] + .10 * body) & (yy < fy - .25 * body)).astype(np.uint8), cv2.MORPH_CLOSE, e9)
    n0, lb0, st0, _ = cv2.connectedComponentsWithStats(hx, connectivity=8); ok0 = np.isin(lb0, [j for j in range(1, n0) if st0[j, 4] > 22 * k * k]); A = np.maximum(A, ss(cv2.GaussianBlur(ok0.astype(np.float32), (0, 0), .8 * k), .25, .75))
    hand = A * (1 - ss(S + HR, .1, .5)) * ss(a, 5, 9) * ss(c, 12, 18) * (1 - ss(c, 36, 44)) * (1 - ss(hue, 66, 74)) * (1 - ss(yy, fy - .30 * body, fy - .22 * body)); hand = cv2.GaussianBlur(hand, (0, 0), .8 * k)
    SK = np.clip(S + hand, 0, 1)
    # ── 옷: 얼룩 색을 빼고 깊은 검정 + 윤기, 바깥쪽은 살짝 그늘(실제 옷 모양은 그대로)
    CL = A * (1 - SK) * (1 - HR); q = 1 - CL * (1 - (.16 + .84 * ss(c, 13, 27))) * amt; a *= q; b *= q
    pn = cv2.GaussianBlur(cv2.dilate(ss(L, 80, 90), np.ones((max(3, int(1.5 * k) * 2 + 1),) * 2, np.uint8)), (0, 0), .7 * k); L -= (1 - np.clip(pn, 0, 1)) * ss(L, 40, 56) * .46 * (L - 40) * (1 - ss(cv2.GaussianBlur(c, (0, 0), 1.2 * k), 13, 22)) * CL * amt      # 하늘이 비쳐 희끗하게 뜬 가죽만 누르기(숫자 무늬·눈송이·신발은 그대로)
    dark = 100 * (np.clip(L, 0, 100) / 100) ** 1.17; hi = ss(L, 46, 74); Lc = dark * (1 - hi) + (L * 1.02 + 1.0) * hi
    Lc += (cv2.GaussianBlur(L, (0, 0), 1.6 * k) - cv2.GaussianBlur(L, (0, 0), 9 * k)) * .27 * (1 - hi)                                       # 가죽 주름·윤기
    d = cv2.distanceTransform((A > .5).astype(np.uint8), cv2.DIST_L2, 5); edge = 1 - ss(d, 1.5 * k, 27 * k); Lc *= 1 - .42 * edge * (1 - .6 * hi)
    L += (Lc - L) * CL * amt
    # ── 머리: 진한 검정, 결 살리기
    L += (L - cv2.GaussianBlur(L, (0, 0), 2.6 * k)) * .90 * HR * amt; a *= 1 - .5 * HR * amt; b *= 1 - .55 * HR * amt
    # ── 피부
    x0, x1, y0, y1 = 0, W, 0, H
    bl = cv2.bilateralFilter(L, 0, 6.5, 2.1 * k) if SK.max() > .1 else L
    L += (bl - L) * .72 * S * amt; L += (bl - L) * .45 * hand * amt; m = SK + 1e-3
    cw = m * (.12 + ss(np.hypot(a, b), 9, 19)); a += (nblur(a, cw, 2.6 * k) - a) * .8 * SK * amt; b += (nblur(b, cw, 2.6 * k) - b) * .8 * SK * amt
    if S.sum() > 50:
        ml = float((L * S).sum() / S.sum()); lo = nblur(L, S + 1e-3, 7 * k); L += (ml - lo) * .22 * S * amt                    # 빛 얼룩 고르게
        L -= .5 * np.clip(L - 78, 0, 30) * S * amt                                                             # 번들거림만 누르기(밝기는 원래대로)
    a += (a * .90 - a) * SK * amt; b += (b * .86 - b) * SK * amt
    w = float(C.c[i]) * amt
    if S.sum() > 50:                                         # 영상이 눌리면서 눈가·머리카락 경계에 생긴 보라·붉은 얼룩 → 피부와 같은 색조로(밝고 어두운 모양은 그대로)
        am, bm = float((a * S).sum() / S.sum()), float((b * S).sum() / S.sum()); th = float(np.degrees(np.arctan2(bm, am))); cm = float(np.hypot(am, bm))
        fz = np.clip(cv2.GaussianBlur(S, (0, 0), 2.4 * k) * 1.8, 0, 1) * np.clip(S + HR, 0, 1); lips = poly(C.P[i], LIP_O, M, k, 1.6) if w > .02 and not np.isnan(C.P[i, 0, 0]) else ss(yy, head[1] + .085 * body, head[1] + .10 * body).astype(np.float32)
        h2 = np.degrees(np.arctan2(b, a)); c2 = np.minimum(np.hypot(a, b), cm * .95) * (1 - .6 * HR); u2 = cv2.GaussianBlur((ss(th - h2, 5, 20) * ss(np.hypot(a, b), 4, 9) * fz * (1 - np.clip(1.4 * lips, 0, 1))).astype(np.float32), (0, 0), .7 * k) * amt
        a += (c2 * np.cos(np.radians(th)) - a) * u2; b += (c2 * np.sin(np.radians(th)) - b) * u2
    if w > .02 and not np.isnan(C.P[i, 0, 0]):
        P = C.P[i]; pm = lambda ix, bl_: poly(P, ix, M, k, bl_); q = P @ M[:, :2].T + M[:, 2]
        e0, e1 = q[EYE[0]].mean(0), q[EYE[1]].mean(0); ax = (e1 - e0) / np.hypot(*(e1 - e0)); ay = np.array([-ax[1], ax[0]]); mid = (e0 + e1) / 2; chin = q[152]; fh = max(1., float((chin - mid) @ ay))
        ov = q[OVAL]; u0, u1 = ((ov - mid) @ ax).min(), ((ov - mid) @ ax).max(); X, Y = xx - mid[0], yy - mid[1]; u = (X * ax[0] + Y * ax[1] - (u0 + u1) / 2) / ((u1 - u0) / 2); v = (X * ay[0] + Y * ay[1]) / fh
        near_f = (1 - ss(np.abs(X * ax[0] + Y * ax[1]) / fh, 1.30, 1.55)) * (1 - ss(v, 2.2, 2.6)); Sn = S * near_f; Sf = Sn * w      # 얼굴 옆으로 올라온 손에는 얼굴 그늘을 넣지 않기
        L1 = L.copy(); side = ss(np.abs(u), .42, .96); au = np.abs(u); under = ss(v - (.34 + .62 * (1 - np.clip(au, 0, 1))), -.04, .26) * ss(au, .34, .80)      # 광대 아래에서 입꼬리 쪽으로 내려오는 비스듬한 그늘
        L += 3.0 * np.exp(-(u / .42) ** 2 / 2) * np.exp(-((v - .30) / .48) ** 2 / 2) * Sf                  # 얼굴 가운데는 살짝 밝게
        L -= (8.5 * side * ss(v, .05, .5) + 12.5 * under) * Sf                                              # 볼 뒤쪽~턱 옆 음영(화장)
        L += 2.4 * np.exp(-((au - .62) / .16) ** 2 / 2) * np.exp(-((v - .24) / .10) ** 2 / 2) * Sf              # 광대 위 빛
        L -= 14.0 * ss(v, .92, 1.10) * Sf                                                                 # 턱선 바로 아래 그늘
        L += 2.2 * np.exp(-(u / .13) ** 2 / 2) * np.exp(-((v - .20) / .26) ** 2 / 2) * Sf                 # 콧대 빛
        L += 3.2 * np.exp(-((np.abs(u) - .40) / .17) ** 2 / 2) * np.exp(-((v - .27) / .13) ** 2 / 2) * Sf   # 눈 밑 밝게
        dm = float(((L - L1) * Sn).sum() / max(1., Sn.sum()))
        if dm < -5: L = L1 + (L - L1) * (5 / -dm)                                                             # 그늘이 얼굴 전체에 들어가는 일 막기
        lip = np.clip(pm(LIP_O, .35) - pm(LIP_I, .25), 0, 1) * w; a += 2.6 * lip; b += .4 * lip; L -= 1.5 * lip
        br = sum(pm(ix, .5) for ix in BROW) * w; L -= 8.0 * br * (1 - ss(L, 70, 88)); eye = np.clip(sum(pm(ix, 1.0) for ix in EYE), 0, 1) * w
        L += (L - cv2.GaussianBlur(L, (0, 0), 1.5 * k)) * .8 * eye; L -= 3.0 * eye * (1 - ss(L, 34, 56))
    lab = np.dstack([np.clip(L, 0, 100), a, b]).astype(np.float32); per = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    # ── 배경: 눈송이는 따로 떼어 또렷하게, 나머지는 발에서 멀수록 흐리게 + 살짝 어둡고 차분하게
    gd = cv2.GaussianBlur(cv2.dilate(ok0.astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(9 * k) | 1,) * 2)), (0, 0), .8 * k); fl = f0 * (1 - A) * (1 - .9 * sc) * (1 - np.clip(gd, 0, 1)); keep = np.clip(1 - A - .8 * fl, 0, 1); bg = im
    if getattr(C, 'gh', (None,))[0] == i: keep = keep * (1 - np.clip(1.6 * cv2.GaussianBlur(cv2.warpAffine(C.gh[1].astype(np.float32), M, (W, H)), (0, 0), 1.5 * k), 0, 1))      # 떼어 낸 잔상 자리는 둘레 배경으로 채우기
    s1, s2 = 1.7 * k * bgblur, 4.0 * k * bgblur; sm = lambda z, s: cv2.resize(nblur(cv2.resize(z, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.resize(keep, (W // 2, H // 2), interpolation=cv2.INTER_AREA), s / 2), (W, H), interpolation=cv2.INTER_LINEAR)
    b1, b2 = sm(bg, s1), sm(bg, s2); far = 1 - ss(yy, fy - .42 * body, fy - .02 * body); z = far[..., None]; bb = bg * (1 - ss(z, 0, .35)) + b1 * ss(z, 0, .35); bb = bb * (1 - ss(z, .35, 1)) + b2 * ss(z, .35, 1)
    bb = bb * (A[..., None] < .999) + b1 * (A[..., None] >= .999); lb = cv2.cvtColor(bb.clip(0, 1).astype(np.float32), cv2.COLOR_BGR2LAB); lb[..., 0] = lb[..., 0] * .93; g = ss(lb[..., 2], 3, 16) * ss(-lb[..., 1], 0, 8)
    ab = cv2.resize(cv2.GaussianBlur(cv2.resize(lb[..., 1:], (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 1.1 * k), (W, H)); near = ss(yy, fy - .30 * body, fy + .02 * body)[..., None]; lb[..., 1:] += (ab - lb[..., 1:]) * (.35 + .65 * near); lb[..., 1:] *= 1 - .35 * near; lb[..., 1] = lb[..., 1] * (1 - .30 * g); lb[..., 2] = lb[..., 2] * (1 - .42 * g) - 1.2; bb = cv2.cvtColor(np.clip(lb, [0, -127, -127], [100, 127, 127]).astype(np.float32), cv2.COLOR_LAB2BGR)
    fw = (fl * .80)[..., None]; bb = bb * (1 - fw) + np.maximum(bb, np.array([.97, .96, .95], np.float32) * (.62 + .38 * ss(L0, 45, 88)[..., None])) * fw
    out = per * A[..., None] + bb * (1 - A[..., None])
    # ── 전체: 형 쪽에 부드러운 빛, 필름 색, 은은한 번짐, 가장자리 어둡게
    cx, cy = head[0], head[1] + .24 * body; r = np.hypot((xx - cx) / (.80 * W), (yy - cy) / (.62 * H)); out *= (1.04 - .28 * ss(r, .45, 1.35))[..., None]
    out *= (1 + .03 * np.exp(-(((xx - head[0]) / (.26 * W)) ** 2 + ((yy - head[1] - .05 * body) / (.14 * H)) ** 2) / 2) * A)[..., None]
    out = out.clip(0, 1.2); lum = out @ np.array([.114, .587, .299], np.float32); hiL = out * ss(lum, .52, .95)[..., None]; h4 = cv2.resize(hiL, (W // 4, H // 4), interpolation=cv2.INTER_AREA); gl = cv2.resize(cv2.GaussianBlur(h4, (0, 0), 7) * .6 + cv2.GaussianBlur(h4, (0, 0), 18) * .4, (W, H), interpolation=cv2.INTER_LINEAR)
    out = 1 - (1 - out.clip(0, 1)) * (1 - gl * (.24 * (1 - .75 * SK))[..., None]); t = out; out = t + .062 * np.sin(2 * np.pi * (t - .5)) * .9; out = out.clip(0, 1); lum = (out @ np.array([.114, .587, .299], np.float32))[..., None]
    out += (1 - ss(lum, 0, .45)) * np.array([.014, .005, -.006], np.float32) + ss(lum, .5, 1) * np.array([-.004, -.001, .009], np.float32)      # 그늘은 살짝 푸르게, 밝은 곳은 따뜻하게
    ms = S > .6
    if ms.sum() > 200:                                       # 피부 밝기는 원래 그대로(하얘지지 않게)
        g0 = float((im0[ms] @ np.array([.114, .587, .299], np.float32)).mean()); g1 = float((out[ms] @ np.array([.114, .587, .299], np.float32)).mean()); out *= (1 + (g0 * .985 / g1 - 1) * np.clip(S + hand, 0, 1) * amt)[..., None]
    pr = cv2.GaussianBlur(out.astype(np.float32), (0, 0), 1.9); out = out + (out - pr) * (.30 * A * (1 - .5 * S) + .05)[..., None]
    rng = np.random.default_rng(seed); n = cv2.GaussianBlur(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), .6); n = cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC); out += (n * .0125 * (1 - .5 * lum[..., 0]))[..., None]
    return (out.clip(0, 1) * 255 + .5).astype(np.uint8)
