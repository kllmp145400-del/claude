# full.py <원본.mov> <작업폴더> <out.mp4> : 원본 화면 전체(확대·자르기·속도 변경 없음), 자막은 영상 밖 위아래 검은 자리에. 12/24 사용자 결정
import sys,subprocess as sp,json,os,numpy as np,wave
src,d,out=sys.argv[1:4];DUR=16.05
# 귀여운 선물 리뷰(12/24 사용자: 마술 빼기)
C=[(0,2.4,"认真测评一下<br>老师送我的熊猫笔","hook"),(2.4,4.25,"外观：圆圆的，有点可爱",""),
(4.25,5.6,"性格：很听话<br>一直在点头",""),(5.6,7.0,"好像有点太听话了",""),(7.0,8.6,"等等，它想认识你",""),
(8.6,9.95,"<i>안녕!</i><br>安宁＝你好！","ko"),(9.95,11.0,"近看，脸更圆了",""),(11.0,11.9,"啊，它害羞了",""),
(11.9,13.75,"差点忘了<br>它其实是一支笔",""),(13.75,14.95,"可爱：10分<br>舍不得用：100分","hook"),(14.95,99,"帮它起个名字吧","hook")]
SFX=[("1014",4.32,.4),("1014",4.78,.34),("1014",8.62,.45),("1018",11.0,.35)]
if os.path.basename(src).startswith("01cfe35e"):                          # 책갈피+펜 19.3초(펜 부분은 3.285초 뒤로 밀림)
    o=3.285;DUR=19.34;tag="gift2";sh=lambda L:[(round(c[0]+o,3),min(99,round(c[1]+o,3)),*c[2:]) for c in L]
    C=[(0,1.2,"第一个：<b>熊猫书签</b>","hook"),(1.2,2.75,"一只在睡觉<br>一只准备去游泳",""),(2.75,3.95,"只有我，还在上课","fun"),
       (3.95,5.69,"第二个：<b>熊猫笔</b>","hook"),(5.69,7.54,"外观：圆圆的，很可爱",""),(7.54,8.89,"性格：特别听话<br>一直在点头",""),
       (8.89,10.29,"比我上课还认真","fun"),(10.29,11.89,"等等，它过来了……",""),(11.89,13.24,"<i>안녕!</i><br>安宁＝你好！","ko"),
       (13.24,14.29,"朋友，靠太近了","fun"),(14.29,15.19,"它生气走了","fun"),(15.19,17.04,"差点忘了<br>它其实是一支笔",""),
       (17.04,18.24,"可爱：<b>10分</b><br>舍不得用：<b>100分</b>","hook"),(18.24,99,"书签和笔<br>哪个更可爱？","hook")]
    SFX=[("1014",7.6,.4),("1014",8.06,.34),("1014",11.9,.5),("1490",13.6,.3),("1018",18.3,.3)]
else: tag="full"
b=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"build.py")).read()
CSS=b[b.index("CSS='''")+7:b.index("</style>'''")].replace("width:1080px;height:1920px","width:1440px;height:1920px").replace("width:1080px;top:1430px","width:1440px;top:1480px").replace("&display=block","&family=ZCOOL+KuaiLe&display=block").replace("66px/1.38","94px/1.4").replace("size:80px","size:104px").replace("86px","112px")+".t{top:285px;font:400 134px \"ZCOOL KuaiLe\",\"Noto Color Emoji\";letter-spacing:2px}b{color:#9BEB4F;font-weight:900}.fun{font:400 118px/1.35 \"ZCOOL KuaiLe\"}</style>"
JS=b[b.index("const {chromium}"):b.index("await b.close()})()")+len("await b.close()})()")].replace("width:1080","width:1440")
json.dump([CSS+f'<div class="t">认真测评老师的礼物🐼</div><div class="{c[3]}">{c[2]}</div>' for c in C],open(f"{d}/{tag}.json","w"));open(f"{d}/shot.js","w").write(JS)
sp.run(["node",f"{d}/shot.js",d,tag],check=True)
y=np.zeros(int(48000*(DUR+4)))
for f,t,g in SFX:
    a=np.frombuffer(sp.run(["ffmpeg","-v","error","-i",f"{d}/{f}.wav","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32);q=int(t*48000);y[q:q+len(a)]+=a/abs(a).max()*g
w=wave.open(f"{d}/{tag}_sfx.wav","w");w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes());w.close()
base=f"{d}/{tag}_wide.mp4"
if not os.path.exists(base): sp.run(["ffmpeg","-y","-v","error","-i",src,"-vf",("fps=30,scale=1440:-2:flags=lanczos,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,hflip,"
   "pad=1440:1920:0:480:black,setsar=1"),"-c:v","libx264","-crf","11","-preset","veryfast","-c:a","pcm_s16le","-f","mov",base],check=True)
v="[0:v]null[v0];"
for i,c in enumerate(C): v+=f"[v{i}][{i+2}:v]overlay=0:0:enable='gte(t,{c[0]})*lt(t,{c[1]})'[v{i+1}];"
v+="[0:a]highpass=f=130,lowpass=f=9000,afftdn=nr=18:nf=-36:tn=1,volume=3dB[r];[r][1:a]amix=inputs=2:normalize=0:duration=first,volume=7dB,alimiter=limit=0.8:level=disabled,aresample=48000[a]"
sp.run(["ffmpeg","-y","-v","error","-i",base,"-i",f"{d}/{tag}_sfx.wav",*sum([["-i",f"{d}/{tag}_{i}.png"] for i in range(len(C))],[]),"-filter_complex",v,"-map",f"[v{len(C)}]","-map","[a]","-c:v","libx264","-crf","17","-preset","fast","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart","-c:a","aac","-b:a","192k",out],check=True)
