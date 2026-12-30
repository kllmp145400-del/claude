# 고기 사진의 「고기」 상자: LaMa로 모양을 잡고, 기름 반짝임은 바로 옆 철판에서 가져온 진짜 결로
import sys,cv2,numpy as np,onnxruntime as ort
A,MODEL=sys.argv[1:3]; E=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2); im=cv2.imread(f'{A}/src/27.jpg').astype(np.float32); H,W=im.shape[:2]
m=np.zeros((H,W),np.uint8); cv2.rectangle(m,(473,582),(712,737),1,-1); m=cv2.dilate(m,E(7)); s=ort.InferenceSession(MODEL,providers=['CPUExecutionProvider']); a,k=[i.name for i in s.get_inputs()]
def lama(x,y,N):
    c=im[y:y+N,x:x+N]; mm=m[y:y+N,x:x+N]; ci=cv2.resize(c,(512,512),interpolation=cv2.INTER_AREA); mi=(cv2.resize(mm*255,(512,512),interpolation=cv2.INTER_AREA)>8).astype(np.uint8)
    o=s.run(None,{a:(ci[:,:,::-1]/255.).transpose(2,0,1)[None].astype(np.float32),k:mi[None,None].astype(np.float32)})[0][0].transpose(1,2,0); o=o*255 if o.max()<2 else o; r=im.copy(); r[y:y+N,x:x+N]=cv2.resize(o[:,:,::-1].clip(0,255).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC); return r
L=lama(328,400,512); L2=lama(220,300,760)
def blend(r,rad=2.2):
    w=cv2.GaussianBlur(m.astype(np.float32),(0,0),rad)[...,None]; w=np.maximum(w,m[...,None]*.999); w=np.where(cv2.dilate(m,E(2))[...,None]>0,w,0); return im*(1-w)+r*w
np.save(f'{A}/L.npy',L.astype(np.float16)); v=[blend(L),blend(L2)]
cv2.imwrite(f'{A}/v27b.jpg',np.hstack([cv2.resize(q[430:860,300:860].clip(0,255),None,fx=1.6,fy=1.6,interpolation=cv2.INTER_LINEAR) for q in v]),[1,94])
