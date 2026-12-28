#!/usr/bin/env python3
"""인스타 릴스 「왜 金叫焕이 됐나」 (12/28 사용자: 「더우인에 올린 거 동영상으로만 만들면 되잖아」「아레나 써서 100점짜리로」)
더우인 12/27 이름 글(사진 5장, cards/name_why)과 같은 재료를 화면 녹화처럼. 인스타판은 더 세게(12/28 사용자 「사실을 더 자극적으로 재밌게 불려 버려」): 사천 사람한테 이름 맡기지 마 → 진짜 이름 → 댓글 → 3564명이 좋아요, 믿음 → 10초 뒤 바꿈 → 착하다고 칭찬 → 惊叫唤 → 大喊大叫 → 온 사천이 웃는데 엄마만 모름 → 제일 창피한 별명은?
댓글은 진짜 캡처 그대로(이름·프로필 사진 가리지 않음), 이름 칸도 바꾸기 전·후 진짜 캡처의 글자
사진은 더우인 프로필 사진만 씀(12/28 사용자 「그거 말고 더우인 프로필 사진」: 가죽자켓 정면 얼굴 사진은 안 됨). 크리스마스 사진은 인스타 사진 글로 따로
모든 장면은 음악 2박(70BPM, 1.71초)마다 바뀜. 음악 = 「A cup of tea」(TAD, CC0) https://opengameart.org/content/lofi-compilation
python3 build.py <작문.jpg> <댓글1.png> <댓글2.png> <댓글3.png> <바꾸기 전 프로필.png> <바꾼 뒤 프로필.png> <프로필 사진 큰 원본(1190x661)> <지금 프로필 캡처.png> <작업폴더> <out.mp4> [음악.mp3]"""
import sys, os, json, multiprocessing as mp, subprocess as sp, cv2, numpy as np
W, H, FPS, INK, BEAT = 1080, 1920, 30, (22, 25, 27), 60 / 70
HAND, CA, CB, CC, OLD, NEW, FACE, PROF = [cv2.imread(p) for p in sys.argv[1:9]]; D, OUT = sys.argv[9:11]; SND = sys.argv[11] if len(sys.argv) > 11 else None
os.makedirs(D, exist_ok=True)
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def path(keys, t):                                      # [(시각, 값들[, 'out'])] 사이를 부드럽게('out' = 손가락으로 휙 넘긴 것처럼 빠르게 시작해 천천히 멈춤)
    if t <= keys[0][0]: return np.array(keys[0][1], float)
    for A, B in zip(keys, keys[1:]):
        if t < B[0]:
            u = (t - A[0]) / (B[0] - A[0]); u = 1 - (1 - u) ** 3 if len(B) > 2 else ease(u)
            return np.array(A[1], float) + (np.array(B[1], float) - np.array(A[1], float)) * u
    return np.array(keys[-1][1], float)
def cap(w, y, b=''): return f'<p class=w>{w}</p><p class=y>{y}</p>' + (f'<p class=b>{b}</p>' if b else '')
COVER = '<p class=t>韩国人被骗改名，3564人点赞</p><p class=w>千万别让四川人</p><p class=y>给你取名</p><p class=b>나 속았어<i>＝我被骗了😭</i></p>'
# ── 화면이 되는 진짜 캡처: 첫 두 장은 같은 댓글창이라 픽셀까지 이어짐(댓글1 y2440 = 댓글2 y858)
PAD = 700; blank = lambda n: np.full((n, CA.shape[1], 3), 255, np.uint8)
SRC = {'hand': HAND, 'face': FACE, 'p1': np.vstack([blank(PAD), CA[620:2440], CB[858:2330], blank(900)]), 'p2': np.vstack([blank(PAD), CC[618:2556], blank(400)])}
a, b, c = (lambda y: y - 620 + PAD), (lambda y: y + 962 + PAD), (lambda y: y - 618 + PAD)
# 프로필 화면(가려진 위쪽 단추 자리는 하늘색으로)
PG = PROF.copy(); sky = cv2.GaussianBlur(PG[292:300].mean(axis=0, keepdims=True).astype(np.float32), (0, 0), 60, borderType=cv2.BORDER_REPLICATE); g = np.clip((np.arange(340) - 288) / 50, 0, 1)[:, None, None]
PG[:340] = (sky * (1 - g) + PG[:340] * g).astype(np.uint8); SRC['prof'] = PG
YEL, PAP = (70, 222, 255), (105, 228, 255)              # 형광펜(흰 화면 / 종이)
# view = (원본 왼쪽 x, 원본 y, 보이는 폭, 그 y를 놓을 화면 높이) / marks = (시작, 끝, (x0, y0, x1, y1), 기울기, 색)
COVER_SHOT = {'A': dict(beats=2, src='prof', view=[(0, (20, 300, 830, 40)), (1.8, (24, 300, 822, 40))], fade=(700, 1000), comment=True, cap=(COVER, 'h')),
              'C': dict(beats=2, src='face', view=[(0, (250, 0, 780, 0)), (1.8, (256, 0, 768, 0))], fade=(640, 990), comment=True, cap=(COVER, 'h'))}[os.environ.get('COVER', 'C')]
SHOT = [
 COVER_SHOT,
 dict(beats=2, src='hand', view=[(0, (81, 1000, 1350, 620)), (.12, (81, 1000, 1350, 620)), (.80, (823, 1764, 600, 640)), (1.8, (833, 1764, 580, 640))], fade=(790, 1050),
      marks=[(.86, 1.10, (912, 1700, 1334, 1838), 1.6, PAP)], cap=(cap('作文最后，我签了真名', '金石焕'), 'c big')),
 dict(beats=2, src='p1', view=[(0, (30, a(735), 1040, 530)), (.22, (30, a(735), 1040, 530)), (.80, (155, a(735), 620, 530)), (1.8, (160, a(735), 610, 530))],
      marks=[(.86, 1.25, (296, a(711), 738, a(759)), 0, YEL)], cap=(cap('四川网友说，叫金叫焕', '会有很多朋友'), 'c')),
 dict(beats=2, src='p1', view=[(0, (160, a(735), 610, 530)), (.08, (160, a(735), 610, 530)), (.46, (790, a(806), 290, 560)), (1.8, (798, a(806), 276, 560))],
      marks=[(-1, -1, (296, a(711), 738, a(759)), 0, YEL), (.50, .74, (912, a(782), 1013, a(833)), 0, YEL)], cap=(cap('3564个人点赞', '我就信了'), 'c big')),
 dict(beats=2, src='p1', view=[(0, (150, a(735), 780, 530)), (.50, (150, a(2350), 780, 770), 'out'), (1.8, (150, a(2352), 780, 770))],
      marks=[(.50, .66, (260, a(2326), 382, a(2376)), 0, YEL)], chip=.50, cap=(cap('10秒以后', '我改名了'), 'c big')),
 dict(beats=2, src='p1', view=[(0, (150, b(1590), 780, 630)), (.45, (150, b(1600), 780, 630)), (.86, (150, b(1838), 780, 630)), (1.8, (150, b(1845), 780, 630))],
      marks=[(.10, .34, (260, b(1434), 470, b(1486)), 0, YEL), (.90, 1.18, (260, b(1900), 526, b(1950)), 0, YEL)], cap=(cap('他们还夸我', '好孩子，真听话'), 'c')),
 dict(beats=2, src='p2', view=[(0, (150, c(757), 780, 550)), (.18, (150, c(757), 780, 550)), (.76, (245, c(1415), 520, 610)), (1.8, (249, c(1415), 512, 610))],
      marks=[(.86, 1.05, (512, c(1426), 652, c(1478)), 0, YEL), (1.05, 1.24, (630, c(1358), 743, c(1406)), 0, YEL, 2.4)], cap=(cap('后来朋友才告诉我', '念起来像惊叫唤'), 'c')),
 dict(beats=2, src='p2', view=[(0, (249, c(1415), 512, 610)), (1.8, (260, c(1415), 486, 610))], marks=[(-1, -1, (512, c(1426), 652, c(1478)), 0, YEL), (-1, -1, (630, c(1358), 743, c(1406)), 0, YEL, 2.4)],
      cap=(cap('四川话的意思是', '大喊大叫'), 'c big')),
 dict(beats=2, src='p2', view=[(0, (150, c(1210), 780, 520)), (1.8, (150, c(2160), 780, 560))], cap=(cap('全四川都在笑', '只有我妈不知道'), 'c')),
 dict(beats=2, src='face', view=[(0, (285, 0, 700, 0)), (1.8, (300, 0, 672, 0))], fade=(700, 1010), cap=(cap('你们最丢脸的外号', '叫什么？'), 'c big')),
]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@800&family=Noto+Color+Emoji&display=swap');
*{margin:0}body{width:1080px;height:1920px;position:relative;background:transparent;color:#fff;text-align:center;font:900 90px/1.2 'Noto Sans SC'}
.w,.y,.b{-webkit-text-stroke:16px #15110e;paint-order:stroke fill;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45))}.y{color:#ffe14b}.b{font:800 60px/1.35 'Noto Sans KR';color:#93dbff;-webkit-text-stroke-width:12px;margin-top:4px}
.h{position:absolute;inset:0;padding-top:1040px}.t{display:inline-block;background:#e6364e;font-size:56px;font-weight:700;padding:8px 34px 11px;border-radius:50px;transform:rotate(-2deg)}
.h .t{font-size:50px;padding:9px 32px 12px}.h .w{font-size:112px;line-height:1.16;margin-top:6px}.b i{font-style:normal;color:#fff;font-family:'Noto Sans SC','Noto Color Emoji';font-weight:900;font-size:52px}.h .y{font-size:206px;line-height:1.05;-webkit-text-stroke-width:24px}
.c{position:absolute;left:0;right:0;top:1126px}.c .w{font-size:78px}.c .y{font-size:116px;-webkit-text-stroke-width:19px}.big .y{font-size:206px;line-height:1.08;-webkit-text-stroke-width:24px}.big .w{font-size:86px}"""
json.dump([{'out': f'{D}/cap_{i}.png', 'html': f'<style>{CSS}</style><div class="{s["cap"][1]}">{s["cap"][0]}</div>'} for i, s in enumerate(SHOT)], open(f'{D}/jobs.json', 'w'))
sp.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});const ok=await p.evaluate(async()=>{const z="900 50px 'Noto Sans SC'",t=document.querySelector('div').innerText.replace(/[^\\u4e00-\\u9fff]/g,''),k=document.querySelector('.b'),q="800 50px 'Noto Sans KR'";
await document.fonts.load(z,t);await document.fonts.load("700 50px 'Noto Sans SC'",t);if(k)await document.fonts.load(q,k.innerText);return document.fonts.check(z,t)&&(!k||document.fonts.check(q,k.innerText))});
if(!ok)throw 'font';await p.waitForTimeout(250);await p.screenshot({path:j.out,omitBackground:true});
console.log(await p.evaluate(()=>[...document.querySelectorAll('p')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return e.innerText+' x'+Math.round(q.left)+'~'+Math.round(q.right)+' y'+Math.round(q.top)+'~'+Math.round(q.bottom)}).join(' | ')))}await b.close()})()""", f'{D}/jobs.json'], check=True)
png = []
for i in range(len(SHOT)):
    p = cv2.imread(f'{D}/cap_{i}.png', -1).astype(np.float32); al = p[..., 3:] / 255; ys, xs = np.where(al[..., 0] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    png.append((al[y0:y1, x0:x1], p[y0:y1, x0:x1, :3], y0, y1, x0, x1))
cv2.setNumThreads(1)
def marker(im, box, k, ox, oy, u, deg, col, ink=1):            # 형광펜: 글자는 그대로 두고 흰 바탕만 노랗게(곱하기), 왼쪽에서 오른쪽으로
    x0, y0, x1, y1 = box; x1 = x0 + (x1 - x0) * u; t = np.tan(np.radians(deg)); q = np.array([[x0, y0], [x1, y0 + (x1 - x0) * t], [x1, y1 + (x1 - x0) * t], [x0, y1]]) * k + (ox, oy)
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), 1.6).astype(np.float32)[..., None] / 255
    if ink > 1: im = im * (1 - m) + np.clip(255 - (255 - im) * ink, 0, 255) * m
    return im * (1 - m * (1 - np.float32(col) / 255))
def view(S, t):
    x, y, w, sy = path(S['view'], t); s = SRC[S['src']]; k = W / w
    return cv2.warpAffine(s, np.float32([[1 / k, 0, x], [0, 1 / k, y - sy / k]]), (W, H), flags=(cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA) | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32), k, -x * k, sy - y * k
def rounded(w, h, r=36, s=3):
    m = np.zeros((h * s, w * s), np.uint8); r *= s; cv2.rectangle(m, (r, 0), (w * s - r, h * s), 255, -1); cv2.rectangle(m, (0, r), (w * s, h * s - r), 255, -1)
    for x in (r, w * s - r - 1):
        for y in (r, h * s - r - 1): cv2.circle(m, (x, y), r, 255, -1)
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
def paste(im, card, m, sh, top, k):                     # 둥근 흰 카드 + 옅은 그림자, 나타날 때 아래에서 살짝 올라옴
    h = card.shape[0]; top = round(top + 30 * (1 - k)); Y0 = top - 48; im[Y0:Y0 + h + 120] *= 1 - sh[:, 20:1100] * k; r = im[top:top + h, 40:1040]; al = (m * k)[..., None]; im[top:top + h, 40:1040] = r * (1 - al) + card * al
def make(h): m = rounded(1000, h); return m, cv2.GaussianBlur(np.pad(m, 60), (0, 0), 20)[..., None] * .5
# 표지의 댓글 카드
q = CA[620:846, 160:1030].astype(np.float32)
yy, xx = slice(711 - 620, 759 - 620), slice(299 - 160, 420 - 160); q[yy, xx] *= np.float32(YEL) / 255
COMMENT = cv2.resize(q, (1000, round(226 * 1000 / 870)), interpolation=cv2.INTER_CUBIC).clip(0, 255); CM = make(COMMENT.shape[0])
# 이름 칸: 바꾸기 전 「190cm高焕」 → 지우고 → 「190cm金叫焕」 (두 캡처의 진짜 글자, 같은 자리)
AV = (190, 466, 117)
def chip(src, x_end, cursor=True):
    z = 2.25; t = np.full((85, 330, 3), 255, np.uint8); t[:, :x_end - 40] = src[195:280, 40:x_end]; t = cv2.resize(t, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
    o = np.full((270, 1000, 3), 255, np.uint8); y = (270 - t.shape[0]) // 2; o[y:y + t.shape[0], 262:262 + t.shape[1]] = t[:, :738]; r = 98
    f = cv2.resize(PROF[AV[1] - AV[2]:AV[1] + AV[2], AV[0] - AV[2]:AV[0] + AV[2]], (2 * r, 2 * r), interpolation=cv2.INTER_CUBIC).astype(np.float32); m = rounded(2 * r, 2 * r, r)[..., None]
    o[135 - r:135 + r, 42:42 + 2 * r] = f * m + 255 * (1 - m)
    if cursor: cx = 262 + round((x_end - 40 + 5) * z); cv2.rectangle(o, (cx, 135 - 58), (cx + 6, 135 + 54), (85, 44, 254), -1)
    return o.astype(np.float32)
CHIP = [(0, chip(OLD, 308)), (.20, chip(OLD, 256)), (.28, chip(OLD, 207)), (.36, chip(NEW, 257)), (.46, chip(NEW, 300)), (.56, chip(NEW, 351)), (.92, chip(NEW, 351, False))]; HM = make(270)
START = [round(v * BEAT * FPS) for v in np.cumsum([0] + [s['beats'] for s in SHOT])]
def scene(S, t):
    im, k, ox, oy = view(S, t)
    for s, e, box, deg, col, *ink in S.get('marks', []):
        if t >= s: im = marker(im, box, k, ox, oy, 1 if s < 0 else ease((t - s) / (e - s)), deg, col, *ink)
    if 'chip' in S and t > S['chip']: im *= 1 - .52 * ease((t - S['chip']) / .16)
    p, e = S.get('fade', (850, 1110)); g = np.clip((np.arange(H) - p) / (e - p), 0, 1)[:, None, None]; g = g * g * (3 - 2 * g); return im * (1 - g) + np.float32(INK) * g
def draw(job):
    i, f = job; S = SHOT[i]; t = f / FPS; v = [path(S['view'], t + d) for d in (0, 1 / FPS)]; fast = abs((v[1][1] - v[0][1]) * W / v[0][2] - (v[1][3] - v[0][3]))
    im = np.mean([scene(S, t + j / 8 * .5 / FPS) for j in range(8)], axis=0) if fast > 45 else scene(S, t)            # 휙 넘어갈 때만 자연스러운 흐림
    if 'comment' in S: paste(im, COMMENT, *CM, 748, 1.)
    if 'chip' in S and t >= S['chip']: d = t - S['chip']; paste(im, [q for s, q in CHIP if s <= d][-1], *HM, 360, ease((round(d * FPS) + 1) / 5))
    al, col, y0, y1, x0, x1 = png[i]; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - al) + col * al
    return im.round().clip(0, 255).astype(np.uint8).tobytes()
jobs = [(i, f) for i in range(len(SHOT)) for f in range(START[i + 1] - START[i])]; T = len(jobs) / FPS
if os.environ.get('ONLY'):                              # 빠르게 몇 장만 보기: ONLY=0:10,3:40 → 작업폴더/look.jpg
    o = [cv2.resize(np.frombuffer(draw(tuple(map(int, j.split(':')))), np.uint8).reshape(H, W, 3), (432, 768), interpolation=cv2.INTER_AREA) for j in os.environ['ONLY'].split(',')]
    n = int(os.environ.get('COLS', 6)); o += [np.zeros_like(o[0])] * (-len(o) % n); cv2.imwrite(f'{D}/look.jpg', np.vstack([np.hstack(o[i:i + n]) for i in range(0, len(o), n)]), [1, 90]); print([s / FPS for s in START]); sys.exit()
if not os.environ.get('SOUND_ONLY'):
  enc = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{D}/video.mp4'], stdin=sp.PIPE)
  with mp.get_context('fork').Pool(4) as pool:
    for im in pool.imap(draw, jobs, chunksize=3): enc.stdin.write(im)
  enc.stdin.close(); assert enc.wait() == 0
if SND:                                                 # 음악은 다섯째 마디 첫 박(13.75초)부터, 크기만 -17 LUFS로 맞춤
    at = ['-ss', os.environ.get('MUSIC_AT', '13.750'), '-t', f'{T:.3f}', '-i', SND]; r = sp.run(['ffmpeg', '-hide_banner', '-nostats', *at, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    gain = -17 - float(r[r.rindex('I:') + 2:].split()[0]); A = [*at, '-map', '0:v', '-map', '1:a', '-af', f'volume={gain:.2f}dB,alimiter=limit=0.8:level=disabled,aresample=48000,afade=t=in:d=0.01,afade=t=out:st={T - .03:.2f}:d=0.03']
else: A = ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a']
sp.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{D}/video.mp4', *A, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{T:.3f}', '-movflags', '+faststart', OUT], check=True)
print(f'{T:.2f}초', [f'{s / FPS:.2f}' for s in START[:-1]])
