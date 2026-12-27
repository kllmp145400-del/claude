"""2배 선명하게(모델 model2/x2.onnx는 저장소에 없음). 4개로 나눠 동시에: for p in 0 1 2 3; do python3 sr2x.py src.png out $p 4 1 & done → out_0~3.npy를 np.maximum으로 합치기. 결과를 natural.py 두 번째 값으로 넣기"""
import sys,time,numpy as np,cv2,onnxruntime as ort
src,out,part,parts=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
im=cv2.imread(src)[:,:,::-1].astype(np.float32)/255
so=ort.SessionOptions(); so.intra_op_num_threads=int(sys.argv[5]) if len(sys.argv)>5 else 1
s=ort.InferenceSession('model2/x2.onnx',so,providers=['CPUExecutionProvider']); i=s.get_inputs()[0]
H,W=im.shape[:2]; k=2; T=104; P=12; o=np.zeros((H*k,W*k,3),np.float32)
x=np.pad(im,((P,T+P),(P,T+P),(0,0)),'reflect'); jobs=[(a,b) for a in range(0,H,T) for b in range(0,W,T)][part::parts]
lim=int(sys.argv[6]) if len(sys.argv)>6 else len(jobs); t=time.time()
for a,b in jobs[:lim]:
    r=s.run(None,{i.name:x[a:a+T+2*P,b:b+T+2*P].transpose(2,0,1)[None]})[0][0].transpose(1,2,0)[P*k:-P*k,P*k:-P*k]
    h=min(T*k,H*k-a*k); w=min(T*k,W*k-b*k); o[a*k:a*k+h,b*k:b*k+w]=r[:h,:w]
print(part,len(jobs),lim,round(time.time()-t,1),flush=True)
if lim==len(jobs): np.save(out+f'_{part}.npy',(o.clip(0,1)*255+.5).astype(np.uint8))
