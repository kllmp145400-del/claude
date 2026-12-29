# 4K 조각 받기: 조각의 각 장면이 720p 전체 영상의 몇 번째 장면인지 찾아서 jpg로 풀어 둠  →  python3 -I take4k.py 73 <파일> [대략 시작초, 없으면 전체에서 찾음]
import sys,os,subprocess as sp,numpy as np,cv2,glob
D='/tmp/claude-0/s/417567063970/scratchpad/'; k,f=sys.argv[1:3]; t0=float(sys.argv[3]) if len(sys.argv)>3 else None; O=f'{D}k4/f{k}'; os.makedirs(O,exist_ok=True); T=f'{D}k4/tmp_{os.path.basename(f)[:8]}'; os.makedirs(T,exist_ok=True)
sp.run(['ffmpeg','-y','-v','error','-i',f,'-fps_mode','passthrough','-vf','scale=out_range=pc:in_color_matrix=bt709:out_color_matrix=bt601:flags=lanczos+accurate_rnd,format=yuvj420p','-q:v','1','-qmin','1',f'{T}/%04d.jpg'],check=True)
L=sorted(glob.glob(T+'/*.jpg')); R=np.load(f'{D}beauty/cache/raw{k}.npy',mmap_mode='r'); g=lambda im: cv2.GaussianBlur(cv2.cvtColor(cv2.resize(im,(180,320),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY),(0,0),1).astype(np.float32); z=lambda a:(a-a.mean())/a.std()
c={}
def ref(i):
    if i not in c: c[i]=z(g(np.asarray(R[i])))
    return c[i]
sh=cv2.imread(L[0]).shape; print('장수',len(L),sh); assert max(sh)==3840,'원본이 아님(줄어든 파일)'
if t0 is None:
    a=z(g(cv2.imread(L[len(L)//2]))); t0=max(0,(min((float(np.abs(a-ref(i)).mean()),i) for i in range(len(R)))[1]-len(L)//2)/60); print('찾은 시작',round(t0,2),'초')
lo=max(0,int((t0-.6)*60)); hi=min(len(R)-1,int((t0+.6)*60)); off=[]
for n in np.linspace(0,len(L)-1,9).astype(int):
    a=z(g(cv2.imread(L[n]))); e=[(float(np.abs(a-ref(i)).mean()),i) for i in range(max(0,lo+n),min(len(R),hi+n+1))]; e.sort(); off.append(e[0][1]-n); print(n,'→',e[0][1],'차이',round(e[0][0],3),'(둘째',e[1][1],round(e[1][0],3),')')
o=int(np.median(off)); print('시작 번호',o,'들쭉날쭉',sorted(set(off)))
for n,p in enumerate(L): os.replace(p,f'{O}/{o+n:04d}.jpg')
os.rmdir(T); print(k,o,'~',o+len(L)-1,'저장')
