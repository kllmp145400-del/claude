#!/usr/bin/env python3
"""일 1/3 샤오홍슈 점심 「首尔人喝酒去这5个地方」 사진 10장(1080x1440). 형이 스토리에 붙인 📍위치 상자는 그대로 두고, 자막은 음식과 상자를 피해 맨 아래(샤오홍슈 전용이라 아래쪽을 써도 됨).
python3 -I build.py <원본폴더> <작업폴더> 뒤에  node ../photo_lines/over_photo.js <작업폴더>/jobs.json <출력폴더>"""
import sys, json, cv2
S, O = sys.argv[1], sys.argv[2]
def ko(t): return f'<span style="font-family:\'Gowun Dodum\';font-weight:400;-webkit-text-stroke:.7px #fff">{t}</span>'
def low(place, dish, k, *more): return dict(css='left:0;right:0;bottom:58px;text-align:center;line-height:1.34', lines=[[place, 70], [dish, 52]] + [[m, 52] for m in more] + [[ko(k), 36]])
# (원본 번호, 위에서 자를 높이, 이름, 어둡게, 자막)
P = [
 ('18', 0,   '01_封面',   'top',    dict(css='left:0;right:0;top:58px;text-align:center;line-height:1.24', lines=[['首尔人喝酒', 104], ['去这5个地方', 104], [ko('서울 사람들이 술 마시러 가는 동네 5곳'), 36]])),
 ('12', 250, '02_芳荑洞', 'low', low('1 芳荑洞', '第一场烤五花肉，第二场炸鸡', '방이동 · 1차는 삼겹살, 2차는 치킨')),
 ('32', 0,   '03_梨泰院', 'bottom', low('2 梨泰院', '天黑以后才热闹', '이태원 · 해가 져야 시작되는 동네')),          # 이태원에서 「사람이 많아 못 걷는다」는 말은 쓰지 않기(2022년 사고)
 ('09', 230, '04_生拌牛肉', 'low', low('2 梨泰院', '生拌牛肉，中间一个生蛋黄', '이태원 · 육회에 노른자 하나')),
 ('06', 370, '05_炒牛肉', 'low', low('2 梨泰院', '炒牛肉，配米饭', '이태원 · 소고기볶음에 밥')),
 ('35', 150, '06_饺子火锅', 'low', low('2 梨泰院', '饺子火锅，汤里还有牛肉', '이태원 · 만두전골, 국물 속에 소고기')),
 ('07', 60,  '07_脊骨土豆汤', 'low', low('3 钟路', '脊骨土豆汤，撒满苏子粉', '종로 · 감자탕에 들깻가루 듬뿍')),
 ('04', 552, '08_广藏市场', 'low', low('3 钟路', '广藏市场，排队的是糯米麻花', '광장시장 · 줄 선 집은 찹쌀꽈배기')),
 ('08', 330, '09_豆腐泡菜', 'low', low('4 龙山', '炒泡菜配豆腐', '용산 · 두부김치')),
 ('15', 250, '10_江南',   'low', low('5 江南', '炭火烤牛肉，哪家店我忘了', '강남 어딘가 · 여러분은 술 마실 때 뭘 제일 좋아해요?', '你们喝酒，最爱配什么菜？')),
]
J = []
for n, y, name, dark, b in P:
    im = cv2.imread(f'{S}/{n}.jpg'); w = im.shape[1]; h = round(w * 4 / 3); y = min(y, im.shape[0] - h)
    cv2.imwrite(f'{O}/{name}.png', cv2.resize(im[y:y+h], (1080, 1440), interpolation=cv2.INTER_AREA)); J.append(dict(out=name, photo=f'{O}/{name}.png', dark=dark, app='xhs', blocks=[b]))
json.dump(J, open(f'{O}/jobs.json', 'w'), ensure_ascii=False)
