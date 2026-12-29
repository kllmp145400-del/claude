#!/usr/bin/env python3
"""333cafe 수업 날 사진 글(더우인용, 사진 위에 담백한 한두 줄). 샤오홍슈는 글 없는 사진 그대로.
python3 jobs.py <사진폴더(1080x1440)> > jobs.json 뒤에  node ../photo_lines/over_photo.js jobs.json <출력폴더>
글씨는 흰색 하나, 공책·흰 벽 위에서만 잉크색. 얼굴·손글씨·간판은 안 가림. 글씨체는 LXGW WenKai Screen(한글은 Gowun Dodum)."""
import json, sys
P = sys.argv[1]; INK = 'color:#26211c;text-shadow:none;-webkit-text-stroke:.8px #26211c;'
KO = '<span style="font-family:\'Gowun Dodum\'">못 먹어요</span>'
J = [
 dict(out='1_辣条', photo='b_snack.jpg', dark='top', blocks=[dict(css='left:0;right:0;top:40px;text-align:center', lines=[['中文老师送我的3包辣条', 76], ['我一包都没敢吃', 76]])]),
 dict(out='2_笔记', photo='b_note.jpg', dark='none', blocks=[dict(css=INK + 'left:196px;top:988px', lines=[['这节课正好教这一句', 62]]), dict(css=INK + 'left:196px;top:1072px', lines=[[KO + '＝吃不了', 80]])]),
 dict(out='3_例句', photo='b_laptop.jpg', dark='top', blocks=[dict(css='left:0;right:0;top:34px;text-align:center', lines=[['例句不用编，我自己就是', 76]])]),
 dict(out='4_电话亭', photo='b_booth.jpg', dark='top', blocks=[dict(css='left:0;right:0;top:36px;text-align:center', lines=[['下课，辣条全给学生了', 66], ['想打电话告诉老师，很受欢迎', 66]])]),
 dict(out='5_地铁', photo='b_sub.jpg', dark='none', blocks=[dict(css=INK + 'left:46px;top:52px', lines=[['有什么是你们真的吃不了的？', 62]])]),
]
for j in J: j['photo'] = f"{P}/{j['photo']}"
json.dump(J, sys.stdout, ensure_ascii=False)
