"""화면 속 간판 영어 글자(흰 불빛)를 장면마다 따라가며 지우기: python3 -I sign.py <영상.mov> <out.mov> <기준 장면 번호> <x0,y0,x1,y1> [글자 칸을 통째로 덮을 장면 67-73]
(1/1 샤오홍슈가 간판 「Anne」 + 숫자 자막 「1」을 위챗 아이디로 오해해서 제한 → 글자 모양을 따라가 주변 나무판 색으로 채움)"""
import sys, subprocess as sp, cv2, numpy as np
V, OUT, N0, BOX = sys.argv[1], sys.argv[2], int(sys.argv[3]), [int(x) for x in sys.argv[4].split(',')]
v = cv2.VideoCapture(V); F = []
while True:
    ok, im = v.read()
    if not ok: break
    F.append(im)
H, W = F[0].shape[:2]; x0, y0, x1, y1 = BOX; w, h = x1 - x0, y1 - y0
SOLID = range(*[int(x) + k for k, x in enumerate(sys.argv[5].split('-'))]) if len(sys.argv) > 5 else ()  # 조명이 확 바뀌어 글자 둘레에 색 자국이 남는 장면
def white(im):  # 흰 글자만 밝게 남는 그림(세 색 중 제일 어두운 값 - 주변 평균)
    m = im.min(2).astype(np.float32); return m - cv2.blur(m, (61, 61))
T = white(F[N0][y0 - 40:y1 + 40, x0 - 40:x1 + 40])[40:-40, 40:-40]; shape = (T > 45).astype(np.uint8)
def find(i, px, py, r):
    a, b = max(0, py - r - 40), max(0, px - r - 40); im = F[i][a:min(H, py + h + r + 40), b:min(W, px + w + r + 40)]
    s = white(im); s = cv2.copyMakeBorder(s, 0, 0, 0, max(0, w - s.shape[1] + 1), cv2.BORDER_CONSTANT, value=0)
    q = cv2.matchTemplate(s.clip(-20, 120), T.clip(-20, 120), cv2.TM_CCOEFF_NORMED); _, c, _, (mx, my) = cv2.minMaxLoc(q); return b + mx, a + my, c
P = {N0: (x0, y0, 1.0)}
for rng in (range(N0 + 1, len(F)), range(N0 - 1, -1, -1)):
    px, py = x0, y0
    for i in rng:
        nx, ny, c = find(i, px, py, 16)
        if c > .32: px, py = nx, ny
        P[i] = (px, py, c)
pos = np.array([P[i] for i in range(len(F))]); print('따라간 점수: 최소 %.2f 중간 %.2f' % (pos[:, 2].min(), np.median(pos[:, 2]))); print('약한 장면:', [i for i in range(len(F)) if pos[i, 2] < .45][:60])
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)); zone = cv2.dilate(cv2.copyMakeBorder(shape, 24, 24, 24, 24, cv2.BORDER_CONSTANT), k)
enc = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', V, '-map', '0:v', '-map', '1:a', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'copy', OUT], stdin=sp.PIPE)
rs = np.random.default_rng(1)
def raw(i):  # 그 장면에서 간판 글자인 자리(간판 칸 좌표). 조명이 바뀌는 순간 놓치지 않게 앞뒤 장면과 합쳐 씀
    px, py = int(pos[i, 0]) - 24, int(pos[i, 1]) - 24; zh, zw = zone.shape; o = np.zeros_like(zone); a, b, c, d = max(0, py), min(H, py + zh), max(0, px), min(W, px + zw)
    if b <= a or d <= c: return o
    A, B, C, D = max(0, a - 70), min(H, b + 70), max(0, c - 70), min(W, d + 70); mn = F0[i][A:B, C:D].astype(np.float32); z = np.zeros(mn.shape, np.uint8); z[a - A:b - A, c - C:d - C] = zone[a - py:b - py, c - px:d - px]
    out = (z == 0).astype(np.float32); loc = cv2.GaussianBlur(mn * out, (0, 0), 22) / (cv2.GaussianBlur(out, (0, 0), 22) + 1e-3); o[a - py:b - py, c - px:d - px] = ((mn > loc + 14) & (z > 0))[a - A:b - A, c - C:d - C]; return o
F0 = [im.min(2) for im in F]; R = [raw(i) for i in range(len(F))]; BLOB = cv2.dilate(cv2.morphologyEx(zone, cv2.MORPH_CLOSE, np.ones((45, 45), np.uint8)), np.ones((13, 13), np.uint8))
for i, im in enumerate(F):
    px, py = int(pos[i, 0]) - 24, int(pos[i, 1]) - 24; zh, zw = zone.shape; M = 70
    a, b, c, d = max(0, py - M), min(H, py + zh + M), max(0, px - M), min(W, px + zw + M)
    r = im[a:b, c:d].astype(np.float32); z = np.zeros((b - a, d - c), np.uint8)
    yy, xx = py - a, px - c; sh, sw = min(zh, b - a - yy), min(zw, d - c - xx)
    if sw > 0 and sh > 0: z[yy:yy + sh, xx:xx + sw] = zone[:sh, :sw]
    u = BLOB if i in SOLID else R[max(0, i - 1)] | R[i] | R[min(len(F) - 1, i + 1)]; m = np.zeros_like(z)
    if sw > 0 and sh > 0: m[yy:yy + sh, xx:xx + sw] = u[:sh, :sw]
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    kp = (1 - m).astype(np.float32)[..., None]; fl = 0; wt = 0
    for s, q in ((7, 1.0), (16, .15), (34, .02)):
        g = cv2.GaussianBlur(kp, (0, 0), s)[..., None]; fl = fl + q * cv2.GaussianBlur(r * kp, (0, 0), s); wt = wt + q * g
    fl = fl / (wt + 1e-4) + rs.normal(0, 1.6, r.shape[:2])[..., None]; al = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6)[..., None]
    im[a:b, c:d] = (r * (1 - al) + fl * al).round().clip(0, 255).astype(np.uint8); enc.stdin.write(im.tobytes())
enc.stdin.close(); enc.wait(); print('장면', len(F))
