#!/usr/bin/env python3
"""샤오홍슈에 올린 영상의 화면 녹화에서 음악을 꺼내 같은 영상에 붙이기(12/28 사용자 「더우인 영상에 이 음악 넣어서 보내줘」)
python3 music_from_recording.py <화면 녹화.mov> <out.mp4>  — OFF = 녹화에서 영상 소리가 시작하는 때(원래 영상 소리와 겹쳐 맞춰서 잰 값, 이 녹화는 0.3204초)"""
import sys, subprocess as sp, numpy as np
S='/tmp/claude-0/s/417567063970/scratchpad/'; REC=sys.argv[1]; V=S+'snackvs/간식영상_v20.mp4'; OUT=sys.argv[2]; SR=48000; T=11.6; OFF=.3204
def snd(p): return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def lufs(p): r=sp.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rindex('Summary'):]; return float(r.split('I:')[1].split()[0]),float(r.split('Peak:')[1].split()[0])
x=snd(REC); y=snd(V); a=round(OFF*SR); n=round(T*SR); m=x[a:a+n].copy(); m=np.pad(m,((0,n-len(m)),(0,0))); y=np.pad(y,((0,max(0,n-len(y))),(0,0)))[:n]
print('깎인(찌그러진) 소리 표본:',int((np.abs(x)>=.985).sum()),'/',x.size)
# 녹화 안에 원래 영상 소리가 얼마나 들어 있나(2.5kHz 위에서 비교)
def hp(s): F=np.fft.rfft(s.mean(axis=1)); f=np.fft.rfftfreq(len(s),1/SR); F[f<2500]=0; return np.fft.irfft(F,len(s))
hx,hy=hp(m),hp(y); print('녹화 속 원래 소리 크기(1.0=그대로):',round(float((hx*hy).sum()/(hy*hy).sum()),2))
e=np.sqrt((m**2).mean(axis=1)); q=np.where(e>.003)[0]; end=q.max()/SR; print('음악이 끝나는 때:',round(end,3),'시작 0.02초 크기:',round(float(np.abs(m[:960]).max()),3))
fi,fo=round(.008*SR),round(.09*SR); m[:fi]*=np.linspace(0,1,fi)[:,None]; k=round(end*SR); m[k-fo:k]*=(np.cos(np.linspace(0,np.pi,fo))*.5+.5)[:,None]; m[k:]=0
W=S+'snackmusic/mix.wav'
def save(s): sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le',W],input=s.astype(np.float32).tobytes(),check=True)
save(m); I,P=lufs(W); g=-12-I; save(m*10**(g/20)); print('음악 크기',I,'→',lufs(W))
sp.run(['ffmpeg','-y','-v','error','-i',V,'-i',W,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-t',str(T),'-movflags','+faststart',OUT],check=True); print('완성 파일 소리',lufs(OUT))
z=snd(OUT)[:n]; N=1<<21; w=np.fft.rfftfreq(N,1/SR); R=np.fft.rfft(z.mean(axis=1),N)*np.conj(np.fft.rfft(y.mean(axis=1),N)); R=np.where((w>2500)&(w<14000),R/(np.abs(R)+1e-9),0); r=np.fft.irfft(R,N); L=SR; r=np.concatenate([r[-L:],r[:L]]); k=int(np.argmax(np.abs(r))); print('영상과 소리 차이(초):',round((k-L)/SR,4),'선명함',round(float(np.abs(r[k])/np.abs(r).std()),1))
