# 뽑은 장면마다 얼굴색이 앞뒤와 튀는지: python3 facecol.py s1 s5 ...
import sys,os; D=os.environ['BEAUTY'].rstrip('/')+'/'; os.environ['BEAUTY_CACHE']=D+'cache'; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np,cv2,look,me; cv2.setNumThreads(1); C={}
for n in sys.argv[1:]:
    S=me.SHOTS[n]; c=C.setdefault(S['k'],look.Clip(S['k'])); P=me.path(c,S); v=cv2.VideoCapture(D+f'shots/{n}.mp4'); o=[]; q=[]
    for j,i in enumerate(S['f']):
        ok,im=v.read()
        if not ok: break
        T=P[j].copy(); T[:,2]+=P[j][:,:2]@c.O[i]; s=np.clip(cv2.warpAffine(c.head_mask(i),T,(1080,1920)),0,1)[...,0]>.7
        if s.sum()<400: o.append([np.nan]*3); q.append([np.nan]*3); continue
        ys,xs=np.where(s); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; m=s[y0:y1,x0:x1]; f=lambda g:cv2.cvtColor(g[y0:y1,x0:x1].astype(np.float32)/255,cv2.COLOR_BGR2LAB)[m].mean(0); o.append(f(im)); q.append(f(cv2.warpAffine(np.asarray(c.R[i]),P[j],(1080,1920))))
    o,q=np.array(o),np.array(q); d=np.abs(np.diff(o,axis=0)); print(n,len(o),'장 | 얼굴 밝기·붉기·노랑 평균 보정',np.nanmean(o,0).round(1),'원본',np.nanmean(q,0).round(1),'| 이웃 최대 변화',np.nanmax(d,0).round(1),'자리',[S['f'][int(np.nanargmax(d[:,t]))] for t in range(3)])
