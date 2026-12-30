#!/usr/bin/env python3
"""12/31 저녁 두 앱 「26岁，我又当学生了」 사진 7장(형이 준 옛 인스타 스토리 사진 + 청두 교실). 바탕 b1~b7.jpg(1080x1440)는 clean.py·merge.py·light.py·pages.py로 만듦
python3 jobs.py <바탕폴더> > jobs.json 뒤에  node ../photo_lines/over_photo.js jobs.json <출력폴더>"""
import json, sys
P = sys.argv[1]
def ko(t, s=''): return f'<span style="font-family:\'Gowun Dodum\';font-weight:400;-webkit-text-stroke:.7px #fff;{s}">{t}</span>'
def sub(*zh, k): return dict(css='left:0;right:0;bottom:252px;text-align:center;line-height:1.36', lines=[[z, 55] for z in zh] + [[ko(k), 37]])
TOP = dict(css='left:0;right:0;top:66px;text-align:center;line-height:1.3', lines=[['26岁，我又当学生了', 96], ['还好，不是班里最大的', 60], [ko('26살, 다시 학생이 됐다'), 37]])
J = [
 dict(out='1_教室', photo='b1.jpg', dark='none', blocks=[TOP]),                                             # 형의 원래 글: 「26살인데 대학교에서 맏형 아님 ㅅㄱ 자기합리화 고수」
 dict(out='2_首尔春天', photo='b2.jpg', shade=.8, blocks=[sub('今年春天，我还在首尔', k='올봄엔 아직 서울에 있었다')]),
 dict(out='3_烤肉', photo='b3.jpg', blocks=[sub('和朋友约饭，每次都吃烤肉', k='친구랑 밥 먹으면 매번 고기')]),
 dict(out='4_一个人', photo='b4.jpg', shade=.85, blocks=[sub('没人约的时候，一个人点一大锅', k='약속 없는 날엔 혼자서 한 냄비')]),       # 원래 글: 「준호야 이 고독 넌 알거라고 생각한다」(친구 이름은 안 씀)
 dict(out='5_24小时', photo='b5.jpg', dark='none', blocks=[dict(css='left:0;right:0;top:104px;text-align:center;line-height:1.36', lines=[['为了这碗汤，饿了24个小时', 55], [ko('이거 먹으려고 24시간 굶었다'), 37]])]),   # 원래 글 그대로, 원래 자리(사진 위쪽 빈 벽). 아래에 두면 국밥을 가림
 dict(out='6_上海特产', photo='b6.jpg', blocks=[sub('有人送我一盒上海特产', '没想到，后来我搬来了中国', k='상하이 과자를 받을 땐 중국에서 살 줄 몰랐다')]),
 dict(out='7_明年', photo='b7.jpg', shade=.8, blocks=[sub('明年春天，就在成都看花了', '你们呢，明年想在哪儿？', k='여러분은 내년에 어디에 있고 싶어요?')]),
]
for j in J: j['photo'] = f"{P}/{j['photo']}"; j.setdefault('dark', 'bottom')
json.dump(J, sys.stdout, ensure_ascii=False)
