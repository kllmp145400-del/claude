# 문법 수업 자료 공통 도구 (안/못, 고 싶어요)
import sys, os, re
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'korean_yearend'))
from base import *
AN, MOT, WANT, HE = '#0b757a', '#b02a78', '#5544b8', '#b0561a'
LT = {AN:'#7fe3e4', MOT:'#ffa6d8', WANT:'#c6bcff', HE:'#ffc890'}
def colof(x): return AN if x.startswith('안') else MOT if x.startswith('못') else HE if '해요' in x else WANT
def mk(s, dark=False, up=False):
    return re.sub(r'\{(.+?)\}', lambda m: f'<b style="color:{LT[colof(m[1])] if dark else colof(m[1])}">{m[1]}</b>', s)
pl = lambda s: re.sub(r'[{}]', '', s)
sm = lambda s, k=26: f'<div class="sm" style="font-size:{k}px;line-height:1.4">{z(s)}</div>'
g = lambda s, k=24: f'<span class="sm" style="font-size:{k}px">{z(s)}</span>'
gd = lambda s, k=26: f'<span style="font-size:{k}px;color:#c9d3e6;font-weight:400">{z(s)}</span>'
LONG = lambda w: f'<span class="bl" style="min-width:{w}px;border-color:#8b8a84"></span>'
X = lambda s: f'<span class="x">✕</span> <span style="color:#8b8a84">{s}</span>'
O = lambda s: f'<span class="o">○</span> <b>{mk(s)}</b>'
def two(*x, gap=16): return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:{gap}px">{"".join(x)}</div>'
def ex(a, b, k=32): return f'<div class="card" style="padding:12px 26px 15px"><p style="font-size:{k}px;font-weight:700;line-height:1.4;margin:0">{mk(a)}</p>{sm(b)}</div>'
def talk(rows, h='같이 말해요 🗣️', hz='两个人练习', k=31): return f'<div class="card ink"><h3 style="color:#fff">{h} {z(hz)}</h3><p style="font-size:{k}px;line-height:1.72;margin:0">' + '<br>'.join(f'{mk(a, True)} {gd(b, 24)}' for a, b in rows) + '</p></div>'
def story(rows): return '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">' + ''.join(f'<div class="card" style="padding:12px 24px 16px"><div style="font-size:56px;line-height:1.25">{e}</div><div style="font-size:29px;font-weight:700;line-height:1.4">{i}. {mk(a)}</div>{sm(b, 24)}</div>' for i, (e, a, b) in enumerate(rows, 1)) + '</div>'
def ans(h, L, cols=1, note=''): return f'<div class="card" style="padding:12px 28px 16px"><h3>{h}</h3><div style="display:grid;grid-template-columns:repeat({cols},auto);gap:0 18px;font-size:28px;line-height:1.6">' + ''.join(f'<span>{i}. {mk(x)}</span>' for i, x in enumerate(L, 1)) + f'</div>{note}</div>'
# 현재형(-요) → 과거형 : 요를 빼고 ㅆ어요
def past(p):
    s = p[:-1]; return s[:-1] + chr(ord(s[-1]) + 20) + '어요'
