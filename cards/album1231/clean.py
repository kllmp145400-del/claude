# 스토리 글자 상자(검정 바탕) 지우기: LaMa로 메우고, 상자 밖은 원본 그대로. 옆과 같은 고운 입자를 얹음
import sys,cv2,numpy as np,onnxruntime as ort,time
A,MODEL=sys.argv[1:3]; only=sys.argv[3].split(',') if len(sys.argv)>3 else None
so=ort.SessionOptions(); so.intra_op_num_threads=2; s=ort.InferenceSession(MODEL,so,providers=['CPUExecutionProvider']); a,k=[i.name for i in s.get_inputs()]
E=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
def boxes(im,rois,grow):
    f=np.zeros(im.shape[:2],np.uint8)
    for x0,y0,x1,y1,mn in rois:
        q=(im[y0:y1,x0:x1].max(-1)<12).astype(np.uint8); q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(q)
        for i in range(1,n):
            if st[i,4]>mn:
                cs,_=cv2.findContours((l==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(f,[c+np.array([[x0,y0]]) for c in cs],-1,1,-1); print('   상자',x0+st[i,0],y0+st[i,1],x0+st[i,0]+st[i,2],y0+st[i,1]+st[i,3])
    return cv2.dilate(f,E(grow))
def fill(im,m,x,y,N):
    c=im[y:y+N,x:x+N]; mm=m[y:y+N,x:x+N]; ci=cv2.resize(c,(512,512),interpolation=cv2.INTER_AREA); mi=(cv2.resize(mm*255,(512,512),interpolation=cv2.INTER_AREA)>8).astype(np.uint8)
    o=s.run(None,{a:(ci[:,:,::-1]/255.).transpose(2,0,1)[None].astype(np.float32),k:mi[None,None].astype(np.float32)})[0][0].transpose(1,2,0); o=o*255 if o.max()<2 else o
    o=cv2.resize(o[:,:,::-1].clip(0,255).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)
    hp=lambda q:q-cv2.GaussianBlur(q,(0,0),1.6); ring=(cv2.dilate(mm,E(40))>0)&(cv2.dilate(mm,E(6))==0); inner=mm>0; g=c.mean(-1); flat=np.abs(hp(g))[ring]; 
    sd_r=np.median(flat)*1.4826; sd_o=np.median(np.abs(hp(o.mean(-1)))[inner])*1.4826; rn=np.random.default_rng(5); t=cv2.GaussianBlur(rn.normal(size=(N,N)),(0,0),.8); t/=t.std(); t*=np.sqrt(max(sd_r**2-sd_o**2,0)); print('   입자: 옆',round(sd_r,2),'메운 곳',round(sd_o,2))
    w=cv2.GaussianBlur(mm.astype(np.float32),(0,0),2.2)[...,None]; w=np.where(cv2.dilate(mm,E(2))[...,None]>0,np.maximum(w,mm[...,None]),0); r=im.copy(); r[y:y+N,x:x+N]=(c*(1-w)+(o+t[...,None])*w).clip(0,255); return r
J={ # 번호: (글자 자리[x0,y0,x1,y1,최소면적]), 넓힘, 창(x,y,N) 여러 개
 '24':([(20,340,1220,800,20000)],8,[(0,0,1179),(0,60,1179)]),
 '25':([(740,220,1110,400,8000),(300,400,910,610,20000)],8,[(171,0,1000)]),
 '18':([(350,1190,900,1370,15000)],8,[(200,860,820),(120,780,1000)]),
 '04':([(250,1070,1000,1360,20000)],8,[(110,720,1000),(0,590,1242)]),
}
for n,(rois,gr,wins) in J.items():
    if only and n not in only: continue
    t0=time.time(); im=cv2.imread(f'{A}/src/{n}.jpg').astype(np.float32); m=boxes(im,rois,gr); cv2.imwrite(f'{A}/m_{n}.png',m*255)
    for i,(x,y,N) in enumerate(wins):
        r=fill(im,m,x,y,N); cv2.imwrite(f'{A}/c_{n}_{i}.png',r.round().astype(np.uint8))
    print(n,'끝',round(time.time()-t0,1),'초')
