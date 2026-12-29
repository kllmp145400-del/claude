# 4K 장면에서 얼굴 자리 다시 재기 → face4_{k}.npz (번호는 720p와 같음, 좌표도 720p 기준)      python3 -I face4.py 73 [처음 끝]  (없으면 풀어 둔 장면 전부)
import sys,os,glob,numpy as np,cv2,multiprocessing as mp
D='/tmp/claude-0/s/417567063970/scratchpad/'; sys.path.insert(0,D+'beauty/pyd')
def init():
    global lm; from mediapipe.tasks.python import vision,BaseOptions; cv2.setNumThreads(1)
    lm=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=D+'beauty/models/face.task'),running_mode=vision.RunningMode.IMAGE,num_faces=1,min_face_detection_confidence=.35,min_face_presence_confidence=.35))
def go(a):
    import mediapipe as m; k,i,x,y=a; f=f'{D}k4/f{k}/{i:04d}.jpg'
    if not os.path.exists(f): return i,None
    im=cv2.imread(f); s=300; X=int(np.clip(x*3-s,0,2160-2*s)); Y=int(np.clip(y*3-150,0,3840-2*s)); c=im[Y:Y+2*s,X:X+2*s]; r=lm.detect(m.Image(image_format=m.ImageFormat.SRGB,data=cv2.cvtColor(c,cv2.COLOR_BGR2RGB).copy()))
    if not r.face_landmarks: return i,None
    P=np.array([(q.x*2*s+X,q.y*2*s+Y) for q in r.face_landmarks[0]],np.float32); return i,(P+.5)/3-.5
if __name__=='__main__':
    k=sys.argv[1]; n0=[int(os.path.basename(x)[:4]) for x in glob.glob(f'{D}k4/f{sys.argv[1]}/*.jpg')]; a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (min(n0),max(n0)+1); H=np.load(f'{D}beauty/cache/head{k}.npz')['sm']; O=f'{D}k4/face4_{k}.npz'; N=len(H); P=np.load(O)['P'] if os.path.exists(O) else np.full((N,478,2),np.nan,np.float32)
    with mp.get_context('fork').Pool(3,init) as p:
        for i,q in p.imap_unordered(go,[(k,i,H[i,0],H[i,1]) for i in range(a,b) if i in set(n0)],chunksize=4):
            if q is not None: P[i]=q
    np.savez(O,P=P); ok=~np.isnan(P[a:b,0,0]); old=np.load(f'{D}beauty/cache/face{k}.npz')['P'][a:b]; d=np.hypot(*(P[a:b]-old).mean(1).T); print(k,'찾은 장면',int(ok.sum()),'/',len([i for i in n0 if a<=i<b]),'| 예전 자리와 차이(720p px) 가운데',round(float(np.nanmedian(d)),2)); w=np.hypot(*(P[a:b,234]-P[a:b,454]).T)*3; print('얼굴 폭(4K px) 가운데',round(float(np.nanmedian(w)),0))
