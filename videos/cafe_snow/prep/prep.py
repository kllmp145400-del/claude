# 모든 장면 준비: matte(사람 분리) / face(얼굴·머리 자리) / fuse(앞뒤 장면 겹쳐 화질 살리기)
import sys,os,time; D=os.environ['BEAUTY']+'/'; sys.path.insert(0,D+'pyd')
import cv2,numpy as np
U=os.environ['CLIPS']+'/'; F={'73':(U+'a4f3e76e-IMG_1373.mp4',612),'74':(U+'1524a244-IMG_1374.mp4',761)}
W,H=720,1280; mode,k=sys.argv[1:3]; path,N=F[k]; T=time.time()
if mode=='raw':
    cv2.setNumThreads(1); c=cv2.VideoCapture(path); m=np.lib.format.open_memmap(D+f'cache/raw{k}.npy','w+',np.uint8,(N,H,W,3)); i=0
    while True:
        ok,im=c.read()
        if not ok: break
        m[i]=im; i+=1
    print(k,'장면',i,N)
elif mode=='matte':
    import onnxruntime as ort; so=ort.SessionOptions(); so.intra_op_num_threads=2; s=ort.InferenceSession(D+'models/rvm.onnx',so,providers=['CPUExecutionProvider'])
    R=np.load(D+f'cache/raw{k}.npy',mmap_mode='r'); m=np.lib.format.open_memmap(D+f'cache/al{k}.npy','w+',np.uint8,(N,H,W)); r=[np.zeros((1,1,1,1),np.float16)]*4; dr=np.array([.4],np.float32)
    for i in list(range(12,0,-1))+list(range(N)):
        x=(R[i][...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].astype(np.float16); o=s.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':dr}); r=o[2:]; m[i]=(o[1][0,0].astype(np.float32)*255).round().clip(0,255)
elif mode=='fuse':
    cv2.setNumThreads(1); a,b=map(int,sys.argv[3:5]); R=np.load(D+f'cache/raw{k}.npy',mmap_mode='r'); m=np.load(D+f'cache/fu{k}.npy',mmap_mode='r+')
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); w,h=W//2,H//2; Y,X=np.mgrid[:H,:W].astype(np.float32); G={}
    def g(i):
        if i not in G: G[i]=cv2.resize(cv2.GaussianBlur(cv2.cvtColor(np.asarray(R[i]),cv2.COLOR_BGR2GRAY),(0,0),1.2),(w,h),interpolation=cv2.INTER_AREA)
        return G[i]
    for i in range(a,min(b,N)):
        ref=R[i].astype(np.float32); acc=ref.copy(); S=np.ones((H,W),np.float32)
        for d in (-4,-3,-2,-1,1,2,3,4):
            j=i+d
            if j<0 or j>=N: continue
            fl=cv2.resize(dis.calc(g(i),g(j),None),(W,H),interpolation=cv2.INTER_LINEAR)*2; q=cv2.remap(R[j],X+fl[...,0],Y+fl[...,1],cv2.INTER_LINEAR if d%2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
            df=cv2.blur(np.abs(q-ref).max(2),(5,5)); v=np.exp(-(df/9)**2/2)*(1-.06*abs(d)); acc+=q*v[...,None]; S+=v
        m[i]=(acc/S[...,None]).round().clip(0,255); G.pop(i-5,None)
elif mode=='face':
    import mediapipe as mp; from mediapipe.tasks.python import vision,BaseOptions; cv2.setNumThreads(1)
    lm=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=D+'models/face.task'),running_mode=vision.RunningMode.IMAGE,num_faces=1,min_face_detection_confidence=.35,min_face_presence_confidence=.35))
    sg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=D+'models/multi.tflite'),running_mode=vision.RunningMode.IMAGE,output_confidence_masks=True,output_category_mask=False))
    FU=np.load(D+f'cache/fu{k}.npy',mmap_mode='r'); A=np.load(D+f'cache/al{k}.npy',mmap_mode='r'); hd=[]; bx=[]
    for i in range(N):                                   # 머리 자리 = 사람 윗부분, 앞뒤로 부드럽게
        al=(A[i]>140).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(al); q=1+st[1:,4].argmax(); m=lab==q; ys=np.where(m.sum(1)>8)[0]; y0,y1=ys.min(),ys.max(); t=m[y0:y0+75]; hd.append((float((t.sum(0)*np.arange(W)).sum()/t.sum()),float(y0),float(y1))); xs=np.where(m[y0+80:].sum(0)>0)[0]; bx.append((xs.min(),xs.max()))
    hd=np.array(hd); ker=cv2.getGaussianKernel(25,5)[:,0]; sm=np.stack([np.convolve(np.pad(hd[:,j],12,'edge'),ker,'valid') for j in range(3)],1); np.savez(D+f'cache/head{k}.npz',raw=hd,sm=sm,bx=np.array(bx))
    P=np.full((N,478,2),np.nan,np.float32); M=np.lib.format.open_memmap(D+f'cache/hm{k}.npy','w+',np.uint8,(N,200,200,3)); O=np.zeros((N,2),np.int32)
    for i in range(N):
        cx,y0=sm[i,:2]; x=int(round(min(max(cx-100,0),W-200))); y=int(round(min(max(y0-45,0),H-200))); O[i]=x,y; c=cv2.cvtColor(cv2.resize(np.asarray(FU[i,y:y+200,x:x+200]),(640,640),interpolation=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB); im=mp.Image(image_format=mp.ImageFormat.SRGB,data=c)
        r=lm.detect(im)
        if r.face_landmarks: P[i]=np.array([(q.x*200+x,q.y*200+y) for q in r.face_landmarks[0]],np.float32)
        s=[q.numpy_view().squeeze() for q in sg.segment(im).confidence_masks]; M[i]=np.dstack([cv2.resize(v.astype(np.float32),(200,200),interpolation=cv2.INTER_AREA)*255 for v in (np.clip(s[2]+s[3],0,1),s[1],s[3])]).round().clip(0,255)
    np.savez(D+f'cache/face{k}.npz',P=P,O=O); ok=~np.isnan(P[:,0,0]); print(k,'얼굴 찾은 장면',int(ok.sum()),'/',N); e=np.flatnonzero(np.diff(np.r_[0,ok.astype(int),0])); print('  구간(초)',[(round(a/60,2),round(b/60,2)) for a,b in zip(e[::2],e[1::2]) if b-a>5])
print(mode,k,sys.argv[3:],round(time.time()-T,1),'초')
