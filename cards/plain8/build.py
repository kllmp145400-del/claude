#!/usr/bin/env python3
"""담백한 목록 카드(1080x1440, 진한 바탕, 중요한 줄은 y 1190 위). python3 build.py <출력폴더>
跨年8句(새해) · 四川话8句(예비) · 10件事(1/1 손글씨가 늦을 때)"""
import sys, os, json, subprocess
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
NY = [
 ('发给长辈', '新年快乐', '새해 복 많이 받으세요', '赛嘿 崩 马尼 吧德赛哟'),
 ('发给同事', '今年辛苦了', '올해 고생 많았어요', '哦类 购森 马那搜哟'),
 ('发给老师', '明年也请多多关照', '내년에도 잘 부탁드려요', '奈妞内豆 扎儿 布他可 特留哟'),
 ('发给爸妈', '健康最重要', '건강이 최고야', '共刚伊 崔购呀'),
 ('发给很累的朋友', '一切都会好的', '다 잘될 거야', '他 扎堆儿 勾呀'),
 ('发给闺蜜', '我们一起发财吧', '우리 부자 되자', '乌里 布扎 对扎'),
 ('发给好久没见的人', '明年多见面吧', '내년엔 더 자주 보자', '奈妞嫩 透 扎朱 波扎'),
 ('发给喜欢的人', '你的新年愿望是什么', '새해 소원이 뭐야?', '赛嘿 搜我你 莫呀'),
]
SC = [
 ('很好、很舒服', '巴适', '딱 좋아', '大 走啊'),
 ('好的', '要得', '알았어', '阿拉搜'),
 ('什么', '啥子', '뭐라고?', '莫拉购'),
 ('别大喊大叫', '莫惊叫唤', '소리 지르지 마', '搜里 基路基 马'),
 ('便宜', '相因', '싸다', '撒他'),
 ('傻瓜', '瓜娃子', '바보야', '巴波呀'),
 ('加油', '雄起', '힘내', '嘿母奈'),
 ('谈恋爱吧', '耍朋友嘛', '우리 연애하자', '乌里 油奶哈扎'),
]
TEN = ['学好中文', '学会吃辣', '去采耳', '在公园喝茶、打麻将', '去看大熊猫', '去看川剧变脸', '学会说四川话', '去看雪山', '交很多朋友', '找到女朋友']
CSS = """@import url('https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css');
@import url('https://fonts.googleapis.com/css2?family=Gowun+Dodum&display=swap');
*{margin:0;box-sizing:border-box}body{width:1080px;height:1440px;background:#1b1a19;color:#fff;font:400 36px/1.3 'LXGW WenKai Screen';padding:72px 60px 0}
h1{font:400 74px/1.2 'LXGW WenKai Screen';text-align:center;margin-bottom:34px}
.r{display:flex;align-items:center;height:116px;border-top:1.5px solid #46423e}.r:nth-last-child(2),.t .r:last-child{border-bottom:1.5px solid #46423e}
i{font-style:normal;width:52px;color:#a59d93;font-size:38px}.l{width:392px}.k{flex:1}
b{display:block;font-weight:400;font-size:41px;white-space:nowrap}.k b{font-family:'Gowun Dodum';font-size:44px}
s{display:block;text-decoration:none;color:#b9b0a5;font-size:29px;white-space:nowrap;margin-top:3px}
.sub{text-align:center;font-size:40px;color:#b9b0a5;margin:-22px 0 28px}.sg{position:absolute;left:0;right:0;top:1290px;text-align:center;font-size:44px;color:#b9b0a5}.t p{text-align:center;font-size:42px;color:#b9b0a5;margin-bottom:14px}.t h1{margin-bottom:30px}.t .r{height:83px}.t i{width:90px;padding-left:20px;font-size:42px}.t b{font-size:50px}"""
SIGN = '<div class=sg>—金叫焕—</div>'     # 손글씨 글과 같은 서명(더우인에서 가려져도 되는 자리)
def eight(title, sub, R):
    return f"<h1>{title}</h1><div class=sub>{sub}</div>" + ''.join(f"<div class=r><i>{n}</i><div class=l><b>{cn}</b><s>{who}</s></div><div class=k><b>{ko}</b><s>{py}</s></div></div>" for n, (who, cn, ko, py) in enumerate(R, 1)) + SIGN
pages = {'跨年8句': eight('新年快乐，韩语怎么说', '跨年夜可以发这8句', NY), '四川话8句': eight('这些四川话，韩语怎么说', '来成都4个月，学到的8句', SC),
 '10件事_预备': '<div class=t><p>圣诞老人没有给我回信，所以我自己写</p><h1>我想在成都做的10件事</h1>' + ''.join(f"<div class=r><i>{n}</i><b>{t}</b></div>" for n, t in enumerate(TEN, 1)) + '</div>' + SIGN}
json.dump([{'out': f'{OUT}/{k}.jpg', 'html': f'<style>{CSS}</style>{v}'} for k, v in pages.items()], open(f'{OUT}/jobs.json', 'w'))
subprocess.run(['node', '-e', """
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const j of JSON.parse(fs.readFileSync(process.argv[1]))){await p.setContent(j.html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
if(!await p.evaluate(()=>document.fonts.check("40px 'LXGW WenKai Screen'",'跨年')))throw 'font';
console.log(j.out.split('/').pop(), await p.evaluate(()=>Math.round([...document.querySelectorAll('.r')].pop().getBoundingClientRect().bottom)));
await p.screenshot({path:j.out,type:'jpeg',quality:95});}await b.close()})()""", f'{OUT}/jobs.json'], check=True)
