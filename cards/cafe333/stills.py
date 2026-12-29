#!/usr/bin/env python3
"""눈 영상에서 사진 두 장 뽑기(3:4): 눈 오는 카페 문 앞 + 나무에 매달린 눈 기계.
python3 stills.py <작업폴더(build.py가 만든 snow.mp4·mach.mp4)> <출력폴더>
영상 한 장은 뭉개져 보여서, 앞뒤 장을 맞춰 겹쳐 깨끗하게 만들고 내리는 눈은 그 순간의 것을 그대로 얹음."""
import sys, cv2, numpy as np
D, O = sys.argv[1:3]
def frames(f, a, b):
    c = cv2.VideoCapture(f); L = []
    for i in range(b):
        ok, im = c.read()
        if not ok: break
        if i >= a: L.append(im)
    return L
def gray(im): return cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (0, 0), 1.3)
LUT = (((np.arange(256) / 255 - .5) * 1.11 + .505).clip(0, 1) * 255).round().astype(np.uint8)
def still(f, j, r, box, out, soft):                           # box = (왼쪽, 위, 너비) → 1080x1440
    L = frames(f, j - r, j + r + 1); cur = L[r]; x, y, w = box; k = 1080 / w; h = round(w * 4 / 3); g = gray(cur); st = []
    B = np.float32([[1 / k, 0, x], [0, 1 / k, y]])            # 나올 그림 → 지금 장
    for q, im in enumerate(L):
        if q == r: A = np.float32([[1, 0, 0], [0, 1, 0]])
        else:
            gq = gray(im); d, _ = cv2.phaseCorrelate(np.float32(g), np.float32(gq)); A = np.float32([[1, 0, d[0]], [0, 1, d[1]]])
            try: v, A = cv2.findTransformECC(g, gq, A, cv2.MOTION_AFFINE, (3, 60, 1e-5), None, 5)
            except cv2.error: continue
            if v < .8: continue
        M = np.vstack([A, [0, 0, 1]]) @ np.vstack([B, [0, 0, 1]])
        st.append(cv2.warpAffine(im, M[:2].astype(np.float32), (1080, 1440), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32))
        if q == r: c = st[-1]
    med = np.median(np.stack(st), 0); s = np.clip(((cv2.GaussianBlur((c - med).min(2), (0, 0), .8 * k)) - 10) / 24, 0, 1)[..., None]
    e = np.clip((np.abs(cv2.GaussianBlur((c - med).mean(2), (0, 0), 6)) - 5) / 8, 0, 1)[..., None]                                    # 앞뒤가 안 맞는 곳은 지금 장 그대로
    im = (med * (1 - e) + c * e) * (1 - s) + np.maximum(c, med) * s; print(out, '겹친 장', len(st), '확대', round(k, 2))
    im = im.clip(0, 255); b = cv2.GaussianBlur(im, (0, 0), 1.1 * k); im = LUT[(im + (im - b) * soft).clip(0, 255).astype(np.uint8)].astype(np.float32)
    im += (im - cv2.resize(cv2.GaussianBlur(cv2.resize(im, (270, 360), interpolation=cv2.INTER_AREA), (0, 0), 6), (1080, 1440))) * .18; im = im.clip(0, 255)
    m = im.mean(2, keepdims=True); im = m + (im - m) * 1.15; cv2.imwrite(f'{O}/{out}.jpg', im.round().clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 97])
    cv2.imwrite(f'{O}/{out}_raw.jpg', c.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
still(f'{D}/snow.mp4', int(sys.argv[3]) if len(sys.argv) > 3 else 103, 3, (0, 300, 1080), 'b_snow', .55)
still(f'{D}/mach.mp4', 34, 9, (40, 120, 760), 'b_mach', .7)
