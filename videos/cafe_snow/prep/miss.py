# 딴 모양에서 팔·다리가 통째로 빠진 장면 찾기(앞뒤 장면 모양과 비교). python3 miss.py s1 s2 ... [--fix]
import sys,os; D=os.environ['BEAUTY'].rstrip('/')+'/'; os.environ['BEAUTY_CACHE']=D+'cache'; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np,cv2,look,me; cv2.setNumThreads(1); C={}; fix='--fix' in sys.argv
for n in [a for a in sys.argv[1:] if a[0]!='-']:
    S=me.SHOTS[n]; k=S['k']; c=C.setdefault(k,look.Clip(k)); bad=[]
    for i in range(min(S['f'])-min(S['f'])%2,max(S['f'])+2,2):
        if not c.has(i): continue
        V=[]
        for j in (i-6,i-4,i-2,i+2,i+4,i+6):
            if 0<=j<c.N and c.has(j):
                f=cv2.resize(c.dis.calc(c.gray(i),c.gray(j),None),(720,1280))*2; Y,X=np.mgrid[:1280,:720].astype(np.float32); V.append(cv2.remap(c.SM[j].astype(np.float32),X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR)>128)
        if len(V)<3: continue
        m=np.mean(V,0)>.55; e=cv2.erode((m&~(np.asarray(c.SM[i])>128)).astype(np.uint8),np.ones((7,7),np.uint8)); g=cv2.erode(((np.asarray(c.SM[i])>128)&~(np.mean(V,0)>.45)).astype(np.uint8),np.ones((7,7),np.uint8))
        if e.sum()>250 or g.sum()>400: bad.append((i,int(e.sum()),int(g.sum())))
        if fix and e.sum()>1500: np.save(D+f'cache/sm{k}_{i}_before.npy',np.asarray(c.SM[i])); W=np.load(D+f'cache/sm{k}.npy',mmap_mode='r+'); W[i]=np.maximum(np.asarray(c.SM[i]),(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0)*255).astype(np.uint8)); W.flush(); print('고침',i)
    print(n,'(장면, 빠진 넓이, 잘못 들어간 넓이)',bad)
