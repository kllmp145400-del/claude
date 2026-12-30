import sys,cv2,numpy as np,onnxruntime as ort
A,MODEL=sys.argv[1:3]; E=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
# 23 다시: 탁자 위쪽 가장자리에 걸친 어두운 컵 자국은 형 버전으로
o=cv2.imread(f'{A}/src/23.jpg').astype(np.float32); r=cv2.imread(f'{A}/c_23.png').astype(np.float32); w=cv2.imread(f'{A}/warp_23.png').astype(np.float32)
x0,x1,y0,y1=470,660,690,765; m=np.zeros(o.shape[:2],np.float32); cv2.ellipse(m,(565,718),(92,40),0,0,360,1,-1); a=cv2.GaussianBlur(m,(0,0),7)[...,None]; ring=((cv2.GaussianBlur(m,(0,0),25)>.02)&(m<.01)).astype(np.float32)[...,None]; d=cv2.GaussianBlur((r-w)*ring,(0,0),22)/np.maximum(cv2.GaussianBlur(ring,(0,0),22)[...,None],1e-3); r=r*(1-a)+(w+d)*a
# 식당 카드(QR)는 탁자로
s=ort.InferenceSession(MODEL,providers=['CPUExecutionProvider']); ai,ki=[i.name for i in s.get_inputs()]
card=np.array([[0,838],[182,853],[176,872],[140,976],[122,972],[0,972]],np.int32); m=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(m,[card],1); m=cv2.dilate(m,E(7)); bottle=np.zeros_like(m); cv2.ellipse(bottle,(203,790),(76,74),0,0,360,1,-1); pot=np.zeros_like(m); m[(bottle>0)]=0
X,Y,N=0,640,512; c=r[Y:Y+N,X:X+N]; mm=m[Y:Y+N,X:X+N]; q=s.run(None,{ai:(c[:,:,::-1]/255.).transpose(2,0,1)[None].astype(np.float32),ki:mm[None,None].astype(np.float32)})[0][0].transpose(1,2,0); q=(q*255 if q.max()<2 else q)[:,:,::-1]
hp=lambda t:t-cv2.GaussianBlur(t,(0,0),1.6); gr=np.median(np.abs(hp(c.mean(-1)))[(cv2.dilate(mm,E(40))>0)&(cv2.dilate(mm,E(5))==0)])*1.48; go=np.median(np.abs(hp(q.mean(-1)))[mm>0])*1.48; t=cv2.GaussianBlur(np.random.default_rng(2).normal(size=(N,N)),(0,0),.8); t=t/t.std()*np.sqrt(max(gr**2-go**2,0))
b=cv2.GaussianBlur(mm.astype(np.float32),(0,0),1.6)[...,None]; b=np.where(cv2.dilate(mm,E(2))[...,None]>0,np.maximum(b,mm[...,None]),0); r[Y:Y+N,X:X+N]=c*(1-b)+(q+t[...,None])*b
cv2.imwrite(f'{A}/f_23.png',r.clip(0,255).round().astype(np.uint8)); cv2.imwrite(f'{A}/v23b.jpg',cv2.resize(r[640:1100,0:760].clip(0,255),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).round().astype(np.uint8),[1,92])
# 24 왼쪽 둘째 등 확대
c=cv2.imread(f'{A}/c_24_1.png'); g=cv2.imread(f'{A}/src/24.jpg'); cv2.imwrite(f'{A}/v24.jpg',cv2.resize(np.vstack([g[330:760,0:700],c[330:760,0:700]]),None,fx=1.6,fy=1.6),[1,92])
