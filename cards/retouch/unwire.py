#!/usr/bin/env python3
"""거울 셀카에서 유선 이어폰만 지우기(1/2 사용자 「이어폰 좀 자연스럽게 지워줄래」). 얼굴·옷·손·배경은 그대로.
python3 -I unwire.py <받은 사진> <lama_fp32.onnx> <나갈 폴더>
옷 위의 줄 = 줄 한가운데를 찾아 따라가며 양옆 천으로 메움(LaMa만 쓰면 검은 천에 하얀 점이 생김) / 귀에 꽂힌 부분 = 옆 귀 살색 / 목 옆·오른쪽 가는 줄만 LaMa"""
import sys, cv2, numpy as np, onnxruntime as ort
from PIL import Image, ImageOps
SRC, MODEL, OUT = sys.argv[1:4]
im0 = Image.open(SRC); icc = im0.info.get('icc_profile'); im0 = ImageOps.exif_transpose(im0).convert('RGB'); A = np.asarray(im0).astype(np.float32); H, W = A.shape[:2]
Y = np.array([.299, .587, .114], np.float32); L = A @ Y; yy, xx = np.mgrid[:H, :W].astype(np.float32); R = A.copy()
z5 = lambda P: np.array([(798 + x / 5, 1365 + y / 5) for x, y in P]); z11 = lambda P: np.array([(848 + x / 11, 1448 + y / 11) for x, y in P])
LEFT = z5([(403,783),(408,860),(415,940),(435,1025),(455,1090),(490,1170),(525,1255),(540,1305),(543,1360),(548,1410),(558,1490),(567,1580),(575,1680),(568,1760),(540,1825),(500,1895),(470,1950),(458,2000),(465,2045),(495,2085),(540,2107),(590,2090),(630,2060),(655,2020),(670,2005),(720,2012),(800,2022),(860,2008),(900,1960),(916,1905),(900,1850),(865,1805),(820,1765),(765,1715),(730,1665),(705,1600),(690,1530),(670,1450),(645,1380),(620,1300),(608,1220),(600,1150),(588,1100),(584,1050),(587,1003)])
BRANCH = z5([(684,1157),(640,1190),(605,1222),(570,1255),(543,1300)])
RIGHT = z11([(1172,378),(1160,415),(1148,450),(1120,525),(1098,590),(1105,640),(1125,720),(1140,790),(1150,858)]); NECK = z11([(238,530),(268,610),(300,680),(318,740),(332,800),(338,860)])
def track(P, reach=5):                                                                   # 손으로 찍은 점 → 줄의 진짜 가운데
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; t = np.arange(0, d[-1], .5); q = np.stack([np.interp(t, d, P[:, k]) for k in (0, 1)], 1)
    for _ in range(2):
        g = np.gradient(cv2.blur(q.astype(np.float32), (1, 9), borderType=cv2.BORDER_REPLICATE).astype(np.float64), axis=0); n = np.stack([-g[:, 1], g[:, 0]], 1); n /= np.hypot(*n.T)[:, None] + 1e-6; s = np.arange(-reach, reach + .01, .25)
        v = cv2.remap(cv2.GaussianBlur(L, (0, 0), .7), (q[:, :1] + n[:, :1] * s).astype(np.float32), (q[:, 1:] + n[:, 1:] * s).astype(np.float32), cv2.INTER_LINEAR) - .6 * np.abs(s); o = s[v.argmax(1)]
        o = np.array([np.median(o[max(0, i - 6):i + 7]) for i in range(len(o))]); o = np.convolve(np.pad(o, 6, 'edge'), np.ones(13) / 13, 'valid'); q = q + n * o[:, None]
    return q, n
def near(q, n, rad):                                                                     # 줄에서 얼마나 떨어졌나(왼쪽 -, 오른쪽 +)
    x0, y0 = np.floor(q.min(0) - rad - 2).astype(int); x1, y1 = np.ceil(q.max(0) + rad + 2).astype(int); best = np.full((H, W), 99, np.float32); idx = np.zeros((H, W), int)
    gx, gy = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1)); D = (gx[..., None] - q[:, 0]) ** 2 + (gy[..., None] - q[:, 1]) ** 2; i = D.argmin(-1); best[y0:y1, x0:x1] = np.sqrt(D.min(-1)); idx[y0:y1, x0:x1] = i; return best, idx
# 1) 귀에 꽂힌 하얀 부분 → 옆 귀 살색(같은 높이 오른쪽 두 칸)
bud = np.zeros((H, W), np.uint8); cv2.fillPoly(bud, [np.round(np.array([(860.6,1466.6),(864.6,1466.6),(865.4,1472),(866,1478),(866.4,1484.4),(863.8,1484.4),(862.3,1480),(861,1474)]) * 16).astype(np.int32)], 1, cv2.LINE_8, 4)
for y in range(1466, 1486):
    skin = np.median(A[y-2:y+3, 866:869].reshape(-1, 3), 0); xs = np.where(bud[y])[0]
    for x in xs:
        if L[y, x] > skin @ Y: k = (x - 859.5) / 7; R[y, x] = skin * (.90 + .10 * min(1, max(0, k))) + (A[y, x + 6] - cv2.GaussianBlur(A[y-4:y+5, x+2:x+11], (0, 0), 1.5)[4, 4]) * .6
# 2) 귀 밑 턱선의 가는 하얀 줄 → 천장보다 밝은 것만 천장 밝기로
for y in range(1484, 1496):
    ceil = np.median(A[y-3:y+4, 851:858].reshape(-1, 3), 0)
    for x in range(861, 872):
        if L[y, x] > ceil @ Y: R[y, x] = ceil + (A[y, x - 9] - ceil) * .5
# 3) 목 옆·오른쪽 가는 줄 → LaMa(두 배로 키워서)
def line(P, t): q = np.zeros((H, W), np.uint8); cv2.polylines(q, [np.round(P * 16).astype(np.int32)], False, 1, t, cv2.LINE_8, 4); return q
hat = L - cv2.medianBlur(L.round().astype(np.uint8), 15).astype(np.float32); qn, nn = track(NECK, 3); dn, _ = near(qn, nn, 7)
neck = cv2.dilate(((dn < 3.2) & (hat > 11)).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) | (dn < 2.2); m3 = (((neck > 0) & (yy >= 1496) & (yy < 1523)) | (line(RIGHT, 3) > 0)).astype(np.uint8)
ql, nl = track(LEFT); dl, il = near(ql, nl, 12); qb, nb = track(BRANCH, 4); db, ib = near(qb, nb, 12); joint = (yy > 1625) & (yy < 1650)
pr = [np.median(L[(dl >= k) & (dl < k + 1) & (yy > 1660)]).round(1) for k in range(10)]; print('줄 가운데에서 0~9점 떨어진 곳 밝기', pr)
m = (((dl < np.where(joint, 5.4, 4.7)) | (db < 3.6)) & (yy >= 1521)).astype(np.uint8)
skin = cv2.morphologyEx(((A[..., 0] - A[..., 2] > 16) & (L > 42)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); m[(skin > 0) & (yy > 1523) & (yy < 1600)] = 0   # 손은 건드리지 않기
s = ort.InferenceSession(MODEL, providers=['CPUExecutionProvider']); ia, ik = [i.name for i in s.get_inputs()]; fx, fy, N = 790, 1400, 256; mm = (m3 | m)[fy:fy+N, fx:fx+N]
ci = cv2.resize(R[fy:fy+N, fx:fx+N], (512, 512), interpolation=cv2.INTER_CUBIC).clip(0, 255); mi = cv2.resize(mm, (512, 512), interpolation=cv2.INTER_NEAREST)
o = s.run(None, {ia: (ci / 255).transpose(2, 0, 1)[None].astype(np.float32), ik: mi[None, None].astype(np.float32)})[0][0].transpose(1, 2, 0); o = cv2.resize(o * 255 if o.max() < 2 else o, (N, N), interpolation=cv2.INTER_AREA)
w3 = m3[fy:fy+N, fx:fx+N].astype(np.float32); w3 = np.maximum(cv2.GaussianBlur(w3, (0, 0), .6), w3)[..., None]; R[fy:fy+N, fx:fx+N] = R[fy:fy+N, fx:fx+N] * (1 - w3) + o * w3
# 4) 옷 위의 줄 → 양옆 천 색으로 메우고, 바로 옆 천의 결을 뒤집어 얹기
ok = (cv2.dilate(m, np.ones((3, 3), np.uint8)) == 0) & (R @ Y < 60) & (R[..., 0] - R[..., 2] < 9); G = lambda q, sg: cv2.GaussianBlur(q, (0, 0), sg); okf = ok.astype(np.float32)
base = sum(k * G(R * okf[..., None], sg) / (G(okf, sg)[..., None] + 1e-4) for k, sg in ((.5, 2.2), (.5, 4.)))
hp = (R - G(R, 1.6)).clip(-6, 6); mx, my = xx.copy(), yy.copy()
for D, I, q, n, hw in ((dl, il, ql, nl, 4.9), (db, ib, qb, nb, 3.8)):
    a = (D < 6.4); p = q[I[a]]; nv = n[I[a]]; sd = (xx[a] - p[:, 0]) * nv[:, 0] + (yy[a] - p[:, 1]) * nv[:, 1]; sg = np.where(sd >= 0, 1, -1); far = 2 * hw + 3 - np.abs(sd); mx[a] = p[:, 0] + nv[:, 0] * sg * far; my[a] = p[:, 1] + nv[:, 1] * sg * far
tex = cv2.remap(hp, mx, my, cv2.INTER_LINEAR); okt = cv2.remap(okf, mx, my, cv2.INTER_LINEAR)[..., None]
wm = np.maximum(G(m.astype(np.float32), .7), m)[..., None] * (skin == 0)[..., None]; R = (R * (1 - wm) + (base + tex * okt * 1.25) * wm).clip(0, 255)
h2 = lambda q: q - G(q, 1.2); gr = h2(R @ Y); box = (xx > 850) & (xx < 990) & (yy > 1580) & (yy < 1800); cl = box & (cv2.dilate(m, np.ones((9, 9), np.uint8)) == 0) & (R @ Y < 60); print('천 입자(가운데 값): 메운 곳', np.median(np.abs(gr[(m > 0) & box])).round(2), '옆 천', np.median(np.abs(gr[cl])).round(2), '| 밝은 점(>8) 비율', (gr[(m > 0) & box] > 8).mean().round(4), (gr[cl] > 8).mean().round(4))
Image.fromarray(R.round().astype(np.uint8)).save(OUT + '/이어폰_지움.jpg', quality=97, subsampling=0, **({'icc_profile': icc} if icc else {}))
d = np.abs(R - A).max(-1) > 3; print('바뀐 자리 가로', *np.where(d.any(0))[0][[0, -1]], '세로', *np.where(d.any(1))[0][[0, -1]], '| 바뀐 점', int(d.sum()), '/', H * W, '| 크기', W, H)
def pair(b, k, f):
    q = [Image.fromarray(v.round().astype(np.uint8)).crop(b) for v in (A, R)]; q = [v.resize((v.width * k, v.height * k), Image.LANCZOS) for v in q]; S = Image.new('RGB', (q[0].width * 2 + 12, q[0].height), 'white'); S.paste(q[0], (0, 0)); S.paste(q[1], (q[0].width + 12, 0)); S.save(OUT + '/' + f, quality=92)
pair((798, 1365, 1056, 1829), 4, 'cmp_all.jpg'); pair((848, 1448, 990, 1570), 7, 'cmp_face.jpg')
lift = lambda v: (np.clip(v / 255 * 3.2, 0, 1) ** .8) * 255   # 어두운 천을 밝게 올려 흔적 찾기
A, R = lift(A), lift(R); pair((868, 1555, 1000, 1800), 7, 'cmp_lift.jpg'); pair((860, 1505, 930, 1580), 12, 'cmp_lift2.jpg')
