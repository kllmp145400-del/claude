# 손 떨림 재기: 형을 뺀 배경 점들을 따라가서 장면마다 카메라가 얼마나 움직였는지 구함
import os, cv2,numpy as np,sys,time
D=os.environ['BEAUTY']+'/'; cv2.setNumThreads(1); T=time.time()
k=sys.argv[1]; R=np.load(D+f'cache/raw{k}.npy',mmap_mode='r'); A=np.load(D+f'cache/al{k}.npy',mmap_mode='r'); N=len(R)
g=lambda i: cv2.GaussianBlur(cv2.cvtColor(np.asarray(R[i]),cv2.COLOR_BGR2GRAY),(0,0),1.6)
p=g(0); mot=np.zeros((N,4)); bad=0
for i in range(1,N):
    q=g(i); m=(cv2.dilate(np.asarray(A[i-1]),np.ones((25,25),np.uint8))<30).astype(np.uint8)*255; f=cv2.goodFeaturesToTrack(p,260,.01,16,mask=m,blockSize=7)
    n,st,_=cv2.calcOpticalFlowPyrLK(p,q,f,None,winSize=(31,31),maxLevel=3); o=st[:,0]>0; Mx,inl=cv2.estimateAffinePartial2D(f[o],n[o],method=cv2.RANSAC,ransacReprojThreshold=1.5,maxIters=2000)
    if Mx is None or inl.sum()<25: bad+=1; Mx=np.float64([[1,0,0],[0,1,0]])
    c=np.array([360,640,1.]); d=Mx@c-c[:2]; mot[i]=d[0],d[1],np.arctan2(Mx[1,0],Mx[0,0]),np.log(np.hypot(Mx[0,0],Mx[1,0])); p=q
np.save(D+f'cache/cam{k}.npy',mot); s=np.abs(np.diff(mot[1:,:2],axis=0)).mean(); print(k,'못 잰 장면',bad,'떨림(px/장)',round(float(s),2),'전체 움직임',mot.cumsum(0)[-1].round(2).tolist(),round(time.time()-T,1),'초')
