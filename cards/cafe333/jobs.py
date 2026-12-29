#!/usr/bin/env python3
"""333cafe 수업 날 = 사진으로 찍은 브이로그(12/29 사용자: 「브이로그 느낌인데 사진으로 브이로그 찍었다고 생각해」「저 1번째 거울 사진을 메인으로, 거울 사진은 그것만」, 보정한 눈나무 사진은 뺌)
python3 jobs.py <사진폴더(1080x1440 b_*.jpg)> > jobs.json 뒤에  node ../photo_lines/over_photo.js jobs.json <출력폴더>
사진마다 아래 가운데에 브이로그 자막: 중국어 크게 + 한국어 작게(전부 같은 자리·같은 크기). 첫 장만 지하철역 흰 벽에 제목.
눈 오는 문 앞(b_snow)·눈 기계(b_mach)는 stills.py로 영상에서 뽑은 사진. 두 앱에 같은 사진을 써도 됨(더우인에서 가려지는 자리는 비움)."""
import json, sys
P = sys.argv[1]
def ko(t, s=''): return f'<span style="font-family:\'Gowun Dodum\';font-weight:400;-webkit-text-stroke:.7px #fff;{s}">{t}</span>'
def sub(*zh, k): return dict(css='left:0;right:0;bottom:252px;text-align:center;line-height:1.36', lines=[[z, 55] for z in zh] + [[ko(k), 37]])
WALL = dict(css="left:214px;top:338px;transform:rotate(-1.25deg);transform-origin:0 0;color:#4b4a4c;text-shadow:none;-webkit-text-stroke:.8px #4b4a4c;opacity:.93;line-height:1.3",
            lines=[['在成都教韩语的一天', 66], [ko('청두에서 한국어 가르치는 하루', 'color:#4b4a4c;-webkit-text-stroke:.3px #4b4a4c;'), 35]])
J = [
 dict(out='1_去上课', photo='b_main.jpg', shade=.8, blocks=[WALL, sub('坐8号线，去教韩语', k='8호선 타고 한국어 가르치러 가는 길')]),
 dict(out='2_下雪', photo='b_snow.jpg', blocks=[sub('到了，咖啡馆门口在下雪', k='도착했더니 카페 앞에 눈이 와요')]),
 dict(out='3_造雪机', photo='b_mach.jpg', blocks=[sub('抬头一看，是造雪机', k='올려다보니 눈 뿌리는 기계였어요')]),
 dict(out='4_电话亭', photo='b_booth.jpg', blocks=[sub('旁边还有个电话亭，打不了电话', k='옆에 전화박스도 있는데 전화는 못 걸어요')]),
 dict(out='5_冰美式', photo='b_laptop.jpg', shade=.8, blocks=[sub('外面下着雪，我还是点了冰美式', k='밖에 눈이 와도 아이스 아메리카노')]),
 dict(out='6_上课', photo='b_note.jpg', blocks=[sub('这节课教「' + ko('못 먹어요', '-webkit-text-stroke:2px #fff;letter-spacing:-1px') + '」＝吃不了', k='오늘 배운 말, 못 먹어요')]),
 dict(out='7_辣条', photo='b_snack.jpg', blocks=[sub('中文老师送的辣条，我就吃不了', '你们有什么是真的吃不了的？', k='여러분은 뭘 못 먹어요?')]),
]
for j in J: j['photo'] = f"{P}/{j['photo']}"; j['dark'] = 'bottom'
json.dump(J, sys.stdout, ensure_ascii=False)
