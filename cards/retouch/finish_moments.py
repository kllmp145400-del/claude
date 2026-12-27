"""모멘츠용 마무리(1600x1728 전용): 하얗게 날아간 등불을 따뜻하게, 눈길 뺏는 구석의 흰 물건만 어둡게, 가장자리는 아주 조금 어둡게. 얼굴은 건드리지 않음.
사용: python3 finish.py <넓은 보정본.png> <출력.jpg>"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]).astype(np.float32)/255; H, W = im.shape[:2]; K = W/1100
L, a, b = [x.copy() for x in cv2.split(cv2.cvtColor(im, cv2.COLOR_BGR2LAB))]
blur = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)
def poly(p, f):
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(np.float32(p)*K)], 1.); return blur(m, f)
box = lambda x0, y0, x1, y1, f=7: poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f)
face = np.exp(-(((np.arange(W)/K - 800)/330)**2)[None]/2 - (((np.arange(H)/K - 640)/330)**2)[:, None]/2).astype(np.float32)
# 1) 등불: 흰 빛만 눌러 노란 불빛으로
lamp = poly([(92, 858), (268, 866), (288, 1200), (36, 1200)], 5); hi = blur(((L - 80)/20).clip(0, 1), 3)
L -= lamp*np.maximum(L - 80, 0)*.32; b += lamp*hi*21; a -= lamp*hi*1.5; m = box(362, 1036, 444, 1164); L -= m*np.maximum(L - 68, 0)*.4
# 2) 구석의 흰 물건: 밝은 점만 주변 어둠 쪽으로
for r, k, base in [((-20, 806, 56, 930), .72, 20), ((-20, 990, 24, 1030), .8, 18), ((-20, 1132, 40, 1200), .75, 20), ((296, 1168, 372, 1200), .75, 18),
                   ((282, 1000, 298, 1046), .6, 20), ((1012, 640, 1038, 668), .8, 14), ((1058, 528, 1110, 650), .5, 20), ((1084, 890, 1110, 1010), .7, 14)]:
    m = box(*r)*(1 - lamp); L -= m*np.maximum(L - base, 0)*k; a -= m*a*.4*k; b -= m*b*.5*k
# 3) 왼쪽 위 책장: 너무 밝은 책등만 조금
m = box(-20, 40, 392, 190, 14); L -= m*np.maximum(L - 66, 0)*.3
# 4) 머리카락의 흰 점과 이마 경계의 보라 기운
hair = poly([(705, 480), (740, 446), (830, 440), (915, 470), (945, 530), (930, 600), (890, 640), (885, 585), (840, 575), (825, 605), (800, 570), (715, 568), (700, 520)], 4)
L -= hair*np.maximum(L - blur(L, 3) - 7, 0)*.5; p = hair*((62 - L)/20).clip(0, 1); a -= p*np.maximum(a - 2, 0)*.6; b -= p*np.minimum(b + 2, 0)*.6
# 5) 가장자리만 아주 조금 어둡게 → 얼굴로 눈이 가게
L *= 1 - .13*(1 - face)*(1 - .5*lamp)
o = cv2.cvtColor(cv2.merge([L.clip(0, 100), a, b]), cv2.COLOR_LAB2BGR).clip(0, 1)
cv2.imwrite(sys.argv[2], (o*255 + .5).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 96, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, 0x111111])
