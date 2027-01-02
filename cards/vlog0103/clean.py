#!/usr/bin/env python3
"""1/3 사진 브이로그(학생 집 수업 날) 사진 정리: 담배 상자·QR·숫자 글씨·목도리 위 이어폰 줄을 지우고 1080x1440으로.
python3 -I clean.py <png 폴더> <lama_fp32.onnx> <나갈 폴더> [이름...]   png = 받은 사진을 똑바로 세워 sRGB로 바꾼 것
사람·고양이·인형·선물·교재 표지는 건드리지 않음. 탁자·노란 책등·화면처럼 단순한 곳만 메움(LaMa) → 옆과 같은 결을 얹음"""
import sys, cv2, numpy as np, onnxruntime as ort
from PIL import Image
D, MODEL, OUT = sys.argv[1:4]; ONLY = sys.argv[4:]
so = ort.SessionOptions(); so.intra_op_num_threads = 2; S = ort.InferenceSession(MODEL, so, providers=['CPUExecutionProvider']); IA, IK = [i.name for i in S.get_inputs()]
hp = lambda q, s=1.6: q - cv2.GaussianBlur(q, (0, 0), s)
def poly(shape, *ps):
    m = np.zeros(shape[:2], np.uint8)
    for p in ps: cv2.fillPoly(m, [np.array(p, np.int32)], 1)
    return m
def fill(im, m, box, sample=None, seed=3):                                   # box 안에서 m을 메움. sample = 결을 가져올 깨끗한 곳(x0,y0,x1,y1)
    x0, y0, x1, y1 = box; c = im[y0:y1, x0:x1].copy(); k = m[y0:y1, x0:x1]; n = 512
    ci = cv2.resize(c, (n, n), interpolation=cv2.INTER_AREA if x1 - x0 > n else cv2.INTER_CUBIC).clip(0, 255); ki = (cv2.resize(k.astype(np.float32), (n, n), interpolation=cv2.INTER_AREA) > .02).astype(np.float32)
    o = S.run(None, {IA: (ci / 255).transpose(2, 0, 1)[None].astype(np.float32), IK: ki[None, None]})[0][0].transpose(1, 2, 0); o = o * 255 if o.max() < 2 else o
    o = cv2.resize(o, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
    if sample:
        a = hp(im[sample[1]:sample[3], sample[0]:sample[2]].mean(-1)); inner = cv2.erode(k, np.ones((5, 5), np.uint8)) > 0; have = hp(o.mean(-1))[inner].std()
        z = np.abs(np.fft.fft2(a)); t = np.real(np.fft.ifft2(z * np.exp(1j * np.angle(np.fft.fft2(np.random.default_rng(seed).normal(size=a.shape)))))); t *= np.sqrt(max(a.std() ** 2 - have ** 2, 0)) / (t.std() + 1e-6)
        t = np.tile(t, (c.shape[0] // t.shape[0] + 1, c.shape[1] // t.shape[1] + 1))[:c.shape[0], :c.shape[1]]; o = o + t[..., None]; print('   결: 메운 곳', have.round(2), '→ 옆', a.std().round(2))
    w = np.maximum(cv2.GaussianBlur(k.astype(np.float32), (0, 0), 1.5), k)[..., None]; im[y0:y1, x0:x1] = (c * (1 - w) + o * w).clip(0, 255)
def plain(im0, m, obj, sample, shade=None, seed=5, coarse=14):                            # 탁자·화면: 둘레의 진짜 색을 안쪽으로 고르게 이어서 메움. obj = 색을 빌리지 않을 물건(책·글씨), shade = 그림자를 넣을 물건 가장자리
    H0, W0 = m.shape; P4 = ((0, 8 - H0 % 4), (0, 8 - W0 % 4)); im = np.pad(im0, P4 + ((0, 0),), 'edge'); m = np.pad(m, P4, 'edge'); obj = np.pad(obj, P4, 'edge')
    ys, xs = np.where(m); H, W = m.shape; y0, y1, x0, x1 = max(0, ys.min() - 48), min(H, ys.max() + 49), max(0, xs.min() - 48), min(W, xs.max() + 49); y1 -= (y1 - y0) % 4; x1 -= (x1 - x0) % 4
    c = im[y0:y1, x0:x1]; k = m[y0:y1, x0:x1].astype(np.float32); o = cv2.dilate(obj[y0:y1, x0:x1].astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32); h, w = k.shape[0] // 4, k.shape[1] // 4
    A = lambda q: cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA); ok = ((k == 0) & (o == 0)).astype(np.float32); K = A(ok) > .6; U = (A(k) > 0) & ~K; B = A(c * ok[..., None]) / (A(ok)[..., None] + 1e-4)
    G = lambda q, s: cv2.GaussianBlur(q, (0, 0), s); kf = K.astype(np.float32); B = np.where(K[..., None], G(B * kf[..., None], 2.5) / (G(kf, 2.5)[..., None] + 1e-6), 0); E = B.copy(); first = kf.copy()
    for s in (3, 6, 12, 24, 48, 96):
        g = G(kf, s); new = (first == 0) & (g > 1e-3); E[new] = (G(B * kf[..., None], s) / (g[..., None] + 1e-9))[new]; first[new] = 1
    use = np.pad((K | U).astype(np.float32), 1); n = sum(np.roll(use, d, ax) for d, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)))[1:-1, 1:-1]; u = U & (n > 0)
    for _ in range(2600):
        q = np.pad(E, ((1, 1), (1, 1), (0, 0))) * use[..., None]; v = q[:-2, 1:-1] + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:]; E[u] = v[u] / n[u][:, None]
    have = (K | U).astype(np.float32); E = np.where(have[..., None] > 0, E, G(E * have[..., None], 2) / (G(have, 2)[..., None] + 1e-6)); E = cv2.resize(E.astype(np.float32), (w * 4, h * 4), interpolation=cv2.INTER_CUBIC)
    a = im[sample[1]:sample[3], sample[0]:sample[2]].mean(-1); a = hp(a, coarse); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]] / 100.; X = np.stack([yy * 0 + 1, yy, xx, yy * yy, xx * xx, xx * yy], -1).reshape(-1, 6); a = a - (X @ np.linalg.lstsq(X, a.ravel(), rcond=None)[0]).reshape(a.shape)
    R = lambda hh, ww: np.hypot(np.fft.fftfreq(hh)[:, None], np.fft.fftfreq(ww)[None]); win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1])); P = np.abs(np.fft.fft2(a * win)) ** 2; r = R(*a.shape); e = np.linspace(0, .5, 20)
    pr = np.array([P[(r >= p) & (r < q)].mean() for p, q in zip(e[:-1], e[1:])]); g = np.real(np.fft.ifft2(np.fft.fft2(np.random.default_rng(seed).normal(size=k.shape)) * np.sqrt(np.interp(R(*k.shape), (e[:-1] + e[1:]) / 2, pr)))); g *= a.std() / g.std()
    if shade:
        d = np.ones(k.shape, np.uint8); cv2.polylines(d, [np.int32(shade) - [x0, y0]], False, 0, 1); d = cv2.distanceTransform(d, cv2.DIST_L2, 5); E = E * (1 - .3 * np.exp(-d / 11))[..., None]
    near = obj[y0:y1, x0:x1] > 0; soft = np.clip(G(k, 5) * 2 - .0, 0, 1) * (1 - near); hard = G(k * (1 - near), .7); wgt = np.where(cv2.dilate(near.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0, hard, np.maximum(soft, k))[..., None]
    c[:] = (c * (1 - wgt) + (E + g[..., None]) * wgt).clip(0, 255); im0[:] = im[:H0, :W0]
def yellow(im): return cv2.morphologyEx(((im[..., 0] - im[..., 2]) > 62).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
def book(im):                                                                # 탁자 위 초록·검은 담배 상자(노란 책 가장자리는 색으로 정확히)
    o = np.maximum(yellow(im), poly(im.shape, [(1090, 731), (1347, 732), (1400, 834), (1400, 900), (1090, 900)])); m = poly(im.shape, [(1128, 548), (1500, 594), (1512, 598), (1512, 1092), (1400, 900), (1300, 760), (1098, 738), (1100, 690)]); m[o > 0] = 0
    plain(im, m, o, (1060, 500, 1140, 540), coarse=2.2, shade=[(1100, 731), (1348, 732), (1401, 838), (1437, 907), (1475, 1003), (1511, 1090)]); return (0, 0, 1512, 2016)
def snack(im):                                                               # 담배 상자 + 그 위 빨간 봉지 / 책 뒤 작은 QR 스티커·주소 줄·바코드 딱지
    o = yellow(im); o[:, 1075:] = 0; o = np.maximum(o, poly(im.shape, [(640, 640), (640, 330), (860, 282), (945, 290), (1010, 316), (1056, 372), (1080, 440), (1080, 640)])); m = poly(im.shape, [(1178, 0), (1512, 0), (1512, 470), (1480, 470), (1470, 330), (1085, 408), (1030, 372), (930, 200), (1040, 130), (1064, 74)]); m[o > 0] = 0
    plain(im, m, o, (1180, 412, 1300, 452), shade=[(1057, 0), (1060, 138), (1000, 167), (935, 203)])
    m = poly(im.shape, [(96, 100), (190, 66), (300, 212), (196, 246)], [(0, 84), (22, 84), (186, 338), (168, 356), (0, 150)], [(0, 404), (30, 440), (26, 482), (0, 486)]); fill(im, m, (0, 0, 560, 560), (330, 130, 420, 220))
    m = poly(im.shape, [(706, 1094), (719, 1094), (720, 1308), (697, 1308), (697, 1212), (704, 1178)]); fill(im, m, (580, 1072, 836, 1328), (684, 1100, 696, 1200))   # 과자 봉지 제조 날짜
    return (0, 0, 1512, 2016)
def doll(im):                                                                # 왼쪽 위 담배 상자와 접시
    m = poly(im.shape, [(0, 0), (520, 0), (536, 100), (552, 250), (546, 300), (520, 322), (497, 352), (392, 390), (240, 446), (92, 512), (66, 486), (0, 360)]); fill(im, m, (0, 0, 800, 800), (560, 60, 640, 200))
    return (90, 190, 1410, 1950)
def mall(im):                                                                # 화면 속 QR과 그 아래 숫자가 든 두 줄, 오른쪽 위 2027 로고
    m = poly(im.shape, [(1020, 1004), (1152, 992), (1172, 1150), (1036, 1176)], [(1018, 1172), (1178, 1156), (1180, 1186), (1292, 1184), (1294, 1216), (1040, 1248), (928, 1248), (926, 1216), (1018, 1206)]); o = cv2.dilate(((im.min(-1) > 135) & (im.max(-1) - im.min(-1) < 75) & (m == 0)).astype(np.uint8), np.ones((5, 5), np.uint8)); plain(im, m, o, (1190, 1120, 1240, 1150), coarse=3)
    m = poly(im.shape, [(411, 1300), (471, 1300), (471, 1330), (411, 1330)]); fill(im, m, (376, 1250, 504, 1378), (425, 1331, 465, 1337))        # 입구 간판의 「C 3口」(영어+숫자)
    m = poly(im.shape, [(1392, 722), (1472, 716), (1476, 836), (1396, 844)]); fill(im, m, (1000, 520, 1512, 1032))
    return (0, 0, 1512, 2016)
def scarf(im):                                                               # 목도리 위 하얀 이어폰 줄
    k = 1932 / 1500; P = [[(262, 0), (232, 30), (226, 62), (234, 100), (260, 165), (300, 245), (350, 330), (400, 400), (455, 465), (500, 530), (550, 600), (595, 680), (612, 735), (625, 800), (650, 865), (665, 910), (683, 965)],
        [(855, 82), (800, 118), (745, 165), (700, 210), (660, 265), (635, 330), (622, 400), (612, 480), (604, 560), (602, 640), (606, 700), (625, 745), (645, 800), (655, 850), (680, 900), (712, 965)],
        [(700, 965), (712, 1000), (735, 1055), (765, 1130), (800, 1220), (840, 1330), (870, 1420), (895, 1510), (920, 1600), (955, 1700), (1000, 1800), (1040, 1890), (1090, 2004)]]
    near = np.zeros(im.shape[:2], np.uint8); [cv2.polylines(near, [np.int32(np.array(p) * k)], False, 1, 62) for p in P]; L = im.mean(-1); bg = cv2.medianBlur(cv2.resize(L, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA).round().astype(np.uint8), 41); bg = cv2.resize(bg, im.shape[1::-1]).astype(np.float32)
    m = ((near > 0) & (L - bg > 26)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(l, [i for i in range(1, n) if st[i, 4] > 900]).astype(np.uint8)
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); cv2.polylines(m, [np.int32(np.array([(272, -6), (250, 10), (234, 32), (227, 56), (230, 90)]) * k)], False, 1, 40); cv2.imwrite(OUT + '/scarf_mask.png', m * 255); H, W = m.shape
    for y in range(0, H, 380):                                               # 위에서 아래로 한 칸씩
        ys, xs = np.where(m[y:y + 400]); 
        if len(xs) == 0: continue
        for a in range(max(0, xs.min() - 60), xs.max() + 1, 420):
            x0 = min(a, W - 512); y0 = min(max(0, y - 56), H - 512)
            if m[y0:y0 + 512, x0:x0 + 512].any(): fill(im, m, (x0, y0, x0 + 512, y0 + 512)); m[y0:y0 + 512 - 56, x0:x0 + 512 - 40] = 0
    return (0, 0, 1932, 2576)
def cat0(im): return (0, 0, 1512, 2016)                                      # 수업 전, 깨어 있는 고양이(IMG_9369)
def cat(im): return (60, 690, 1054, 2015)                                    # 잠든 고양이(IMG_9373): 얼굴이 자막 위로 오게 가까이
def mirror(im):                                                              # 형이 보낸 그대로(이어폰은 retouch/unwire.py로 지운 사진). 벽 설비 상자의 아주 작은 영어·번호 줄만 지움(샤오홍슈가 영어+숫자를 아이디로 오해하지 않게)
    m = poly(im.shape, [(1270, 1386), (1380, 1383), (1381, 1422), (1271, 1424)], [(1304, 1501), (1350, 1500), (1350, 1517), (1304, 1518)]); im[:] = np.where(m[..., None] > 0, cv2.inpaint(im.round().astype(np.uint8), m * 255, 5, cv2.INPAINT_TELEA).astype(np.float32) + np.random.default_rng(1).normal(0, 1, im.shape[:2])[..., None], im); return (0, 0, 1926, 2570)
for n, f in dict(mirror=mirror, book=book, snack=snack, doll=doll, mall=mall, scarf=scarf, cat0=cat0, cat=cat).items():
    if ONLY and n not in ONLY: continue
    a = np.asarray(Image.open(f'{D}/{n}.png').convert('RGB')).astype(np.float32); im = a.copy(); print(n); b = f(im); d = np.abs(im - a).max(-1) > 6; print('   바뀐 점 비율', (d.mean() * 100).round(2), '%')
    g = Image.fromarray(im.round().astype(np.uint8)).crop(b); g.resize((1080, 1440), Image.LANCZOS).save(f'{OUT}/b_{n}.jpg', quality=96, subsampling=0)
    Image.fromarray(a.astype(np.uint8)).crop(b).resize((1080, 1440), Image.LANCZOS).save(f'{OUT}/o_{n}.jpg', quality=92)
