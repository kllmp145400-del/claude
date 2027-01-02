#!/usr/bin/env python3
"""일 1/3 저녁 두 앱 사진 브이로그 8장(1/2 사용자: 「내일 저녁에 사진 브이로그 올리자, 학생한테 인형이랑 과자 선물 받았고 학생 집 고양이, 수업 끝나고 목도리 샀어」)
python3 jobs.py <clean.py가 만든 폴더(1080x1440 b_*.jpg)> > jobs.json 뒤에  node ../photo_lines/over_photo.js jobs.json <출력폴더>
이야기 = 토요일 하루 그대로: 학생 집(고양이 → 수업 → 간식·인형 선물) → 완샹청 → 목도리 → 마지막 장은 그날 제일 잘 나온 고양이 사진 + 질문.
❌ 처음 판 「수업하다 보니 고양이가 잠들었다」는 사용자 「그러면 내 수업이 졸린 것처럼 보이잖아」로 버림 → 자는 사진은 수업 전(도착했을 때)에, 깨어 있는 사진은 맨 끝에.
자막 모양은 12/30 수업 브이로그(../cafe333/jobs.py)와 똑같이: 아래 가운데, 중국어 55 + 한국어 37. 첫 장은 다리가 나오니 벽 글씨만."""
import json, sys
P = sys.argv[1]
def ko(t, s=''): return f'<span style="font-family:\'Gowun Dodum\';font-weight:400;-webkit-text-stroke:.7px #fff;{s}">{t}</span>'
def top(z): return dict(css='left:0;right:0;top:70px;text-align:center;line-height:1.36', lines=[[z, 55]])
def sub(*zh, k): return dict(css='left:0;right:0;bottom:252px;text-align:center;line-height:1.36', lines=[[z, 55] for z in zh] + [[ko(k), 37]])
INK = '#434246'
WALL = dict(css=f"left:112px;top:150px;transform:rotate(-1.35deg);transform-origin:0 0;color:{INK};text-shadow:none;-webkit-text-stroke:1.2px {INK};opacity:.92;line-height:1.22;mix-blend-mode:multiply",
            lines=[['学生家有猫', 140], ['不想下课了', 140], [ko('학생 집에 고양이가 있어서, 수업 끝내기 싫다', f'color:{INK};-webkit-text-stroke:.6px {INK};'), 42]])
J = [
 dict(out='1_学生家有猫', photo='b_mirror.jpg', dark='none', blocks=[WALL]),
 dict(out='2_学生家的猫', photo='b_cat.jpg', shade=.95, blocks=[sub('到学生家了，它还在睡', k='학생 집 도착, 얘는 아직 자는 중')]),
 dict(out='3_上课', photo='b_book.jpg', blocks=[sub('开始上课，从第一册学起', k='수업 시작, 1권부터 차근차근')]),
 dict(out='4_零食', photo='b_snack.jpg', blocks=[sub('学生给了零食，课本看不见了', k='학생이 간식을 줘서, 교재가 안 보임')]),
 dict(out='5_娃娃', photo='b_doll.jpg', shade=.9, blocks=[sub('还送了我一个娃娃', k='인형도 하나 선물로 받음')]),
 dict(out='6_万象城', photo='b_mall.jpg', shade=.7, blocks=[sub('下课去万象城，跨年的灯还亮着', k='수업 끝나고 완샹청, 연말 조명이 아직 켜져 있음')]),
 dict(out='7_围巾', photo='b_scarf.jpg', shade=.7, blocks=[sub('越来越冷，给自己买了条围巾', k='점점 추워져서, 나한테 목도리 하나 사 줌')]),
 dict(out='8_最好的一张', photo='b_cat0.jpg', shade=.95, dark='both', blocks=[top('这天拍得最好的一张，是它'), sub('你们家有猫吗？给我看看', k='여러분 집엔 고양이 있어요? 보여 줘요')]),
]
for j in J: j['photo'] = f"{P}/{j['photo']}"; j.setdefault('dark', 'bottom')
json.dump(J, sys.stdout, ensure_ascii=False)
