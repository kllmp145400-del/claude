# 「고기」 상자 자리: LaMa로 잡은 밝기를 길잡이로 두고, 바로 옆 철판의 진짜 조각을 이어 붙이기(기름 반짝임이 진짜 사진 결)
import sys,cv2,numpy as np
A=sys.argv[1]; im=cv2.imread(f'{A}/src/27.jpg').astype(np.float32); L=np.load(f'{A}/L.npy').astype(np.float32); H,W=im.shape[:2]; E=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
m=np.zeros((H,W),np.uint8); cv2.rectangle(m,(473,582),(712,737),1,-1); m=cv2.dilate(m,E(7))
x0,y0,x1,y1=452,562,736,762; B,O=30,12; st=B-O
src=np.ones((H,W),np.uint8); src[m>0]=0; r=im[...,2]-im[...,1]; meat=cv2.dilate(((cv2.GaussianBlur(r,(0,0),4)>26)|(cv2.GaussianBlur(im.mean(-1),(0,0),9)>120)).astype(np.uint8),E(12)); src[meat>0]=0; src[:480]=0; src[880:]=0; src[:,:330]=0; src[:,1040:]=0
ok=cv2.erode(src,np.ones((B,B),np.uint8),anchor=(0,0),borderValue=0)>0; print('가져올 자리',int(ok.sum()))
out=L.copy(); out[m==0]=im[m==0]; g=cv2.GaussianBlur(L.mean(-1),(0,0),7); G=cv2.GaussianBlur(im.mean(-1),(0,0),7); filled=(m==0); rng=np.random.default_rng(4)
face=np.zeros((H,W),np.uint8); cv2.fillPoly(face,[np.array([[440,540],[588,548],[592,612],[580,660],[520,672],[452,660]],np.int32)],1)   # 고기 앞면은 LaMa 그대로
ys,xs=np.where(ok); 
for y in range(y0,y1,st):
    for x in range(x0,x1,st):
        t=out[y:y+B,x:x+B]; f=filled[y:y+B,x:x+B]
        if f.all(): continue
        w=f.astype(np.float32); k=rng.choice(len(ys),6000,replace=False); cy,cx=ys[k],xs[k]; ii=cy[:,None,None]+np.arange(B)[None,:,None]; jj=cx[:,None,None]+np.arange(B)[None,None,:]; P=im[ii,jj]
        e=(((P-t[None])**2).mean(-1)*w).sum((1,2))/max(w.sum(),1); e2=((G[ii,jj]-g[y:y+B,x:x+B][None])**2).mean((1,2)); j=int(np.argmin(e+1.6*e2)); p=P[j]
        d=((p-t)**2).sum(-1)*w; a=np.ones((B,B),np.float32)
        def cut(D,ax):
            D=D if ax==0 else D.T; C=D[:,:O].copy()
            for i in range(1,B): q=np.pad(C[i-1],1,constant_values=1e18); C[i]+=np.minimum(np.minimum(q[:-2],q[1:-1]),q[2:])
            s=int(np.argmin(C[-1])); M=np.ones((B,B),np.float32)
            for i in range(B-1,-1,-1):
                M[i,:s]=0; 
                if i: lo=max(0,s-1); s=lo+int(np.argmin(C[i-1][lo:min(O,s+2)]))
            return M if ax==0 else M.T
        if f[:,:O].all(): a=np.minimum(a,cut(d,0))
        if f[:O].all(): a=np.minimum(a,cut(d,1))
        orig=(m[y:y+B,x:x+B]==0); a=np.where(orig,0,np.where(f,a,1)); a=cv2.GaussianBlur(a,(0,0),.9); a=np.where(orig,0,a)[...,None]; out[y:y+B,x:x+B]=t*(1-a)+p*a; filled[y:y+B,x:x+B]=True
fm=cv2.GaussianBlur(face.astype(np.float32),(0,0),6)[...,None]; out=out*(1-fm)+L*fm; w=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]; w=np.where(cv2.dilate(m,E(1))[...,None]>0,np.maximum(w,m[...,None]),0); res=im*(1-w)+out*w
cv2.imwrite(f'{A}/c_27.png',res.clip(0,255).round().astype(np.uint8)); cv2.imwrite(f'{A}/v27c.jpg',cv2.resize(res[430:860,300:860].clip(0,255).astype(np.uint8),None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR),[1,94])
