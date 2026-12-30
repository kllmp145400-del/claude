# 위치 표시는 빼지 않기(12/31 사용자): 형이 붙인 위치 상자를 원본에서 그대로 오려, 자막과 안 겹치는 바로 옆자리에 다시 붙이기
import sys,cv2,numpy as np
A=sys.argv[1]
def sticker(n,x0,y0,x1,y1):
    im=cv2.imread(f'{A}/src/{n}.jpg'); c=im[y0-20:y1+20,x0-20:x1+20]; q=(c.max(-1)<14).astype(np.uint8); k,l,st,_=cv2.connectedComponentsWithStats(q); i=1+np.argmax(st[1:,4]); cs,_=cv2.findContours((l==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m=np.zeros(q.shape,np.uint8); cv2.drawContours(m,cs,-1,1,-1)
    return c.astype(np.float32),cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None],x0-20,y0-20
def put(b,s,dx=0,dy=0):
    c,m,x,y=s; x+=dx; y+=dy; h,w=c.shape[:2]; b[y:y+h,x:x+w]=b[y:y+h,x:x+w]*(1-m)+c*m; return b
b=cv2.imread(f'{A}/c_33.png').astype(np.float32); b=put(b,sticker('33',472,1221,769,1338),dy=-73); cv2.imwrite(f'{A}/p_33.png',b.round().astype(np.uint8))
b=cv2.imread(f'{A}/c_25_0.png').astype(np.float32); b=put(b,sticker('25',776,248,1071,364),dy=178); cv2.imwrite(f'{A}/p_25.png',b.round().astype(np.uint8))
