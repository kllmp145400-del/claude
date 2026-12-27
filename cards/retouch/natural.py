"""티 안 나는 얼굴 보정(12/27 사용자 「크기 말고 얼굴 보정」): 원본 크기 그대로(1185x1280), 확대·선명화 없음. 얼굴 모양은 안 바꾸고 색·그늘·결만.
하는 일: 볼 밴드 안 보이게 · 피부 톤 고르게 · 눈 밑과 코 밑 그늘 · 웃음 주름 1/3 · 눈 충혈 · 앞머리 보라 기운 · 고운 피부결 · 코트 먼지 · 등불과 구석. 턱의 점은 남김.
좌표는 2026 크리스마스 사진 전용. 다른 사진은 확대 격자로 자리를 다시 잡고 SKIN·PATCH·HAIR와 3-2)의 좌표를 바꾸기.
원본 크롭: convert 원본.jpg -crop 1185x1280+735+0 +repage src.png → 2배 확대본은 sr2x.py(압축 얼룩 줄이는 데만 조금 섞음)
사용: python3 natural.py <원본 크롭.png> <2배 확대본.png> <출력.png> [밴드 0.78] [얼굴 세기 1]"""
import sys, cv2, numpy as np
f = lambda p: cv2.imread(p).astype(np.float32)/255
src = f(sys.argv[1]); H, W = src.shape[:2]; clean = cv2.resize(f(sys.argv[2]), (W, H), interpolation=cv2.INTER_AREA).clip(0, 1)
blur = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)
def mask(p, s, k=1., dx=0., dy=0.):
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(np.round(np.float32(p)*k + (dx, dy)))], 1.); return blur(m, s) if s else m
o = lambda p, s: mask(p, s, 1/1.35, 290, 5)          # 옛 3:4 좌표 → 지금 좌표
v = lambda p, s: mask(p, s, W/1100)                   # 미리보기(1100px) 좌표
box = lambda x0, y0, x1, y1, s=5: v([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], s)
SKIN = [(598, 800), (640, 790), (700, 800), (790, 810), (860, 820), (900, 850), (895, 930), (885, 1000), (850, 1050), (770, 1075), (715, 1040), (690, 1015), (640, 1005), (620, 960), (598, 900)]
PATCH = [(662, 860), (692, 862), (736, 866), (776, 872), (778, 904), (730, 916), (700, 918), (684, 910), (668, 888)]
HAIR = [(705, 480), (740, 446), (830, 440), (915, 470), (945, 530), (930, 600), (890, 640), (885, 585), (840, 575), (825, 605), (800, 570), (715, 568), (700, 520)]
skin = o(SKIN, 4); hair = v(HAIR, 4)
# 0) 압축 얼룩만 줄이기: 배경은 절반, 얼굴·머리는 조금만 섞음
k = (.55 - .2*skin - .25*hair).clip(.2, .6)[..., None]
L, a, b = [x.copy() for x in cv2.split(cv2.cvtColor(src*(1 - k) + clean*k, cv2.COLOR_BGR2LAB))]
def guided(I, p, r, e):
    m = lambda x: cv2.boxFilter(x, -1, (2*r + 1,)*2); mi, mp = m(I), m(p); q = (m(I*p) - mi*mp)/(m(I*I) - mi*mi + e); return m(q)*I + m(mp - q*mi)
a, b = guided(L, a, 3, 6.), guided(L, b, 3, 6.)
# 1) 밴드: 노란 초록빛을 둘레 피부색에 가깝게
hard = o(PATCH, 0) > .5; ys, xs = np.where(hard); y0, y1, x0, x1 = ys.min() - 12, ys.max() + 13, xs.min() - 12, xs.max() + 13
def fill(c):                                           # 둘레 피부에서 부드럽게 이어 붙인 목표값
    t = blur(c, 2.)[y0:y1, x0:x1].copy(); m = hard[y0:y1, x0:x1]; t[m] = t[~m].mean()
    for _ in range(1500):
        n = (np.roll(t, 1, 0) + np.roll(t, -1, 0) + np.roll(t, 1, 1) + np.roll(t, -1, 1))/4; t[m] = n[m]
    r = c.copy(); r[y0:y1, x0:x1] = np.where(m, t, r[y0:y1, x0:x1]); return r
w = blur(hard.astype(np.float32), 2.)
S = float(sys.argv[4]) if len(sys.argv) > 4 else .78
a += w*S*(fill(a) - blur(a, 2.)); b += w*S*(fill(b) - blur(b, 2.)); L += w*S*.55*(fill(L) - blur(L, 2.5))
# 2) 눈 충혈만
e = np.zeros((H, W), np.float32); cv2.ellipse(e, (int(694/1.35 + 290), int(826/1.35 + 5)), (16, 9), 0, 0, 360, 1., -1); e = blur(e, 3); a -= e*np.maximum(a - 10, 0)*.45
# 3) 피부: 하얗게 뜬 곳만 살짝, 빛의 입체감은 그대로
hi = skin*((L - 84)/10).clip(0, 1); L -= hi*np.maximum(L - 86, 0)*.07; b += hi*.4
p = hair*((66 - L)/20).clip(0, 1); a -= p*np.maximum(a - 3, 0)*.55; b -= p*np.minimum(b, 0)*.6      # 앞머리 끝 보라 기운
# 3-2) 얼굴 보정(모양은 그대로, 색·그늘·결만). FS = 세기(1 = 기본)
FS = float(sys.argv[5]) if len(sys.argv) > 5 else 1.
q = lambda p, s: mask(p, s)                              # 지금 좌표(1185x1280)
def heal(p, s, k):                                       # 둘레 피부로 부드럽게 이어 붙이기
    global L, a, b
    h = q(p, 0) > .5; yy, xx = np.where(h); Y0, Y1, X0, X1 = yy.min() - 8, yy.max() + 9, xx.min() - 8, xx.max() + 9; m = h[Y0:Y1, X0:X1]; w = np.clip(blur(h.astype(np.float32), s), 0, 1)*k; r = []
    for c in (L, a, b):
        t = blur(c, 1.2)[Y0:Y1, X0:X1].copy(); t[m] = t[~m].mean()
        for _ in range(900): n = (np.roll(t, 1, 0) + np.roll(t, -1, 0) + np.roll(t, 1, 1) + np.roll(t, -1, 1))/4; t[m] = n[m]
        f = c.copy(); f[Y0:Y1, X0:X1] = np.where(m, t, c[Y0:Y1, X0:X1]); r.append(c*(1 - w) + f*w)
    L, a, b = r
heal([(785, 644), (808, 646), (812, 656), (806, 664), (797, 664), (788, 661)], 1.8, .92*min(FS, 1))          # 밴드 모서리
lips = q([(755, 686), (766, 682), (778, 684), (798, 690), (799, 696), (782, 700), (756, 701)], 1.2)
eye = q([(796, 613), (806, 611), (818, 616), (824, 622), (812, 625), (799, 624)], 1.5)
sk = (skin*(1 - lips)*(1 - eye)*((L - 48)/16).clip(0, 1)).clip(0, 1)
# 피부 톤: 붉은 곳·누런 곳만 고르게(명암은 그대로)
ev = sk*.5*FS; a += ev*(12.4 + (a - 12.4)*.2 - a); b += ev*(13.6 + (b - 13.6)*.25 - b); L += sk*np.exp(-((L - 80)/9)**2)*1.5*FS      # 생기 있게 조금 밝게
red = q([(764, 668), (786, 668), (794, 684), (780, 682), (766, 680)], 3)*(1 - lips); a -= red*np.maximum(a - 13, 0)*.6*FS
# 눈 밑 그늘: 절반만 밝게, 갈색빛 빼기
ue = q([(786, 622), (800, 627), (822, 626), (834, 632), (828, 642), (806, 646), (788, 644)], 4.5)*(1 - eye); L += ue*np.maximum(87 - blur(L, 4), 0)*.5*FS; a -= ue*np.maximum(a - 12.5, 0)*.5*FS; b -= ue*np.maximum(b - 14, 0)*.35*FS
# 웃음 주름: 1/3만 옅게
sm = q([(789, 660), (797, 660), (806, 694), (803, 712), (797, 706)], 2.5)*(1 - lips); L += sm*np.maximum(blur(L, 7) - L, 0)*.4*FS
ph = q([(762, 667), (786, 667), (796, 684), (782, 683), (768, 680)], 3)*(1 - lips); L += ph*np.maximum(84 - blur(L, 3), 0)*.3*FS        # 코 밑 그늘
# 눈: 흰자의 붉은 기 빼고 눈동자는 또렷하게
a -= eye*np.maximum(a - 6, 0)*.4*FS; b -= eye*np.maximum(b - 6, 0)*.5*FS; L += eye*(L - blur(L, 4))*.18*FS
# 결: 뭉갠 느낌이 안 나게 아주 고운 피부결
rg = np.random.default_rng(11); t1 = blur(rg.normal(0, 1, (H, W)).astype(np.float32), .8); t2 = blur(rg.normal(0, 1, (H, W)).astype(np.float32), 1.7); L += sk*(t1/t1.std()*.32 + t2/t2.std()*.14)*FS
# 4) 코트 먼지
coat = v([(560, 1000), (600, 800), (690, 700), (760, 740), (900, 640), (1030, 680), (1090, 800), (1090, 1188), (640, 1188)], 0); coat *= 1 - box(752, 700, 812, 775, 0)
med = cv2.medianBlur((L.clip(0, 100)*2.55).astype(np.uint8), 9).astype(np.float32)/2.55
sp = cv2.dilate(((L - med > 5) & (coat > 0) & (med < 34)).astype(np.uint8), np.ones((3, 3), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(sp)
keep = np.isin(lb, [i for i in range(1, n) if st[i, 4] < 80]).astype(np.float32); kw = blur(keep, .8).clip(0, 1); L = L*(1 - kw) + med*kw
# 5) 등불·구석: 밝은 점만 조금
lamp = v([(92, 858), (268, 866), (288, 1200), (36, 1200)], 4); g = blur(((L - 84)/16).clip(0, 1), 3); L -= lamp*np.maximum(L - 84, 0)*.25; b += lamp*g*14
for r, q, base in [((-20, 806, 56, 930), .6, 22), ((-20, 990, 24, 1030), .7, 20), ((-20, 1132, 40, 1200), .65, 22), ((296, 1168, 372, 1200), .65, 20), ((282, 1000, 298, 1046), .5, 22), ((1012, 640, 1038, 668), .7, 16), ((1058, 528, 1110, 650), .35, 24), ((1084, 890, 1110, 1010), .6, 16)]:
    m = box(*r)*(1 - lamp); L -= m*np.maximum(L - base, 0)*q; a -= m*a*.35*q; b -= m*b*.4*q
# 6) 전체: 가장자리 아주 조금, 필름 같은 고운 입자로 마무리
face = np.exp(-(((np.arange(W)*1100/W - 800)/380)**2)[None]/2 - (((np.arange(H)*1100/W - 640)/380)**2)[:, None]/2).astype(np.float32); L *= 1 - .07*(1 - face)
g = blur(np.random.default_rng(3).normal(0, 1, (H, W)).astype(np.float32), .6); L += g/g.std()*.42
out = cv2.cvtColor(cv2.merge([L.clip(0, 100), a, b]), cv2.COLOR_LAB2BGR).clip(0, 1); cv2.imwrite(sys.argv[3], (out*255 + .5).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 97, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, 0x111111])
