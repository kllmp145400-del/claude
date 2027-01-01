#!/usr/bin/env python3
"""올리기 전 점검: 샤오홍슈·더우인에서 제한에 걸릴 수 있는 말 찾기
쓰는 법: python3 tools/check_post.py 글.txt ...   또는   ... | python3 tools/check_post.py
제목(韩国人金叫焕：로 시작하는 줄)은 20자, 태그는 겹침도 같이 봄.
근거: 12/31 샤오홍슈 스시 글(가게 이름 + 지하철 출구 → 추천·검색 제한), 더우인 12/10~12/28 제재 기록."""
import re, sys
RULES = [
    (r'📍', '본문에 위치 줄 → 위치는 앱의 위치 칸에서만 고르기'),
    (r'地铁|号出口|号口|步行\d|\d+楼|路\d+号|\d+号楼', '길 안내·주소 → 「○○附近的一家店」처럼 동네만'),
    (r'地图|导航|复制|网上搜|搜「|搜“|搜索', '찾는 방법 안내(다른 앱으로 보내는 말)'),
    (r'淘宝|天猫|1688|京东|拼多多|美团|大众点评|饿了么|闲鱼|微信|小程序|抖音|小红书|(?<![A-Za-z])[aA][pP][pP](?![A-Za-z])', '앱·플랫폼 이름'),
    (r'团购|优惠|代金券|下单|链接|购买', '판매·할인 말'),
    (r'私信|加我|领资料|预约', '연락하라는 말'),
    (r'(?<!\d)\d{7,}(?!\d)', '긴 숫자(전화번호처럼 보임)'),
    (r'[A-Za-z]{2,}[ _-]?\d|\d[ _-]?[A-Za-z]{2,}', '영어와 숫자가 붙음(1/1 간판 Anne + 1 → 연락처로 오해)'),
    (r'[가-힣][?!.~]?\s*（[\u4e00-\u9fff\s]*[搜查找购买加微薇信号码群店][\u4e00-\u9fff\s]*）', '한자 발음 속 위험한 글자(搜→嗖, 购→够)'),
]
XHS = [(r'[가-힣][?!.~]?\s*（[\u4e00-\u9fff\s]+）', '샤오홍슈 본문엔 한자 발음 괄호를 빼기(1/1 「波内搜」 → 「다른 앱에서 검색」으로 오해). 더우인이면 --dy')]
EVENTS = ['#外国人在中国', '#男生穿搭', '#年度总结', '#跨年', '#跨年夜', '#跨年要有仪式感']  # 샤오홍슈 「이벤트 주제」 태그(캡처로 확인된 것)
DY = '--dy' in sys.argv
if DY: sys.argv.remove('--dy')
else: RULES += XHS
def check(name, text):
    bad = 0
    for n, line in enumerate(text.splitlines(), 1):
        for pat, why in RULES:
            m = re.search(pat, line)
            if m:
                bad += 1; print(f'  ✗ {name}:{n} 「{m.group(0)}」 {why}\n      {line.strip()[:70]}')
        if line.startswith('韩国人金叫焕：'):
            size = sum(2 if ord(c) > 0x1F000 or c in '⭐❄✍️' and c != '️' else (0 if c == '️' else 1) for c in line.strip())
            if size > 20: bad += 1; print(f'  ✗ {name}:{n} 제목 {size}자(20자까지)')
        tags = re.findall(r'#\S+', line)
        ev = [t for t in tags if t in EVENTS]
        if not DY and len(ev) > 1: bad += 1; print(f'  ✗ {name}:{n} 이벤트 태그 {len(ev)}개(1개만, 1/9까지 시험): {" ".join(ev)}')
        if len(tags) != len(set(tags)): bad += 1; print(f'  ✗ {name}:{n} 같은 태그가 두 번')
    print(('✅ 목록에 있는 말은 없음' if not bad else f'❌ {bad}곳') + f' : {name}')
    return bad
if __name__ == '__main__':
    src = [(p, open(p, encoding='utf-8').read()) for p in sys.argv[1:]] or [('글', sys.stdin.read())]
    sys.exit(1 if sum(check(*s) for s in src) else 0)
