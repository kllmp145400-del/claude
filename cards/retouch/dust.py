"""12/28 사용자 「크리스마스 사진은 원본으로, 코트의 흰 먼지만 지우고」: 코트 위 작은 흰 점만 둘레 색으로 메우고 나머지는 한 점도 안 바꿈.
python3 dust.py <원본 70223b97-image.jpg> <출력.png> [확인용 비교.jpg]   좌표는 1920x1280 원본 기준(이 사진 전용)"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]); H, W = im.shape[:2]; assert (W, H) == (1920, 1280)
coat = np.zeros((H, W), np.uint8)
cv2.fillPoly(coat, [np.array([(1494, 764), (1540, 752), (1562, 800), (1600, 790), (1640, 778), (1690, 700), (1725, 700), (1790, 715), (1850, 755), (1900, 850), (1905, 1000), (1895, 1279), (1440, 1279), (1405, 1222), (1395, 1190), (1440, 1140), (1460, 1125), (1430, 1075), (1385, 1085), (1350, 1140), (1325, 1130), (1316, 1050), (1322, 1000), (1390, 900), (1420, 810)], np.int32)], 1)
for x0, y0, x1, y1 in [(1562, 780, 1605, 830), (1530, 1255, 1565, 1280), (1672, 1262, 1700, 1280), (1395, 1060, 1475, 1200), (1335, 1085, 1385, 1190)]: coat[y0:y1, x0:x1] = 0   # 지퍼·단추·소매 끝은 그대로
coat = cv2.erode(coat, np.ones((5, 5), np.uint8))
L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 2.55
med = np.dstack([cv2.medianBlur(im[..., c], 13) for c in range(3)]); mL = cv2.cvtColor(med, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 2.55
seed = ((L - mL > 5.5) & (coat > 0)).astype(np.uint8); grow = ((L - mL > 2.2) & (coat > 0)).astype(np.uint8)
n, lb, st, cen = cv2.connectedComponentsWithStats(grow, connectivity=8); keep = np.zeros((H, W), np.uint8); pts = []
for i in range(1, n):
    if st[i, 4] < 90 and max(st[i, 2], st[i, 3]) < 16 and seed[lb == i].any(): keep[lb == i] = 1; pts.append((int(cen[i][0]), int(cen[i][1]), int(st[i, 4])))
cv2.circle(keep, (1388, 1212), 4, 1, -1); pts.append((1388, 1212, 49))     # 소매 끝에 붙은 한 점(손목 바로 위라 자동으로는 안 잡힘)
m = cv2.GaussianBlur(cv2.dilate(keep, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .8)[..., None].clip(0, 1); m[cv2.dilate(keep, np.ones((3, 3), np.uint8)) > 0] = 1
tex = im.astype(np.float32) - cv2.GaussianBlur(im.astype(np.float32), (0, 0), 3); tex = np.roll(tex, (9, 14), (0, 1)).clip(-3, 3)     # 옷감 결은 바로 옆에서 빌려 옴
out = (im * (1 - m) + (cv2.GaussianBlur(med.astype(np.float32), (0, 0), 1.2) + tex) * m).round().clip(0, 255).astype(np.uint8)
cv2.imwrite(sys.argv[2], out); d = np.abs(out.astype(int) - im).max(2) > 0
print('지운 점', len(pts), '· 바뀐 화소', int(d.sum()), f'({d.mean()*100:.2f}%)', '· 코트 밖에서 바뀐 화소', int((d & (cv2.dilate(coat, np.ones((7, 7), np.uint8)) == 0)).sum()), '(소매 끝 한 점)'); print(sorted(pts, key=lambda p: -p[2])[:40])
if len(sys.argv) > 3:
    f = lambda x: (((cv2.resize(x[700:1280, 1310:1910], None, fx=1.9, fy=1.9, interpolation=cv2.INTER_CUBIC) / 255.) ** .6) * 255).astype(np.uint8); cv2.imwrite(sys.argv[3], np.hstack([f(im), f(out)]), [1, 93])
