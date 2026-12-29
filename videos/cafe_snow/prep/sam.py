# 형 모양을 또렷하게 따기(짝수 장면). python3 sam.py k 시작 끝
import sys,os,time; D=os.environ['BEAUTY']+'/'; sys.path.insert(0,D+'pyd')
import cv2,numpy as np,onnxruntime as ort,mediapipe as mp,os
from mediapipe.tasks.python import vision,BaseOptions
k,a,b,step=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); cv2.setNumThreads(1); so=ort.SessionOptions(); so.intra_op_num_threads=2
E=ort.InferenceSession(D+'models/sam/vision_encoder.onnx',so,providers=['CPUExecutionProvider']); P=ort.InferenceSession(D+'models/sam/prompt_encoder_mask_decoder.onnx',so,providers=['CPUExecutionProvider'])
pl=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=D+'models/pose.task'),running_mode=vision.RunningMode.IMAGE,min_pose_detection_confidence=.3))
F=np.load(D+f'cache/fu{k}.npy',mmap_mode='r'); AL=np.load(D+f'cache/al{k}.npy',mmap_mode='r'); H=np.load(D+f'cache/head{k}.npz')['sm']; N=len(F); fn=D+f'cache/sm{k}.npy'
M=np.load(fn,mmap_mode='r+'); prev=None; T0=time.time(); nop=0
for i in range(a,min(b,N),step):
    if M[i,::20,::20].any(): prev=np.asarray(M[i])>128; continue
    cx,y0,y1=H[i]; S=int(max((y1-y0)*1.16,600)); s=min(720,S); x=int(np.clip(cx-s/2,0,720-s)); y=int(np.clip((y0+y1)/2-S/2,0,1280-S)); c=np.asarray(F[i])[y:y+S,x:x+s]; pad=np.zeros((S,S,3),np.uint8); pad[:,:s]=c; r=cv2.resize(pad,(1024,1024),interpolation=cv2.INTER_CUBIC); z=1024/S
    q=pl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(r,cv2.COLOR_BGR2RGB))).pose_landmarks
    if q:
        L=np.array([(p.x*1024,p.y*1024) for p in q[0]]); mid=lambda u,v,w=.5: L[u]*(1-w)+L[v]*w; sh,hp=mid(11,12),mid(23,24); pts=np.array([L[0],sh,sh*.5+hp*.5,hp,mid(11,23),mid(12,24)]+[mid(u,v) for u,v in ((23,25),(24,26),(25,27),(26,28),(11,13),(12,14),(13,15),(14,16))])
    else: nop+=1; h=y1-y0; pts=np.array([((cx-x)*z,(y0+f*h-y)*z) for f in (.05,.22,.35,.46)])
    al=cv2.resize(cv2.copyMakeBorder(np.asarray(AL[i])[y:y+S,x:x+s],0,0,0,S-s,cv2.BORDER_CONSTANT,value=0),(1024,1024)); ok=[al[int(np.clip(v,0,1023)),int(np.clip(u,0,1023))]>120 for u,v in pts]; pts=pts[ok] if sum(ok)>=3 else pts
    X=((r[...,::-1].astype(np.float32)/255-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32); em=E.run(None,{'pixel_values':X})
    o=P.run(None,{'input_points':pts[None,None].astype(np.float32),'input_labels':np.ones((1,1,len(pts)),np.int64),'input_boxes':np.zeros((1,0,4),np.float32),'image_embeddings.0':em[0],'image_embeddings.1':em[1],'image_embeddings.2':em[2]}); io,mk=o[0].ravel(),o[1][0,0].astype(np.float32); full=[]
    for j in range(3):
        g=cv2.resize(cv2.GaussianBlur(mk[j],(0,0),.8),(S,S),interpolation=cv2.INTER_CUBIC)[:,:s]; m=np.zeros((1280,720),np.float32); m[y:y+S,x:x+s]=1/(1+np.exp(-np.clip(g*1.6,-30,30))); full.append(m)
    ref=prev if prev is not None else (np.asarray(AL[i])>128); sc=[io[j]+1.2*float(((full[j]>.5)&ref).sum()/max(1,((full[j]>.5)|ref).sum())) for j in range(3)]; m=full[int(np.argmax(sc))]
    n,lab,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8)); big=1+st[1:,4].argmax(); keep=cv2.dilate((lab==big).astype(np.uint8),np.ones((5,5),np.uint8)); m=m*keep; inv=(m<.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(inv)      # 작은 구멍 메우기
    for q_ in range(1,n):
        if st[q_,4]<260 and st[q_,0]>0 and st[q_,1]>0: m[lab==q_]=1
    prev=m>.5; M[i]=(m*255).round().astype(np.uint8)
print('sam',k,a,b,step,round(time.time()-T0,1),'초 자세 못 찾은 장면',nop,flush=True); os._exit(0)
