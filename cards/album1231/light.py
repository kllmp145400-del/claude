# 교실 천장: 글자 상자에 반쯤 가려졌던 왼쪽 둘째 등을 옆 등 모양 그대로 이어 그리기
import sys,cv2,numpy as np
A=sys.argv[1]; r=cv2.imread(f'{A}/c_24_1.png').astype(np.float32); o=cv2.imread(f'{A}/src/24.jpg').astype(np.float32); H,W=r.shape[:2]
y0,y1=545,616; band=r.copy(); t=((np.arange(y0,y1)-y0)/(y1-y0))[:,None,None]; up=cv2.GaussianBlur(r,(0,0),6)[y0-8]; dn=cv2.GaussianBlur(r,(0,0),6)[y1+8]; clean=up[None]*(1-t)+dn[None]*t
nz=(r-cv2.GaussianBlur(r,(0,0),1.6))[440:440+(y1-y0),420:760]; nz=np.concatenate([nz,nz[:,::-1],nz,nz[:,::-1]],1)[:,:W]; cl=band.copy(); cl[y0:y1]=clean+nz; m=np.zeros((H,W),np.float32); cv2.rectangle(m,(96,y0+4),(330,y1-4),1,-1); m=cv2.GaussianBlur(m,(0,0),7)[...,None]; r=r*(1-m)+cl*m
sq=np.float32([[160.6,672],[264,672],[280,697],[187.5,697]]); dq=np.float32([[22,558],[191,558],[222,599],[75,599]]); M=cv2.getPerspectiveTransform(sq,dq); L=cv2.warpPerspective(o,M,(W,H),flags=cv2.INTER_CUBIC); pm=np.zeros((H,W),np.float32); cv2.fillConvexPoly(pm,np.float32([[154,667],[268,667],[287,702],[184,702]]).round().astype(np.int32),1); pm=cv2.warpPerspective(cv2.GaussianBlur(pm,(0,0),1.6),M,(W,H)); 
base=cv2.GaussianBlur(o,(0,0),3)[660,225]; bg=cv2.GaussianBlur(r,(0,0),12); L2=L+(bg-base)*np.clip(1-(L.mean(-1,keepdims=True)-base.mean())/60,0,1); pm=pm[...,None]; keep=np.zeros((H,W),np.float32); keep[:,:34]=1; keep=cv2.GaussianBlur(keep,(0,0),4)[...,None]; r2=r*(1-pm)+L2*pm; f=o*keep+r2*(1-keep); f[:350]=r[:350]; f[720:]=o[720:]
ab=np.zeros((H,W),np.uint8); q=(o[340:800,20:1160].max(-1)<12); 
f=np.where((np.arange(H)[:,None,None]<720)&(np.arange(W)[None,:,None]<340)&(np.arange(H)[:,None,None]>535)&(np.arange(H)[:,None,None]<626),f,r if False else cv2.imread(f'{A}/c_24_1.png').astype(np.float32))
cv2.imwrite(f'{A}/f_24.png',f.clip(0,255).round().astype(np.uint8)); cv2.imwrite(f'{A}/v24b.jpg',cv2.resize(f[330:760,0:700].clip(0,255).astype(np.uint8),None,fx=1.8,fy=1.8,interpolation=cv2.INTER_LINEAR),[1,93])
