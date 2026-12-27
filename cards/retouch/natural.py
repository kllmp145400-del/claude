"""티 안 나는 보정(12/27 사용자 「티 안 내고」): 원본 크기 그대로(1185x1280), 확대·선명화 없음. 얼굴의 빛과 그늘은 원본 그대로 두고 얼룩·먼지·충혈·밴드 색만.
원본 크롭: convert 원본.jpg -crop 1185x1280+735+0 +repage src.png(여자분·리본 없이 제일 넓은 자르기) → 2배 확대본은 sr2x.py(압축 얼룩 줄이는 데만 조금 섞음)
사용: python3 natural.py <원본 크롭.png> <2배 확대본.png> <출력.png>"""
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
# 1) 밴드: 지우지 않고, 노란 초록빛만 둘레 피부색에 가깝게
hard = o(PATCH, 0) > .5; ys, xs = np.where(hard); y0, y1, x0, x1 = ys.min() - 12, ys.max() + 13, xs.min() - 12, xs.max() + 13
def fill(c):                                           # 둘레 피부에서 부드럽게 이어 붙인 목표값
    t = blur(c, 2.)[y0:y1, x0:x1].copy(); m = hard[y0:y1, x0:x1]; t[m] = t[~m].mean()
    for _ in range(1500):
        n = (np.roll(t, 1, 0) + np.roll(t, -1, 0) + np.roll(t, 1, 1) + np.roll(t, -1, 1))/4; t[m] = n[m]
    r = c.copy(); r[y0:y1, x0:x1] = np.where(m, t, r[y0:y1, x0:x1]); return r
w = blur(hard.astype(np.float32), 2.)
S = float(sys.argv[4]) if len(sys.argv) > 4 else .72
a += w*S*(fill(a) - blur(a, 2.)); b += w*S*(fill(b) - blur(b, 2.)); L += w*S*.55*(fill(L) - blur(L, 2.5))
# 2) 눈 충혈만
e = np.zeros((H, W), np.float32); cv2.ellipse(e, (int(694/1.35 + 290), int(826/1.35 + 5)), (16, 9), 0, 0, 360, 1., -1); e = blur(e, 3); a -= e*np.maximum(a - 10, 0)*.45
# 3) 피부: 하얗게 뜬 곳만 살짝, 빛의 입체감은 그대로
hi = skin*((L - 84)/10).clip(0, 1); L -= hi*np.maximum(L - 86, 0)*.07; b += hi*.4
p = hair*((66 - L)/20).clip(0, 1); a -= p*np.maximum(a - 3, 0)*.55; b -= p*np.minimum(b, 0)*.6      # 앞머리 끝 보라 기운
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
