# 받은 영상이 눌리면서 0.5초마다 밝기가 톡톡 튀는 것을 재기 → cache/gain{k}.npy (장면마다 곱할 값). python3 gain.py 73 74
import os,sys,cv2,numpy as np
D=os.environ['BEAUTY']+'/'; q=4
for k in sys.argv[1:]:
    F=np.load(D+f'cache/fu{k}.npy',mmap_mode='r'); A=np.load(D+f'cache/al{k}.npy',mmap_mode='r'); cam=np.load(D+f'cache/cam{k}.npy'); N=len(F); r=np.zeros((N,3)); p=None
    for i in range(N):
        g=cv2.GaussianBlur(cv2.resize(np.asarray(F[i]),(720//q,1280//q),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),2)+1; m=cv2.dilate(cv2.resize(np.asarray(A[i]),(720//q,1280//q),interpolation=cv2.INTER_AREA),np.ones((9,9),np.uint8))<40
        if p is not None:
            dx,dy,th,ls=cam[i]; z=np.exp(ls); R=z*np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); c=np.array([360.,640.]); t=(c+(dx,dy)-R@c)/q; w=cv2.warpAffine(p[0],np.float32(np.hstack([R,t[:,None]])),(720//q,1280//q),borderMode=cv2.BORDER_REPLICATE); ok=m&p[1]&(g.min(2)>18)&(g.max(2)<235); r[i]=np.median(np.log(g[ok]/w[ok]),0)
        p=(g,m)
    c=r.cumsum(0); s=30; e=int(3*s); K=np.exp(-(np.arange(-e,e+1)/s)**2/2); K/=K.sum(); tr=np.stack([np.convolve(np.pad(c[:,j],e,'reflect',reflect_type='odd'),K,'valid') for j in range(3)],1); G=np.exp(tr-c); np.save(D+f'cache/gain{k}.npy',G.astype(np.float32))
    j=np.argsort(-np.abs(r.mean(1)))[:12]; print(k,'튄 장면',sorted((int(a),round(float(r[a].mean()*100),1)) for a in j),'곱하는 값',G.min(0).round(3),G.max(0).round(3))
