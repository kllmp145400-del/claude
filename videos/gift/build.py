# build.py snack|pen|review 원본 작업폴더 결과.mp4
import subprocess as sp,sys,json
from concurrent.futures import ThreadPoolExecutor
import plan
k,src,d,out=sys.argv[1:5];S=getattr(plan,k.upper())
import numpy as np,wave
H=int(sp.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=height","-of","csv=p=0",src],capture_output=True,text=True).stdout.strip().strip(","));f=H/1080
CSS='''<meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700;900&family=Noto+Sans+KR:wght@700;900&display=block" rel="stylesheet"><style>
*{margin:0}body{width:1080px;height:1920px;background:transparent}div{position:absolute;left:0;width:1080px;top:1430px;transform:translateY(-50%);text-align:center;
font:700 66px/1.38 "Noto Sans SC","Noto Sans KR";letter-spacing:1px;color:#fff;text-shadow:0 0 4px rgba(0,0,0,.95),0 0 9px rgba(0,0,0,.85),0 3px 22px rgba(0,0,0,.75)}
.hook{font-weight:900;font-size:80px;line-height:1.32}.ko i{font-style:normal;font-weight:900;font-size:86px;font-family:"Noto Sans KR"}.ko{line-height:1.45}</style>'''
json.dump([CSS+f'<div class="{s[6]}">{s[5]}</div>' for s in S],open(f"{d}/{k}.json","w"))
open(f"{d}/shot.js","w").write('''const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();const S=JSON.parse(fs.readFileSync(process.argv[2]+'/'+process.argv[3]+'.json'));
await Promise.all(S.map(async(h,i)=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(h,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${process.argv[2]}/${process.argv[3]}_${i}.png`,omitBackground:true});await p.close()}));await b.close()})()''')
sp.run(["node",f"{d}/shot.js",d,k],check=True)
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p," if src.endswith(".mov") else ""
def seg(i):
    a,b,v,x0,x1,*_=S[i];L=b-a;D=L/v;w=2*round(H*9/32)
    vf=(f"[0:v]{TM}hflip,crop={w}:{H}:'{x0*f}+({(x1-x0)*f})*t/{L}':0,scale=1080:1920:flags=lanczos,unsharp=5:5:{0.3 if TM else 0.6},setpts=PTS/{v},fps=30,setsar=1[v];[v][1:v]overlay=0:0[o];"
        f"[0:a]aresample=48000{f',atempo={v**.5:.6f},atempo={v**.5:.6f}' if v<1 else ''},afade=t=in:d=0.012,afade=t=out:st={D-.05}:d=0.012,apad[a]")
    sp.run(["ffmpeg","-y","-v","error","-ss",str(a),"-t",str(L),"-i",src,"-i",f"{d}/{k}_{i}.png","-filter_complex",vf,"-map","[o]","-map","[a]","-t",f"{D:.3f}","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","pcm_s16le",f"{d}/{k}_{i}.mov"],check=True)
with ThreadPoolExecutor(3) as e:list(e.map(seg,range(len(S))))
tot=sum(round((s[1]-s[0])/s[2],3) for s in S);y=np.zeros(int(48000*(tot+3)));T=0
for s in S:
    for f0,t,g,p in s[7]:
        a=np.frombuffer(sp.run(["ffmpeg","-v","error","-i",f"{d}/{f0}.wav","-af",f"aresample=48000,asetrate={int(48000*p)},aresample=48000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
        q=int((T+t)*48000);y[q:q+len(a)]+=a/abs(a).max()*g
    T+=round((s[1]-s[0])/s[2],3)
w=wave.open(f"{d}/{k}_sfx.wav","w");w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(y[:int(tot*48000)],-1,1)*32000).astype(np.int16).tobytes());w.close()
open(f"{d}/{k}.txt","w").write("".join(f"file '{d}/{k}_{i}.mov'\n" for i in range(len(S))))
sp.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"{d}/{k}.txt","-i",f"{d}/{k}_sfx.wav","-filter_complex","[0:a]highpass=f=130,lowpass=f=9000,afftdn=nr=18:nf=-36:tn=1,volume=3dB[r];[1:a]aresample=48000,apad[x];[r][x]amix=inputs=2:normalize=0:duration=first,volume=7dB,alimiter=limit=0.8:level=disabled,aresample=48000[a]","-map","0:v","-map","[a]","-c:v","libx264","-crf","17","-preset","fast","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart","-c:a","aac","-b:a","192k",out],check=True)
