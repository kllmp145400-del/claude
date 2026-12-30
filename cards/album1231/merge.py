# 형이 글자를 지운 사진(752px)에서 지운 자리만 가져와 큰 원본에 얹기. 나머지는 원본 화소 그대로
import sys,cv2,numpy as np
A=sys.argv[1]; E=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
def member(o,w,out,sig):   # 밖에서 잰 색 차이를 안쪽까지 부드럽게 이어서 맞추기
    d=(o-w)*out[...,None]; f=lambda q,s:cv2.GaussianBlur(q,(0,0),s); acc=None
    num=f(d,sig); den=f(out.astype(np.float32),sig)[...,None]; return w+num/np.maximum(den,1e-3)
def sharp(w,a=.55,s=1.3): return w+a*(w-cv2.GaussianBlur(w,(0,0),s))
# 21: 찌개
o=cv2.imread(f'{A}/src/21.jpg').astype(np.float32); w=cv2.imread(f'{A}/warp_21.png').astype(np.float32); q=(o[560:980,100:1170].max(-1)<12).astype(np.uint8); q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(q); i=1+np.argmax(st[1:,4]); m=np.zeros(o.shape[:2],np.uint8)
cs,_=cv2.findContours((l==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(m,[c+np.array([[100,560]]) for c in cs],-1,1,-1); m=cv2.dilate(m,E(9)); ring=((cv2.dilate(m,E(60))>0)&(m==0)).astype(np.float32)
w2=sharp(member(o,w,ring,45)); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)[...,None]; a=np.where(cv2.erode(m,E(2))[...,None]>0,np.maximum(a,.999),a); a=np.where((o.max(-1)<14)[...,None]&(cv2.dilate(m,E(3))[...,None]>0),1,a); r=o*(1-a)+w2*a; cv2.imwrite(f'{A}/c_21.png',r.clip(0,255).round().astype(np.uint8))
cv2.imwrite(f'{A}/v21.jpg',r[430:1130].clip(0,255),[1,93])
# 23: 뼈해장국(원본 사진은 가운데 띠만, 위아래는 형이 보낸 것)
o=cv2.imread(f'{A}/src/23.jpg').astype(np.float32); w=cv2.imread(f'{A}/warp_23.png').astype(np.float32); H,W=o.shape[:2]
row=np.abs(o[:,200:1000]-np.median(o[1700:1900,200:1000],axis=(0,1))).mean((1,2)); ys=np.where(row>14)[0]; ys=ys[ys>690]; y0,y1=ys.min(),ys.max(); print('원본 사진 자리',y0,y1,W,H)
m=np.zeros((H,W),np.float32); m[y0+6:y1-5]=1; w2=w+cv2.GaussianBlur((o-w)*m[...,None],(0,0),60)/np.maximum(cv2.GaussianBlur(m,(0,0),60)[...,None],.02)*1.0
ramp=np.zeros(H,np.float32); ramp[y0+8:y1-7]=1; yy=np.arange(H,dtype=np.float32)[:,None]; xx=np.arange(W,dtype=np.float32)[None]; lab=np.clip(np.minimum((xx-92)/8,(262-xx)/8),0,1); st=y0+8-6*lab; ln=26-21*lab; ramp=np.minimum(np.clip((yy-st)/ln,0,1),np.clip(((y1-7)-yy)/26,0,1))[...,None].astype(np.float32)   # 병 상표 글자는 원본 그대로
fade=np.clip(1-np.maximum(np.abs(np.arange(H)-(y0+y1)/2)-(y1-y0)/2,0)/90,0,1)[:,None,None]; wc=w*(1-fade)+w2*fade
r=o*ramp+sharp(wc,.4)*(1-ramp); cv2.imwrite(f'{A}/c_23.png',r.clip(0,255).round().astype(np.uint8)); cv2.imwrite(f'{A}/v23.jpg',r[300:1640].clip(0,255),[1,92])
