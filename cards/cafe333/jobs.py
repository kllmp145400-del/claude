#!/usr/bin/env python3
"""333cafe 한국어 수업 날 = 사진으로 찍은 브이로그 5장(12/29 사용자: 「사진으로 브이로그 찍었다고 생각해」「눈 영상 따로, 한국어 수업 사진 따로 나눠, 수업 사진에 내 메인 거울 사진을 넣어」)
python3 jobs.py <사진폴더(1080x1440 b_*.jpg)> > jobs.json 뒤에  node ../photo_lines/over_photo.js jobs.json <출력폴더>
2~5번 사진은 아래 가운데에 브이로그 자막: 중국어 크게 + 한국어 작게(전부 같은 자리·같은 크기). 첫 장은 지하철역 흰 벽에 제목만. 눈 이야기는 영상에만, 여기엔 넣지 않기.
두 앱에 같은 사진을 써도 됨(더우인에서 가려지는 자리는 비움)."""
import json, sys
P = sys.argv[1]
def ko(t, s=''): return f'<span style="font-family:\'Gowun Dodum\';font-weight:400;-webkit-text-stroke:.7px #fff;{s}">{t}</span>'
def sub(*zh, k): return dict(css='left:0;right:0;bottom:252px;text-align:center;line-height:1.36', lines=[[z, 55] for z in zh] + [[ko(k), 37]])
WALL = dict(css="left:214px;top:326px;transform:rotate(-1.25deg);transform-origin:0 0;color:#4b4a4c;text-shadow:none;-webkit-text-stroke:.8px #4b4a4c;opacity:.93;line-height:1.28",
            lines=[['韩语老师的一天', 88], [ko('한국어 선생님의 하루', 'color:#4b4a4c;-webkit-text-stroke:.4px #4b4a4c;'), 41]])
J = [
 dict(out='1_去上课', photo='b_main_orig.jpg', dark='none', blocks=[WALL]),                        # 전신이 나온 사진엔 다리 위에 자막 X(12/30 사용자 「다리에 자막 넣으면 다리가 짧아 보이잖아」) → 벽 제목만, 어둡게도 안 함. ▶ 스티커를 지운 판(unring.py)은 12/30 사용자가 원본으로 바꿔 달라고 해서 안 씀 → 원본 IMG_9011 그대로
 dict(out='2_电话亭', photo='b_booth.jpg', blocks=[sub('到了，门口的电话亭打不了电话', k='도착! 전화는 못 거는 전화박스')]),
 dict(out='3_冰美式', photo='b_laptop.jpg', shade=.8, blocks=[sub('大冬天，韩国人照样冰美式', k='한겨울에도 아이스 아메리카노, 수업 시작')]),
 dict(out='4_上课', photo='b_note.jpg', blocks=[sub('这节课教「' + ko('못 먹어요', '-webkit-text-stroke:2px #fff;letter-spacing:-1px') + '」＝吃不了', k='<span style="font-family:\'LXGW WenKai Screen\'">念作 门 摸勾哟</span>')]),
 dict(out='5_辣条', photo='b_snack.jpg', blocks=[sub('辣条送给学生了，我吃不了辣', '你们有什么是真的吃不了的？', k='여러분은 뭘 못 먹어요?')]),  # 12/30 사용자: 5번 사진은 「내가 학생에게 선물로 준 간식」(처음에 중국어 선생님이 준 것으로 잘못 적었음)
]
for j in J: j['photo'] = f"{P}/{j['photo']}"; j.setdefault('dark', 'bottom')
json.dump(J, sys.stdout, ensure_ascii=False)
