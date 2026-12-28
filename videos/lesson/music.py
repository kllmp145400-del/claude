#!/usr/bin/env python3
"""더우인 화면 녹화에서 배경 음악(Groovy Hammond, 133박)만 꺼내기 — 옛 영상에 넣었던 삑 소리 10개와 「쿵」 1개를 지움
python3 music.py <녹화.mp4> <out.wav> <시작초 1.38> <길이초 13.57>"""
import sys, subprocess as sp, numpy as np, wave
SRC, OUT, A, L = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SR = 48000
x = np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', SRC, '-vn', '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).reshape(-1, 2).astype(np.float64) / 32768
N, H = 4096, 256; win = np.hanning(N + 1)[:-1]; fr = np.fft.rfftfreq(N, 1 / SR)
def stft(a): a = np.pad(a, (N, N)); return np.array([np.fft.rfft(a[i:i + N] * win) for i in range(0, len(a) - N, H)])
def istft(F, n):
    o = np.zeros(len(F) * H + N); s = np.zeros_like(o)
    for k, f in enumerate(F): o[k*H:k*H+N] += np.fft.irfft(f, N) * win; s[k*H:k*H+N] += win * win
    return (o / np.maximum(s, 1e-9))[N:N + n]
X = [stft(x[:, c]) for c in (0, 1)]; T = (np.arange(len(X[0])) * H + N / 2 - N) / SR
def fill(t0, t1, band):                                  # 그 시간·음 높이를 앞뒤 순간의 크기로 메움(커지지는 않게)
    i0, i1 = np.searchsorted(T, t0), np.searchsorted(T, t1)
    for ch in (0, 1):
        m = np.abs(X[ch]); m0, m1 = m[i0-5:i0, band].mean(0), m[i1:i1+5, band].mean(0)
        for i in range(i0, i1):
            u = (i - i0) / (i1 - i0); X[ch][i, band] *= np.minimum(1, (m0 * (1-u) + m1 * u) / (np.abs(X[ch][i, band]) + 1e-9))
for t, f in [(1.13, 492), (2.40, 621), (3.67, 738), (4.92, 855), (6.18, 984), (7.42, 1102), (8.67, 1219), (9.92, 1336), (11.17, 902), (14.68, 902)]:
    for h in range(1, 6):
        k = int(round(f * h / fr[1])); w = 7 if h == 1 else 5; fill(t - .07, t + .24, slice(k - w, k + w + 1))
k = int(520 / fr[1]); i0, i1 = np.searchsorted(T, 10.83), np.searchsorted(T, 11.085)      # 「쿵」: 이때 음악은 낮은 소리가 없음
for ch in (0, 1):
    q = np.abs(X[ch])[np.searchsorted(T, 10.55):np.searchsorted(T, 10.78), 1:k].mean(0)
    X[ch][i0:i1, 1:k] *= np.minimum(1, q / (np.abs(X[ch][i0:i1, 1:k]) + 1e-9))
y = np.stack([istft(X[c], len(x)) for c in (0, 1)], 1)
F = np.fft.rfft(y, axis=0); F[np.fft.rfftfreq(len(y), 1 / SR) < 2600] = 0; hi = np.fft.irfft(F, len(y), axis=0)   # 삑·쿵이 시작할 때 나던 아주 짧은 「딱」도 지움
for t in (2.413, 14.663, 3.663, 4.913, 6.163, 7.413, 8.663, 9.913, 10.900, 11.163):
    n = int(.016 * SR); c = int(t * SR); y[c - n:c + n] -= hi[c - n:c + n] * np.hanning(2 * n)[:, None] ** .35
y = y[int(A * SR):int((A + L) * SR)]
f = int(.45 * SR); y[-f:] *= (np.cos(np.linspace(0, np.pi, f)) * .5 + .5)[:, None]; y[:240] *= np.linspace(0, 1, 240)[:, None]
o = wave.open(OUT, 'w'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y * 32767).clip(-32768, 32767).astype(np.int16).tobytes()); o.close()
