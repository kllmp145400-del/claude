"""눈 오는 트리 앞 사진(1932x2576, 12/29) 얼굴 보정: 얼굴 모양은 안 밀고, 화장 쉐딩처럼 빛과 그늘만으로 갸름해 보이게.
하는 일: 볼 밴드 지우기 · 피부 톤 고르게 · 누런 치아 · 콧방울 붉은 기 · 턱선 아래(목) 그늘 · 볼 뒤쪽 그늘 · 앞쪽 볼과 턱 조금 밝게. 점은 남김.
얼굴 상자(X0~Y1) 밖의 픽셀은 하나도 안 건드리고, 색 프로필(아이폰 P3)도 그대로 저장.
좌표는 이 사진 전용. 다른 사진은 확대 격자로 JAW(턱선)·BAND·MOUTH·FACE를 다시 잡기.
사용: python3 -I snow_face.py <원본.jpg> <출력.jpg|png> [턱선 그늘 1.25] [피부 1] [광대 아래 그늘 1.6]   (기본값 = 12/29에 고른 세기)"""
import sys, cv2, numpy as np
from PIL import Image
S = float(sys.argv[3]) if len(sys.argv) > 3 else 1.25
K = float(sys.argv[4]) if len(sys.argv) > 4 else 1.
C = float(sys.argv[5]) if len(sys.argv) > 5 else 1.6
im = Image.open(sys.argv[1]); A = np.asarray(im.convert('RGB')).copy(); X0, Y0, X1, Y1 = 1170, 920, 1380, 1140
H, W = Y1 - Y0, X1 - X0; src = A[Y0:Y1, X0:X1].astype(np.float32)/255
L, a, b = [x.copy() for x in cv2.split(cv2.cvtColor(src, cv2.COLOR_RGB2LAB))]
blur = lambda x, s: cv2.GaussianBlur(x, (0, 0), s) if s else x
step = lambda x, lo, hi: (lambda t: t*t*(3 - 2*t))(((x - lo)/(hi - lo)).clip(0, 1))
def poly(p, s=0):
    m = np.zeros((H*4, W*4), np.uint8); cv2.fillPoly(m, [np.int32(np.round((np.float32(p) - (X0, Y0))*4))], 255)
    return blur(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)/255, s)
yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(np.float32)
FACE = [(1205, 950), (1215, 938), (1235, 945), (1262, 958), (1300, 960), (1304, 990), (1309, 1010), (1314, 1028), (1335, 1031), (1353, 1030), (1352, 1047), (1300, 1091), (1268, 1115), (1255, 1102), (1238, 1095), (1212, 1091), (1204, 1076), (1209, 1055), (1205, 1035), (1195, 1012), (1197, 995), (1204, 978)]
BAND = [(1230.5, 984), (1236, 982.5), (1250, 982.5), (1264, 983), (1277, 986), (1289, 986.5), (1292, 997), (1286, 1003), (1279, 1009), (1268, 1011), (1256, 1010.5), (1246, 1010), (1239, 1010.5), (1233, 1008.5), (1230.5, 1003)]
MOUTH = [(1205, 1026), (1225, 1022), (1243, 1023), (1246, 1030), (1242, 1040), (1232, 1047), (1216, 1053), (1210, 1051)]
JAW = [(1317, 1022), (1314, 1031), (1309, 1042), (1301, 1053), (1290, 1063), (1275, 1071), (1258, 1077), (1240, 1082), (1224, 1086), (1210, 1090)]       # 실제 턱선(귀마개 아래 → 턱 끝)
face = poly(FACE, .8); mouth = poly(MOUTH, 1.5)
skin = face*step(L, 30, 42)*step(a, 5, 10)
# 1) 압축 때문에 네모나게 뭉친 색 얼룩 풀기(밝기는 그대로)
def guided(I, p, r, e):
    m = lambda x: cv2.boxFilter(x, -1, (2*r + 1,)*2); mi, mp = m(I), m(p); q = (m(I*p) - mi*mp)/(m(I*I) - mi*mi + e); return m(q)*I + m(mp - q*mi)
for r in (3, 5):
    a += skin*(1 - mouth)*(guided(L, a, r, 8.) - a)*.8; b += skin*(1 - mouth)*(guided(L, b, r, 8.) - b)*.8
# 2) 볼 밴드: 둘레 피부에서 부드럽게 이어 붙이고, 옆 피부와 같은 결을 얹기
hard = poly(BAND) > .5; w = blur(cv2.dilate(hard.astype(np.uint8), np.ones((3, 3))).astype(np.float32), 1.4)
def fill(c):
    t = blur(c, 1.); t[hard] = t[~hard & (w > .02)].mean()
    for _ in range(2500):
        n = (np.roll(t, 1, 0) + np.roll(t, -1, 0) + np.roll(t, 1, 1) + np.roll(t, -1, 1))/4; t[hard] = n[hard]
    return t
near = poly([(1248, 1013), (1285, 1012), (1285, 1032), (1252, 1032)]) > .5
hf = (L - blur(L, 1.2))[near].std(); rg = np.random.default_rng(7); g = blur(rg.normal(0, 1, (H, W)).astype(np.float32), .75); g /= g.std()
L, a, b = L*(1 - w) + (fill(L) + g*max(hf, .25))*w, a*(1 - w) + fill(a)*w, b*(1 - w) + fill(b)*w
ring = blur(skin*(1 - mouth)*(1 - w), 9); wide = lambda c: blur(c*skin*(1 - mouth)*(1 - w), 9)/np.maximum(ring, 1e-3)
a, b = a*(1 - w*.5) + wide(a)*w*.5, b*(1 - w*.5) + wide(b)*w*.5
# 3) 치아: 누런 기만 절반 빼기(새하얗게 X)
teeth = poly([(1209, 1035), (1220, 1032), (1238, 1030.5), (1239, 1038), (1230, 1042), (1216, 1047), (1211, 1045)], .8)*step(L, 48, 60)
b -= teeth*np.maximum(b - 11, 0)*.55*K; a -= teeth*np.maximum(a - 5, 0)*.35*K; L += teeth*2.5*K
# 4) 피부 톤: 누런 곳·붉은 곳만 고르게, 앞쪽(빛 받는 쪽)은 조금 밝게
sk = skin*(1 - mouth); ev = sk*.55*K
a += ev*(15 + (a - 15)*.3 - a); b += ev*(20 + (b - 20)*.35 - b); b -= sk*np.maximum(b - 23.5, 0)*.45*K      # 귀 앞·이마 끝에 남은 누런 기 한 번 더
tem = poly([(1258, 962), (1272, 956), (1290, 960), (1292, 974), (1278, 982), (1262, 978)], 4)*sk*K; a += tem*(15.5 - a)*.6; b += tem*np.minimum(22 - b, 0)*.7      # 관자놀이 누런 기
front = poly([(1200, 945), (1262, 950), (1266, 975), (1262, 1010), (1256, 1040), (1250, 1066), (1226, 1082), (1208, 1084), (1204, 1050), (1196, 1010)], 8)
L += sk*front*2.0*K*step(92 - L, 0, 12)
crease = poly([(1226, 1002), (1231, 1002), (1231, 1010), (1226, 1010)], 1.5); L += crease*sk*1.5*K
# 5) 쉐딩: 턱선 아래 목이 제일 어둡고, 옷깃 쪽으로 가며 옅어짐
pts = np.float32(JAW); near_d = np.full((H, W), 1e9, np.float32); side = np.zeros((H, W), np.float32)
for p, q in zip(pts[:-1], pts[1:]):
    v = q - p; t = (((xx - p[0])*v[0] + (yy - p[1])*v[1])/(v@v)).clip(0, 1); dx, dy = xx - p[0] - t*v[0], yy - p[1] - t*v[1]
    d = np.hypot(dx, dy); s = np.sign(v[0]*dy - v[1]*dx); u = d < near_d; near_d[u] = d[u]; side[u] = s[u]
sd = near_d*np.where(side < 0, 1, -1)                         # + = 턱선 아래(목), - = 볼 쪽
under = step(sd, -3.5, 5.)*(4.5 + 5.*np.exp(-np.maximum(sd, 0)/13))
ends = step(xx, 1212, 1236)                                   # 턱 끝에서는 자연스럽게 사라지게
cheek = poly([(1279, 972), (1300, 978), (1308, 1008), (1314, 1028), (1306, 1046), (1292, 1060), (1274, 1069), (1262, 1071), (1268, 1050), (1273, 1028), (1276, 1002)], 8)*(1 - step(sd, -3.5, 5.))
bone = np.exp(-((sd + 6)/3.2)**2)*step(xx, 1246, 1262)*(1 - step(xx, 1298, 1312))          # 턱뼈 위로 살짝 받는 빛
# 광대 아래: 귀마개에서 입꼬리 쪽으로 비스듬히, 넓고 옅게. 그 위 광대는 아주 조금 밝게
def band_line(p, q, wd):                                       # 선분 둘레의 넓은 붓 자국
    p, q = np.float32(p), np.float32(q); v = q - p; t = (((xx - p[0])*v[0] + (yy - p[1])*v[1])/(v@v)); d = np.hypot(xx - p[0] - t.clip(0, 1)*v[0], yy - p[1] - t.clip(0, 1)*v[1])
    return np.exp(-(d/wd)**2)*(1 - .75*step(t, .15, 1.05))
hollow = band_line((1306, 1012), (1262, 1036), 11)*(1 - mouth); up = band_line((1292, 982), (1246, 988), 9)
sh_c = skin*(hollow*4.0 - up*1.4)*C
sh = sh_c + skin*(under*ends + cheek*3.2 - bone*.9)*S
L -= sh; b -= skin*under*ends*.22*S; a += skin*under*ends*.05*S
out = cv2.cvtColor(cv2.merge([L.clip(0, 100), a, b]), cv2.COLOR_LAB2RGB).clip(0, 1)
m = blur(np.maximum(face, w), .6)[..., None]; out = src*(1 - m) + out*m
A[Y0:Y1, X0:X1] = (out*255 + .5).astype(np.uint8)
kw = dict(icc_profile=im.info.get('icc_profile'))
if sys.argv[2].lower().endswith('png'): Image.fromarray(A).save(sys.argv[2], **kw)
else: Image.fromarray(A).save(sys.argv[2], quality=97, subsampling=0, exif=im.getexif().tobytes(), **kw)
