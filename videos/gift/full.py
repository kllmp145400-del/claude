# full.py <원본.mov> <작업폴더> <out.mp4> : 원본을 자르지 않고(속도 그대로) 자막·효과음만 얹기. 12/24 사용자 결정
import sys,subprocess as sp,json,os,numpy as np,wave
src,d,out=sys.argv[1:4];DUR=16.05
# 귀여운 선물 리뷰(12/24 사용자: 마술 빼기)
C=[(0,2.4,"认真测评一下<br>老师送我的熊猫笔","hook"),(2.4,4.25,"外观：圆圆的，有点可爱",""),
(4.25,5.6,"性格：很听话<br>一直在点头",""),(5.6,7.0,"好像有点太听话了",""),(7.0,8.6,"等等，它想认识你",""),
(8.6,9.95,"<i>안녕!</i><br>安宁＝你好！","ko"),(9.95,11.0,"近看，脸更圆了",""),(11.0,11.9,"啊，它害羞了",""),
(11.9,13.75,"差点忘了<br>它其实是一支笔",""),(13.75,14.95,"可爱：10分<br>舍不得用：100分","hook"),(14.95,99,"帮它起个名字吧","hook")]
SFX=[("1014",4.32,.4),("1014",4.78,.34),("1014",8.62,.45),("1018",11.0,.35)]
K=[(0,650),(.45,650),(.95,715),(2.4,690),(4.25,570),(5.5,520),(6.9,385),(8.3,270),(8.85,400),(9.95,385),(11.02,450),(11.95,650),(12.6,650),(13.8,690),(17,700)]
if os.path.basename(src).startswith("01cfe35e"):                          # 책갈피+펜 19.3초(펜 부분은 3.285초 뒤로 밀림)
    o=3.285;DUR=19.34;tag="gift2";sh=lambda L:[(round(c[0]+o,3),min(99,round(c[1]+o,3)),*c[2:]) for c in L]
    C=[(0,1.45,"认真测评老师的礼物","hook up"),(1.45,2.75,"熊猫书签：一只在睡觉<br>一只准备去游泳","up"),(2.75,3.95,"只有我在上课",""),
       (3.95,2.4+o,"第二个：熊猫笔","hook")]+sh(C[1:-1])+[(14.95+o,99,"书签和笔<br>哪个更可爱？","hook")]
    SFX=[(f,t+o,g) for f,t,g in SFX];K=[(0,790),(2.2,790),(2.8,650)]+[(round(a+o,3),x) for a,x in K[1:]]
else: tag="full"
b=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"build.py")).read()
CSS=b[b.index("CSS='''")+7:b.index("</style>'''")]+".up{top:820px}</style>"  # 자막 모양은 build.py와 같게
JS=b[b.index("const {chromium}"):b.index("await b.close()})()")+len("await b.close()})()")]
json.dump([CSS+f'<div class="{c[3]}">{c[2]}</div>' for c in C],open(f"{d}/{tag}.json","w"));open(f"{d}/shot.js","w").write(JS)
sp.run(["node",f"{d}/shot.js",d,tag],check=True)
R=1920/1080;e=f"{K[-1][1]*R:.1f}"
for (a,x0),(z,x1) in reversed(list(zip(K,K[1:]))):                      # 부드럽게 출발·정지하는 좌우 이동
    u=f"((t-{a})/{z-a:.3f})";e=f"if(lt(t,{z}),{x0*R:.1f}+({(x1-x0)*R:.1f})*{u}*{u}*(3-2*{u}),{e})"
y=np.zeros(int(48000*(DUR+4)))
for f,t,g in SFX:
    a=np.frombuffer(sp.run(["ffmpeg","-v","error","-i",f"{d}/{f}.wav","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32);q=int(t*48000);y[q:q+len(a)]+=a/abs(a).max()*g
w=wave.open(f"{d}/{tag}_sfx.wav","w");w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes());w.close()
base=f"{d}/{tag}_base.mp4"
if not os.path.exists(base): sp.run(["ffmpeg","-y","-v","error","-i",src,"-vf",("fps=30,scale=-2:1920:flags=lanczos,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,hflip,"
   f"crop=1080:1920:'{e}':0,unsharp=5:5:0.3,setsar=1"),"-c:v","libx264","-crf","11","-preset","veryfast","-c:a","pcm_s16le","-f","mov",base],check=True)
v="[0:v]null[v0];"
for i,c in enumerate(C): v+=f"[v{i}][{i+2}:v]overlay=0:0:enable='gte(t,{c[0]})*lt(t,{c[1]})'[v{i+1}];"
v+="[0:a]highpass=f=130,lowpass=f=9000,afftdn=nr=18:nf=-36:tn=1,volume=3dB[r];[r][1:a]amix=inputs=2:normalize=0:duration=first,volume=7dB,alimiter=limit=0.8:level=disabled,aresample=48000[a]"
sp.run(["ffmpeg","-y","-v","error","-i",base,"-i",f"{d}/{tag}_sfx.wav",*sum([["-i",f"{d}/{tag}_{i}.png"] for i in range(len(C))],[]),"-filter_complex",v,"-map",f"[v{len(C)}]","-map","[a]","-c:v","libx264","-crf","17","-preset","fast","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart","-c:a","aac","-b:a","192k",out],check=True)
