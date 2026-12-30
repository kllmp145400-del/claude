#!/usr/bin/env python3
"""더우인 점심용 짧은 눈 영상(12/30 사용자 「내가 한 바퀴 도는 영상만, 잘 나오는 부분만 넣을까?」): 한 바퀴(잘 나온 순간은 느리게, 뒷모습은 빠르게) → 트리 원본. 자막·보정·효과 없음
K4=.. python3 lunch.py <IMG_8790.mov> <rife49.onnx> <작업폴더> <out.mp4>
도는 장면 = 74번 원본 543~613번(1초 60장). 시작은 옆얼굴, 끝은 정면으로 넓어지기 직전. 트리 영상은 HDR이라 일반 밝기로 바꾸는 것만 함(안 하면 색이 빠져 보임)"""
import sys, os, subprocess as sp, numpy as np, cv2
W, H = 1080, 1920; TREE, RIFE, D, OUT = sys.argv[1:5]; K = os.environ['K4'] + '/f74/'; os.makedirs(D, exist_ok=True)
SPIN = list(range(543, 567)) + list(range(568, 593, 2)) + list(range(593, 614)); N = 186      # 트리 0~6.2초(눈 기계가 처음과 끝에 왼쪽 위로 보임)
TM = "zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl={},format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=.3:desat=0,zscale=t=bt709:m=bt709:r=tv".format(os.environ.get('NPL', '360'))


def spin(i):
    if not os.path.exists(f'{K}{i:04d}.jpg'):                # 조각과 조각 사이에 빠진 한 장은 앞뒤 장면으로 채움
        fn = f'{D}/{i}.jpg'
        if not os.path.exists(fn):
            for j in (i - 1, i + 1): cv2.imwrite(f'{D}/{j}.jpg', cv2.resize(cv2.imread(f'{K}{j:04d}.jpg'), (W, H), interpolation=cv2.INTER_AREA), [1, 98])
            import remake; remake.rife((RIFE, [(fn, f'{D}/{i - 1}.jpg', f'{D}/{i + 1}.jpg', .5)]))
        return cv2.imread(fn)
    return cv2.resize(cv2.imread(f'{K}{i:04d}.jpg'), (W, H), interpolation=cv2.INTER_AREA)


L = (len(SPIN) + N) / 30
e = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', TREE, '-map', '0:v', '-map', '1:a:0', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-maxrate', '26M', '-bufsize', '52M', '-preset', 'medium',
              '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-af', f'afade=t=out:st={L - .25:.3f}:d=0.25', '-c:a', 'aac', '-b:a', '192k', '-t', f'{L:.3f}', '-movflags', '+faststart', OUT], stdin=sp.PIPE)
for i in SPIN: e.stdin.write(spin(i).tobytes())
p = sp.Popen(['ffmpeg', '-v', 'error', '-i', TREE, '-vf', TM + ',scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=bgr24', '-frames:v', str(N), '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=sp.PIPE); n = 0
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    e.stdin.write(b); n += 1
e.stdin.close(); assert e.wait() == 0 and n == N, n; print(OUT, f'{L:.2f}초', '도는 장면', len(SPIN), '트리', n)
