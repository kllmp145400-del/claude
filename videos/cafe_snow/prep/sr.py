# 옷·머리 화질 살리기(형 둘레만, 얼굴·손은 나중에 원래 장면으로 되돌림). python3 sr.py k 번호 번호 ... | python3 sr.py shots <i/n>
import sys,os,time; D=os.environ['BEAUTY']+'/'; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cv2,numpy as np,onnxruntime as ort
so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get('TH','2')); s=ort.InferenceSession(D+'models/sr.onnx',so,providers=['CPUExecutionProvider'])
if sys.argv[1]=='shots':
    import me; a,n=map(int,sys.argv[2].split('/')); J=sorted({(S['k'],i) for S in me.SHOTS.values() for i in S['f']})[a::n]
else: J=[(sys.argv[1],int(i)) for i in sys.argv[2:]]
C={}; T=time.time(); c=0
for k,i in J:
    fn=D+f'cache/sr{k}/{i}.npz'; os.makedirs(os.path.dirname(fn),exist_ok=True)
    if os.path.exists(fn): continue
    if k not in C: C[k]=(np.load(D+f'cache/fu{k}.npy',mmap_mode='r'),np.load(D+f'cache/sm{k}.npy',mmap_mode='r'))
    F,M=C[k]; m=M[i-i%2]>100; ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; x0,x1,y0,y1=max(0,xs[0]-22),min(720,xs[-1]+23),max(0,ys[0]-20),min(1280,ys[-1]+20); im=np.asarray(F[i])[y0:y1,x0:x1]
    o=s.run(None,{'input':cv2.cvtColor(im,cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2,0,1)[None]/255})[0][0].transpose(1,2,0)[...,::-1]; o=cv2.resize((o.clip(0,1)*255).round().astype(np.uint8),(2*(x1-x0),2*(y1-y0)),interpolation=cv2.INTER_AREA); np.savez(fn+'.tmp.npz',x=x0,y=y0,im=o); os.replace(fn+'.tmp.npz',fn); c+=1
print('sr',sys.argv[1:3],c,'장',round(time.time()-T,1),'초')
