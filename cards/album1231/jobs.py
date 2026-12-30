#!/usr/bin/env python3
"""12/31 저녁 두 앱 사진 10장: 커버 「26岁，我又当学生了」 + 제목 「来中国前只会两个中文词」. 형이 옛 스토리에 직접 써 둔 「好喝」「好看」 상자를 증거로 쓰는 「세 단어」 이야기(第一个 → 第二个 → 第三个)
바탕 b1~b10.jpg(1080x1440)는 clean.py·merge.py·light.py·fix.py·quilt.py·fix33.py·pages10.py로 만듦
python3 jobs.py <바탕폴더> > jobs.json 뒤에  node ../photo_lines/over_photo.js jobs.json <출력폴더>"""
import json, sys
P = sys.argv[1]
def ko(t, s=''): return f'<span style="font-family:\'Gowun Dodum\';font-weight:400;-webkit-text-stroke:.7px #fff;{s}">{t}</span>'
def sub(*zh, k): return dict(css='left:0;right:0;bottom:252px;text-align:center;line-height:1.36', lines=[[z, 55] for z in zh] + [[ko(k), 37]])
def top(y, *zh, k): return dict(css=f'left:0;right:0;top:{y}px;text-align:center;line-height:1.36', lines=[[z, 55] for z in zh] + [[ko(k), 37]])
COVER = dict(css='left:0;right:0;top:66px;text-align:center;line-height:1.3', lines=[['26岁，我又当学生了', 96], ['还好，不是班里最大的', 60], [ko('26살, 다시 학생이 됐다'), 37]])
J = [
 dict(out='01_教室', photo='b1.jpg', dark='none', blocks=[COVER]),                                          # 형의 원래 글: 「26살인데 대학교에서 맏형 아님 ㅅㄱ 자기합리화 고수」
 dict(out='02_首尔春天', photo='b2.jpg', blocks=[sub('今年春天，我还在首尔', '那时候，中文只会两个词', k='올봄엔 서울, 아는 중국어는 딱 두 단어')]),   # 여기서 궁금하게 하고 6·7·9번에서 답
 dict(out='03_烤肉', photo='b3.jpg', blocks=[sub('和朋友约饭，每次都吃烤肉', k='친구랑 밥 먹으면 매번 고기')]),           # 12/31 사용자가 고른 사진, 「고기」 상자는 지움
 dict(out='04_一个人', photo='b4.jpg', shade=.85, blocks=[sub('没人约的时候，一个人点一大锅', k='약속 없는 날엔 혼자서 한 냄비')]),
 dict(out='05_24小时', photo='b5.jpg', dark='none', blocks=[top(104, '为了这碗汤，饿了24个小时', k='이거 먹으려고 24시간 굶었다')]),   # 원래 글 그대로, 원래 자리(사진 위쪽 빈 벽)
 dict(out='06_好喝', photo='b6.jpg', shade=.9, blocks=[sub('第一个词「好喝」，酒桌上学的', k='첫 번째 단어 「맛있다」는 술자리에서')]),   # 「好喝」 상자는 형이 스토리에 직접 쓴 것
 dict(out='07_好看', photo='b7.jpg', shade=.8, blocks=[dict(css='left:0;right:0;bottom:252px;text-align:center;line-height:1.36', lines=[['第二个词「好看」，逛圣水洞学的', 52], [ko('두 번째 단어 「예쁘다」는 성수동에서'), 37]])]),      # 「好看」도 형이 직접 쓴 것. 圣水洞만 쓰면 모르는 사람은 「성수(聖水) 동굴」로 읽어서 逛(구경하다)을 붙임. 📍위치 상자는 빼지 않기(12/31 사용자) → 자막과 안 겹치게 바로 위로만 옮김(places.py)
 dict(out='08_上海特产', photo='b8.jpg', blocks=[sub('在汉南洞，收到一盒上海特产', '没想到，后来我搬来了中国', k='이걸 받을 땐 중국에서 살 줄 몰랐다')]),
 dict(out='09_成都', photo='b9.jpg', dark='none', blocks=[top(46, '8月，我搬来了成都', '第三个词「微辣」，成都教我的', k='세 번째 단어 「살짝 맵게」는 청두가 가르쳐 줬다')]),
 dict(out='10_你们呢', photo='b10.jpg', shade=.85, blocks=[sub('你们最先学会的韩语', '是哪个词？', k='여러분이 처음 배운 한국어는 뭐예요?')]),
]
for j in J: j['photo'] = f"{P}/{j['photo']}"; j.setdefault('dark', 'bottom')
json.dump(J, sys.stdout, ensure_ascii=False)
