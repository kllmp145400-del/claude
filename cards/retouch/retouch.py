"""형 사진 미세 보정(티 안 나게): 플래시로 뜬 피부 눌러 주기 · 어두운 곳 살리기 · 눈 충혈 · 옷 먼지 · 잔 노이즈.
얼굴형·이목구비는 건드리지 않음. 볼에 붙인 데일밴드(12/27 사용자 확인)는 지우지 않고 얼룩진 색만 깨끗한 베이지로. 사용: python3 retouch.py <원본 크롭.png> <2배 확대본.png> <출력.jpg> [비교.jpg]
좌표는 1080x1440 기준, 이 사진(2026 크리스마스) 전용이라 다른 사진엔 PATCH·EYE·SKIN만 바꿔 쓰기."""
import sys, cv2, numpy as np
src, sr, dst = sys.argv[1:4]; W, H = 1080, 1440
PATCH = [(668, 866), (692, 868), (736, 872), (766, 877), (766, 898), (728, 909), (700, 911), (688, 903), (674, 884)]
SKIN = [(598, 800), (640, 790), (700, 800), (790, 810), (860, 820), (900, 850), (895, 930), (885, 1000), (850, 1050), (770, 1075), (715, 1040), (690, 1015), (640, 1005), (620, 960), (598, 900)]
EYE = (694, 826, 22, 13); UNDER = (720, 852, 40, 15)

f = lambda p: cv2.imread(p).astype(np.float32) / 255
base = cv2.resize(f(src), (W, H), interpolation=cv2.INTER_LANCZOS4).clip(0, 1)
crisp = cv2.resize(f(sr), (W, H), interpolation=cv2.INTER_AREA).clip(0, 1)
blur = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)
def poly(p, feather):
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.array(p, np.int32)], 1.0); return blur(m, feather)
def oval(c, feather):
    m = np.zeros((H, W), np.float32); cv2.ellipse(m, (c[0], c[1]), (c[2], c[3]), 0, 0, 360, 1.0, -1); return blur(m, feather)
def guided(I, p, r, eps):                                     # 밝기 경계는 지키면서 색 얼룩(JPEG 네모)만 폄
    b = lambda x: cv2.boxFilter(x, -1, (2*r+1, 2*r+1))
    mi, mp = b(I), b(p); a = (b(I*p) - mi*mp) / (b(I*I) - mi*mi + eps); return b(a)*I + b(mp - a*mi)

skin_poly = poly(SKIN, 6)
k = (.78 - .12*skin_poly)[..., None]; lab = cv2.cvtColor(base*(1-k) + crisp*k, cv2.COLOR_BGR2LAB)
L, a, b = [lab[..., i].copy() for i in range(3)]
for r in (3, 5): a, b = guided(L, a, r, 14.), guided(L, b, r, 14.)

# 1) 데일밴드: 그대로 둠. 압축 때문에 초록·노랑으로 얼룩진 색만 고르게
w = poly(PATCH, 1.6); a = a*(1-w) + (.25*a + .75*7.5)*w; b = b*(1-w) + (.25*b + .75*18.5)*w; L += w*(87.3 - blur(L, 4))*.75

# 2) 눈 충혈·눈 밑 붉은 기: 색만 살짝 빼기(모양 그대로)
e = oval(EYE, 5); iris = e*((62 - L)/18).clip(0, 1); a -= e*np.maximum(a - 9, 0)*.5; b -= iris*np.maximum(b - 7, 0)*.6; L -= iris*np.maximum(L - 26, 0)*.3; u = oval(UNDER, 11); a -= u*np.maximum(a - 12, 0)*.45; L += u*np.maximum(86 - L, 0)*.18*(L > 66)

# 3) 플래시로 하얗게 뜬 피부: 밝은 곳만 눌러 결을 살리고 혈색 조금
s = skin_poly*((L - 62)/12).clip(0, 1); L -= s*np.maximum(L - 80, 0)*.2; a += s*1.1; b += s*.7
lo = blur(a, 9); a -= s*(a - lo)*.12; lo = blur(b, 9); b -= s*(b - lo)*.2

# 4) 코트 먼지
dark = np.zeros((H, W), np.uint8); cv2.fillPoly(dark, [np.array([(430, 1300), (520, 1110), (650, 1010), (760, 1090), (870, 1030), (1080, 940), (1080, 1440), (400, 1440)], np.int32)], 1)
cv2.rectangle(dark, (715, 1020), (815, 1150), 0, -1)
med = cv2.medianBlur((L.clip(0, 100)*2.55).astype(np.uint8), 11).astype(np.float32)/2.55
sp = ((L - med > 7) & (dark > 0) & (med < 34)).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(sp, np.ones((3, 3), np.uint8)))
keep = np.zeros_like(sp); cnt = 0
for i in range(1, n):
    if st[i, 4] < 130: keep[lb == i] = 1; cnt += 1
kw = blur(cv2.dilate(keep, np.ones((3, 3), np.uint8)).astype(np.float32), 1.0); L = L*(1-kw) + med*kw; print('먼지', cnt)

# 5) 전체: 어두운 곳 살짝 올리고 중간 대비, 따뜻한 불빛은 조금 더 따뜻하게
sh = np.exp(-((L - 16)/13)**2); L += 1.1*sh; loc = blur(L, 18); L += (L - loc)*.07*(1 - skin_poly)
L = L + 3.8*np.sin((L/100 - .5)*np.pi*2)*.5*(1 - .7*skin_poly)
warm = ((L - 45)/35).clip(0, 1)*(1 - skin_poly); b += warm*1.2; a *= 1.03; b *= 1.03
L += (L - blur(L, 1.1))*(.32 - .14*skin_poly)

# 6) 확대 티를 없애는 잔 입자
g = blur(np.random.default_rng(7).normal(0, 1, (H, W)).astype(np.float32), .75); L += g/g.std()*(.55 + .25*(1 - L/100).clip(0, 1))
out = cv2.cvtColor(np.dstack([L.clip(0, 100), a, b]).astype(np.float32), cv2.COLOR_LAB2BGR).clip(0, 1); o8 = (out*255 + .5).astype(np.uint8)
cv2.imwrite(dst, o8, [cv2.IMWRITE_JPEG_QUALITY, 97, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, 0x111111])
if len(sys.argv) > 4: cv2.imwrite(sys.argv[4], np.hstack([(base*255).astype(np.uint8), o8]))
