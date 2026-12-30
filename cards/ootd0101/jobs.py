#!/usr/bin/env python3
"""금 1/1 저녁 두 앱 OOTD 「雪是假的，冷是真的」 사진 2장(12/29 333cafe, 형이 보낸 672·661 그대로, 보정·자르기 없음. 헤드셋 전신 사진 673은 12/31 사용자가 버림). 다리 위에는 글자를 넣지 않고 전부 맨 위에만.
python3 jobs.py <원본폴더> > jobs.json 뒤에  node ../photo_lines/over_photo.js jobs.json <출력폴더> 1.4"""
import json, sys
P = sys.argv[1]
def ko(t): return f'<span style="font-family:\'Gowun Dodum\';font-weight:400;-webkit-text-stroke:.7px #fff">{t}</span>'
def top(*lines, k): return dict(css='left:0;right:0;top:92px;text-align:center;line-height:1.3', lines=[list(l) for l in lines] + [[ko(k), 35]])
J = [
 dict(out='1_雪是假的', photo=f'{P}/672.jpg', dark='top', shade=.8, blocks=[top(('雪是假的，门口有台造雪机', 58), k='눈은 가짜, 문 앞에 눈 기계가 있다')]),
 dict(out='2_冷是真的', photo=f'{P}/661.jpg', dark='top', shade=.8, blocks=[top(('冷是真的，开心也是真的', 58), ('两张里，你们更喜欢哪一张？', 48), k='추운 것도 신난 것도 진짜, 어느 사진이 더 좋아요?')]),
]
json.dump(J, sys.stdout, ensure_ascii=False)
