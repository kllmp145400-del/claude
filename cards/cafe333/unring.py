#!/usr/bin/env python3
"""지하철 거울 사진: 문에 붙은 ▶ 스티커만 바닥으로 메우기(12/30 사용자 「밑에 스티커 지워」). 사람과 자른 모양은 그대로.
python3 -I unring.py <받은 사진(IMG_9011)> <lama_fp32.onnx> <out.jpg 1080x1440> [비교.jpg]
LaMa(빈 곳 메우기 모델, huggingface Carve/LaMa-ONNX)로 큰 원본에서 메운 뒤 옆 바닥과 같은 결을 얹고 줄임"""
import sys, io, cv2, numpy as np, onnxruntime as ort
from PIL import Image, ImageOps, ImageCms
im = Image.open(sys.argv[1]); icc = im.info.get('icc_profile'); im = ImageOps.exif_transpose(im).convert('RGB')
if icc: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile('sRGB'), outputMode='RGB')
im = np.asarray(im).astype(np.float32); H, W = im.shape[:2]; X0, Y0, N = 452, 1762, 512                                   # 스티커(가로 570~846, 세로 1876~2161)를 가운데 둔 512칸, 줄이지 않고 그대로
c = im[Y0:Y0 + N, X0:X0 + N].copy(); yy, xx = np.mgrid[:N, :N].astype(np.float32); g = c.mean(-1); cx, cy, r = 708 - X0, 2018 - Y0, 149
m = ((((xx - cx) ** 2 + (yy - cy) ** 2) < r * r) & (g > 168)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m)
m = np.isin(l, [i for i in range(1, n) if st[i, 4] > 3000]).astype(np.uint8); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
m[1942 - Y0:1998 - Y0, 566 - X0:660 - X0] = 1                                                                            # 스티커에 잘려 보이던 파란 표지(59-)도 같이
s = ort.InferenceSession(sys.argv[2], providers=['CPUExecutionProvider']); a, k = [i.name for i in s.get_inputs()]
o = s.run(None, {a: (c / 255).transpose(2, 0, 1)[None].astype(np.float32), k: m[None, None].astype(np.float32)})[0][0].transpose(1, 2, 0); o = o * 255 if o.max() < 2 else o
hp = lambda q: q - cv2.GaussianBlur(q, (0, 0), 2.); far = cv2.dilate(m, np.ones((9, 9), np.uint8)) == 0; floor = far & (xx < 330) & (yy > 150) & (g < 150) & (g > 60)
sd_o, sd_c = hp(o.mean(-1))[m > 0].std(), hp(g)[floor].std(); print('바닥 결 세기: 메운 곳', sd_o.round(2), '옆 바닥', sd_c.round(2))
T = hp(c[330:460, 10:140].mean(-1)); z = np.abs(np.fft.fft2(T)); rn = np.random.default_rng(3); t = np.real(np.fft.ifft2(z * np.exp(1j * np.angle(np.fft.fft2(rn.normal(size=T.shape)))))); t = np.tile(t, (4, 4))[:N, :N]; t *= np.sqrt(max(sd_c ** 2 - sd_o ** 2, 0)) / t.std()
w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6)[..., None]; w = np.where(cv2.dilate(m, np.ones((3, 3), np.uint8))[..., None] > 0, np.maximum(w, m[..., None]), 0)
f = (c * (1 - w) + (o + t[..., None]) * w).clip(0, 255); full = im.copy(); full[Y0:Y0 + N, X0:X0 + N] = f
out = Image.fromarray(full.round().astype(np.uint8)).resize((1080, 1440), Image.LANCZOS); out.save(sys.argv[3], quality=97, subsampling=0)
d = np.abs(full - im).max(-1) > 3; print('바뀐 자리(원본 크기): 가로', *np.where(d.any(0))[0][[0, -1]], '세로', *np.where(d.any(1))[0][[0, -1]], '| 사진 크기', W, H)
if len(sys.argv) > 4: Image.fromarray(np.hstack([cv2.resize(q.round().astype(np.uint8), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC) for q in (c, f)])).save(sys.argv[4], quality=93)
