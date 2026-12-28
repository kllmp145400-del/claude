#!/usr/bin/env python3
"""형 목소리 녹음을 영상 장면에 자연스럽게 넣기(12/28 사용자: 「녹음 붙인 것처럼 아니게」)
찾기: python3 voice.py find <녹음> [쉼 기준 초 0.35]          → 말마다 시작·끝 시간을 보여 줌
넣기: python3 voice.py mix <음악.wav> <out.wav> <plan.json>   plan = [[녹음 파일, 녹음 시작, 녹음 끝, 영상에 넣을 초], ...]
- 말 빠르기는 바꾸지 않음(어색해짐) → 장면 길이를 말에 맞추기. 입술이 닫히는 소리(ㅁ·ㅂ)와 동그란 소리(国·요)를 입 모양과 맞추기.
- 목소리 음색은 거의 그대로 두기(또렷함만 최대 3dB). 휴대폰 스피커는 낮은 소리를 못 내니, 대신 음악을 더 줄여서 들리게 함.
- 짧은 방 울림 + 아주 작은 방 소리를 끝까지 깔아서 말할 때만 소리가 달라지는 느낌을 없앰.
- 음악은 말보다 10dB쯤 작아지게 천천히 줄였다가 천천히 돌아옴. 마지막 말은 다음 장면까지 살짝 이어지게(장면과 소리가 같이 끊기지 않게)."""
import sys, json, re, os, subprocess as sp, numpy as np, wave
SR = 48000
def ff(af, y=None, f=None, t=None):
    src = ['-i', f] if f else ['-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-']
    r = sp.run(['ffmpeg', '-v', 'error', *src, *(['-t', str(t)] if t else []), '-vn', '-af', af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], input=None if f else y.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
def load(f): return ff('highpass=f=85,afftdn=nf=-28', f=f)
def rms(a, n): return np.sqrt(np.convolve(a * a, np.ones(n) / n, 'same'))
def find(v, gap):
    e = rms(v, int(.02 * SR)); on = e > max(np.percentile(e, 98) * .10, np.percentile(e, 20) * 2.5); seg = []
    for a, b in np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0])).reshape(-1, 2):
        if seg and a - seg[-1][1] < gap * SR: seg[-1][1] = b
        else: seg.append([a, b])
    return [(a / SR, b / SR) for a, b in seg if b - a > .12 * SR]
HZ = np.array([125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000])
MAN = np.array([57.7, 56.8, 60.2, 60.3, 59.0, 62.1, 62.1, 60.5, 56.8, 53.7, 53.0, 52.0, 48.7, 48.1, 46.8, 45.6, 44.5, 44.3, 43.7])     # 사람 말소리 평균 음색(Byrne 외 1994, 1/3옥타브)
def bands(x):
    n = 8192; w = np.hanning(n); P = np.mean([np.abs(np.fft.rfft(x[i:i + n] * w)) ** 2 for i in range(0, max(1, len(x) - n), n // 2)], 0); q = np.fft.rfftfreq(n, 1 / SR)
    return np.array([10 * np.log10(P[(q >= h / 1.1225) & (q < h * 1.1225)].mean() * h + 1e-12) for h in HZ])
def tone(v, cut=-1, up=3):                                 # 원래 목소리 그대로, 또렷함만 살짝(낮은 소리를 많이 깎으면 전화 목소리처럼 얇아져서 「조선족 목소리 같다」는 말을 들음, 12/28)
    s = np.concatenate([v[int(a * SR):int(b * SR)] for a, b in find(v, .2)]); d = MAN - bands(s); d -= d[4:15].mean(); d = np.convolve(np.pad(d, 1, 'edge'), [.25, .5, .25], 'valid').clip(cut, up)
    n = 4096; q = np.fft.rfftfreq(n, 1 / SR); g = np.interp(np.log(np.maximum(q, 20)), np.log(HZ), d); g = 10 ** (g / 20) / np.sqrt(1 + (105 / np.maximum(q, 1)) ** 8) / np.sqrt(1 + (q / 9500) ** 8)
    h = np.roll(np.fft.irfft(g, n), n // 2) * np.hanning(n); N = len(v) + n; print('  음색 보정(dB)', dict(zip(HZ[::3].tolist(), d[::3].round(1).tolist()))); return np.fft.irfft(np.fft.rfft(v, N) * np.fft.rfft(h, N), N)[n // 2:n // 2 + len(v)]
def room(y):                                               # 방에서 말하는 느낌: 가벼운 눌러 주기 + 0.25초 울림
    y = ff('acompressor=threshold=-24dB:ratio=2:attack=8:release=140', y); rng = np.random.default_rng(7); n = int(.26 * SR); ir = rng.normal(size=n) * np.exp(-np.arange(n) / SR / .055); ir[:int(.009 * SR)] = 0
    f = np.fft.rfft(ir); q = np.fft.rfftfreq(n, 1 / SR); ir = np.fft.irfft(f / (1 + (q / 4200) ** 4) * (q > 180), n); ir *= .09 / np.sqrt((ir ** 2).sum())
    for ms, g in ((7, .07), (13, .05), (21, .04)): ir[int(ms / 1000 * SR)] += g
    N = len(y) + n; return np.r_[y, np.zeros(n)] + np.fft.irfft(np.fft.rfft(y, N) * np.fft.rfft(ir, N), N)
def even(x):                                               # 한 줄 안에서 작게 말한 부분을 살짝 키워 고르게(0.15초 평균, 최대 +7dB)
    e = rms(heard(x), int(.15 * SR)); on = e > e.max() * .08; g = (np.percentile(e[on], 70) / np.maximum(e, e.max() * .08)) ** .65; return x * np.convolve(np.clip(g, .6, 2.2), np.hanning(2401) / np.hanning(2401).sum(), 'same')
def soft(x):                                               # 「德·답」처럼 터지는 첫소리가 딱딱 튀지 않게: 2.5kHz 위에서 순간적으로 튀는 것만 누르기
    N = len(x) + SR; q = np.fft.rfftfreq(N, 1 / SR); lo = np.fft.irfft(np.fft.rfft(x, N) / (1 + (q / 2500) ** 6), N)[:len(x)]; hi = x - lo; e = rms(hi, 144)
    g = np.minimum(1, 1.25 * np.percentile(e[e > e.max() * .04], 70) / (e + 1e-9)); w = np.hanning(145); g = np.convolve(np.pad(g, 72, 'edge'), w / w.sum(), 'valid'); return lo + hi * np.minimum(g, 1)
def level(z): e = rms(z, 960); return np.sqrt((e[e > e.max() * .12] ** 2).mean())
def heard(x): return ff('highpass=f=400,highpass=f=400,lowpass=f=4500', x)                              # 휴대폰 스피커에서 실제로 들리는 대역
def mix(music, plan, ratio=10.0, bed=.55):
    w = wave.open(music); m = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float64) / 32768 * bed; L = len(m); duck = np.ones(L); add = np.zeros(L); t = np.arange(L) / SR; voc = {}; mh = heard(m.mean(1))[:L]
    for f, a, b, at in plan:
        if f not in voc: voc[f] = tone(load(f))
        x = voc[f][max(0, int((a - .02) * SR)):int((b + .09) * SR)].copy(); i, g = int(.012 * SR), int(.08 * SR); x[:i] *= np.linspace(0, 1, i); x[-g:] *= np.cos(np.linspace(0, np.pi / 2, g)); x = even(soft(x)); h, w = level(heard(x)), level(x); loud = h * max(1, w / h / 2) ** .5      # 낮은 소리가 많은 목소리는 이어폰에서 너무 크지 않게 절반만 반영
       
        y = room(x * .11 / loud); p = int(at * SR); n = min(len(y), L - p); add[p:p + n] += y[:n]; end = at + len(x) / SR; vl = level(heard(y)[:len(x)]); ml = np.sqrt((mh[p:p + len(x)] ** 2).mean())
        low = float(np.clip(vl * 10 ** (-ratio / 20) / (ml + 1e-9), .2, .85)); k = np.clip(np.minimum((t - at + .22) / .24, (end + .36 - t) / .42), 0, 1); duck = np.minimum(duck, 1 - (1 - low) * (k * k * (3 - 2 * k)))
        print(f'  {at:.2f}~{end:.2f}초 ← {os.path.basename(f)} {a:.2f}~{b:.2f}, 음악 {20 * np.log10(low):.1f}dB')
    q = ff('highpass=f=120,lowpass=f=8000', f=plan[0][0], t=5.6); q = q[int(.4 * SR):]; amb = np.r_[q, q[::-1]]; amb = np.tile(amb, L // len(amb) + 1)[:L]; add += amb * min(6, .003 / (np.sqrt((amb ** 2).mean()) + 1e-9))
    return m, duck, add
if __name__ == '__main__' and sys.argv[1] == 'find':
    v = load(sys.argv[2]); s = find(v, float(sys.argv[3]) if len(sys.argv) > 3 else .35); print('전체', round(len(v) / SR, 2), '초 / 말', len(s), '개'); [print(k + 1, f'{a:.2f}~{b:.2f} ({b - a:.2f}초)') for k, (a, b) in enumerate(s)]
elif __name__ == '__main__':
    m, duck, add = mix(sys.argv[2], json.load(open(sys.argv[4]))); out = m * duck[:, None] + add[:, None]; O = sys.argv[3]; tmp = O + '.tmp.wav'
    o = wave.open(tmp, 'w'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.tanh(out * 1.0) * 32767).astype(np.int16).tobytes()); o.close()
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', sp.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
    sp.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', f'volume={-15 - I:.2f}dB,alimiter=limit=0.75:level=false:attack=3:release=60', '-ar', str(SR), '-c:a', 'pcm_s16le', O], check=True); os.remove(tmp); print(f'  전체 {I} → -15 LUFS')
