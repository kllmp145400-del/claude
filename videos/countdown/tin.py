import cv2,numpy as np,subprocess as sp
S='/tmp/claude-0/s/417567063970/scratchpad/ny/'
v=cv2.VideoCapture(S+'hq/clean.mov');F=[]
while True:
    ok,im=v.read()
    if not ok: break
    F.append(im)
N=63;x0,y0,x1,y1=553,1452,606,1566   # 스탠드 불빛 + 검은 통
g=lambda i:cv2.cvtColor(F[i],cv2.COLOR_BGR2GRAY)
T0=g(N)[y0:y1,x0:x1];P={N:(x0,y0,1.)}
for rng in (range(N+1,len(F)),range(N-1,-1,-1)):
    x,y,T,bad=x0,y0,T0,0
    for i in rng:
        a,b=max(0,y-14),max(0,x-14);q=cv2.matchTemplate(g(i)[a:y1-y0+y+14,b:x1-x0+x+14],T,cv2.TM_CCOEFF_NORMED);_,c,_,m=cv2.minMaxLoc(q)
        if c<.55:
            bad+=1
            if bad>4: break
            continue
        bad=0;x,y=b+m[0],a+m[1];P[i]=(x,y,c)
        if c>.85: T=g(i)[y:y+y1-y0,x:x+x1-x0]
print('통이 보이는 장면',min(P),'~',max(P),'개수',len(P),'점수 최소',round(min(p[2] for p in P.values()),2))
H,W=F[0].shape[:2];enc=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',S+'hq/clean.mov','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','12','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy',S+'hq/clean2.mov'],stdin=sp.PIPE)
for i,im in enumerate(F):
    if i in P:
        x,y,_=P[i];a,b,c,d=y+74,y+102,x+26,x+52   # 통 오른쪽의 거꾸로 된 흰 글자 자리
        r=im[a:b,c:d].astype(np.float32);f=cv2.GaussianBlur(cv2.erode(r,np.ones((7,7))),(0,0),3);m=np.zeros(r.shape[:2],np.float32);m[3:-3,3:-3]=1;m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]
        im[a:b,c:d]=(r*(1-m)+f*m).round().clip(0,255).astype(np.uint8)
    enc.stdin.write(im.tobytes())
enc.stdin.close();enc.wait()
ks=sorted(P);o=[cv2.resize(F[k][P[k][1]-10:P[k][1]+130,P[k][0]-45:P[k][0]+105],(450,420),interpolation=cv2.INTER_CUBIC) for k in [ks[int(j*(len(ks)-1)/4)] for j in range(5)]]
cv2.imwrite(S+'tin2.jpg',cv2.hconcat(o),[1,92])
