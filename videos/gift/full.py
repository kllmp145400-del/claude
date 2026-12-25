# full.py <원본.mov> <작업폴더> <out.mp4> : 원본 화면 전체(확대·자르기·속도 변경 없음), 자막은 영상 밖 위아래 검은 자리에. 12/24 사용자 결정
import sys,subprocess as sp,json,os,numpy as np,wave
src,d,out=sys.argv[1:4];DUR=16.05;T="认真测评老师的礼物🐼"
# 귀여운 선물 리뷰(12/24 사용자: 마술 빼기)
C=[(0,2.4,"认真测评一下<br>老师送我的熊猫笔","hook"),(2.4,4.25,"外观：圆圆的，有点可爱",""),
(4.25,5.6,"性格：很听话<br>一直在点头",""),(5.6,7.0,"好像有点太听话了",""),(7.0,8.6,"等等，它想认识你",""),
(8.6,9.95,"<i>안녕!</i><br>安宁＝你好！","ko"),(9.95,11.0,"近看，脸更圆了",""),(11.0,11.9,"啊，它害羞了",""),
(11.9,13.75,"差点忘了<br>它其实是一支笔",""),(13.75,14.95,"可爱：10分<br>舍不得用：100分","hook"),(14.95,99,"帮它起个名字吧","hook")]
SFX=[("1014",4.32,.4),("1014",4.78,.34),("1014",8.62,.45),("1018",11.0,.35)]
if os.path.basename(src).startswith(("01cfe35e","345452cf")):                          # 책갈피+펜 19.3초(펜 부분은 3.285초 뒤로 밀림)
    o=3.285;DUR=19.34;tag="gift2";sh=lambda L:[(round(c[0]+o,3),min(99,round(c[1]+o,3)),*c[2:]) for c in L]
    T="老师送的笔，叫我别学了🐼"   # 12/25 사용자: 키스 농담 재미없음 → 「오늘부터 방학, 같이 놀자」
    C=[(0,2.0,"老师送的书签<br>颜值，夯",""),(2.0,3.95,"可惜今天开始放假<br>看书是不可能看的",""),(3.95,5.85,"还有一支熊猫笔<br>看着挺爱学习的",""),
       (5.85,7.5,"结果一听到放假<br>站都站不稳了",""),(7.5,8.89,"直接开始蹦迪",""),(8.89,10.29,"它在惊叫唤<br>而我，叫金叫焕",""),
       (10.29,11.75,"它凑过来说<br>别学了",""),(11.75,13.45,"같이 놀자（嘎气 诺儿扎）<br>＝一起玩吧",""),(13.45,14.4,"好，听你的",""),
       (14.4,16.05,"哦对，它还能写字<br>放假了，不写",""),(16.05,17.4,"笔夯爆了，学习拉完了",""),(17.4,99,"放假了，在成都玩什么？","")]
    SFX=[]   # 12/25 사용자: 효과음 넣지 않기, 현장 소리만
elif os.path.basename(src).startswith("20675879"):                        # 간식 3봉지 0~19.1초(그 뒤는 책갈피·펜 영상)
    DUR=19.1;tag="snack2";T="认真测评老师的零食🌶️"
    T="锐评老师的零食，屁股慌了🌶️"   # 선생님은 아주 착한 분 → 원망·비꼬기 금지, 놀림은 본인만
    C=[(0,1.9,"저 매운 거 못 먹어요<br>我吃辣的水平，拉完了",""),(1.9,3.35,"老师人太好了，送我三包",""),(3.35,5.35,"第一包，辣条<br>第一个字就在警告我",""),
       (5.35,7.05,"但是老师送的，必须夯",""),(7.05,9.3,"没事，第二包肯定不辣",""),(9.3,10.75,"……火鸡面味",""),
       (10.75,12.75,"没想到，老家也来攻击我<br>给家乡个面子，夯",""),(12.75,14.1,"我的屁股，开始紧张了",""),(14.1,15.2,"第三包，不敢看正面",""),
       (15.2,16.05,"麻辣麻辣",""),(16.05,17.1,"双倍的爱，夯爆了",""),(17.1,99,"求求了，哪包最不辣？","")]
    SFX=[]   # 진짜 봉지 소리만
else: tag="full"
b=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"build.py")).read()
CSS=b[b.index("CSS='''")+7:b.index("</style>'''")].replace("width:1080px;height:1920px","width:1440px;height:1920px").replace("width:1080px;top:1430px","width:1440px;top:1480px").replace("&display=block","&family=ZCOOL+KuaiLe&display=block").replace("66px/1.38","94px/1.4").replace("size:80px","size:104px").replace("86px","112px")+".t{top:285px;font:400 134px \"ZCOOL KuaiLe\",\"Noto Color Emoji\";letter-spacing:2px}b{color:#9BEB4F;font-weight:900}.fun{font:400 118px/1.35 \"ZCOOL KuaiLe\"}</style>"
JS=b[b.index("const {chromium}"):b.index("await b.close()})()")+len("await b.close()})()")].replace("width:1080","width:1440")
CSS=CSS.replace("<style>",'<link rel=stylesheet href="https://cdn.jsdelivr.net/npm/lxgw-wenkai-screen-web/style.css"><style>',1)+"""<style>
div{font:400 88px/1.36 "LXGW WenKai Screen","Noto Color Emoji";letter-spacing:0;text-shadow:none;top:1340px;transform:none}.t{font:400 96px/1.36 "LXGW WenKai Screen","Noto Color Emoji";letter-spacing:0;top:auto;bottom:1478px}</style>"""
json.dump([CSS+f'<div class="t">{T}</div><div class="{c[3]}">{c[2]}</div>' for c in C],open(f"{d}/{tag}.json","w"));open(f"{d}/shot.js","w").write(JS)
sp.run(["node",f"{d}/shot.js",d,tag],check=True)
if not os.path.exists(f"{d}/hit.wav"): sp.run(["ffmpeg","-y","-v","error","-ss","2.99","-t","0.7","-i",f"{d}/566.wav","-af","lowpass=f=2500,afade=t=in:d=0.004,afade=t=out:st=0.25:d=0.45",f"{d}/hit.wav"],check=True)
y=np.zeros(int(48000*(DUR+4)))
for f,t,g in SFX:
    a=np.frombuffer(sp.run(["ffmpeg","-v","error","-i",f"{d}/{f}.wav","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32);q=int(t*48000);y[q:q+len(a)]+=a/abs(a).max()*g
w=wave.open(f"{d}/{tag}_sfx.wav","w");w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes());w.close()
flip="" if tag=="gift2" else "hflip,"   # 12/25 사용자: 펜 영상은 원본 방향 그대로
base=f"{d}/{tag}_wide{'' if flip else '_noflip'}.mp4"
if not os.path.exists(base): sp.run(["ffmpeg","-y","-v","error","-i",src,"-t",str(DUR),"-vf",("fps=30,scale=1440:-2:flags=lanczos,"+("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv," if src.endswith(".mov") else "")+"format=yuv420p,"+flip+
   "pad=1440:1920:0:480:black,setsar=1"),"-c:v","libx264","-crf","11","-preset","veryfast","-c:a","pcm_s16le","-f","mov",base],check=True)
v="[0:v]null[v0];"
for i,c in enumerate(C): v+=f"[v{i}][{i+2}:v]overlay=0:0:enable='gte(t,{c[0]})*lt(t,{c[1]})'[v{i+1}];"
v+="[0:a]highpass=f=130,lowpass=f=9000,afftdn=nr=14:nf=-36:tn=1,volume=3dB[r];[r][1:a]amix=inputs=2:normalize=0:duration=first,volume=7dB,alimiter=limit=0.8:level=disabled,aresample=48000[a]"
sp.run(["ffmpeg","-y","-v","error","-i",base,"-i",f"{d}/{tag}_sfx.wav",*sum([["-i",f"{d}/{tag}_{i}.png"] for i in range(len(C))],[]),"-filter_complex",v,"-map",f"[v{len(C)}]","-map","[a]","-c:v","libx264","-crf","16","-preset","veryfast","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart","-c:a","aac","-b:a","192k",out],check=True)
