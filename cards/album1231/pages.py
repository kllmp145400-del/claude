# 3:4 바탕 7장
import sys,cv2,numpy as np
A=sys.argv[1]; P={'1':('f_24.png',245),'2':('src/19.jpg',500),'3':('src/22.jpg',70),'4':('c_21.png',330),'5':('f_23.png',365),'6':('c_25_0.png',500),'7':('src/20.jpg',330)}
import os; os.makedirs(f'{A}/base',exist_ok=True); T=[]
for k,(f,y) in P.items():
    im=cv2.imread(f'{A}/{f}'); W=im.shape[1]; h=round(W*4/3); y=min(y,im.shape[0]-h); c=cv2.resize(im[y:y+h],(1080,1440),interpolation=cv2.INTER_AREA if W>1080 else cv2.INTER_CUBIC); cv2.imwrite(f'{A}/base/b{k}.jpg',c,[1,97]); T.append(cv2.resize(c,(450,600),interpolation=cv2.INTER_AREA)); print(k,f,im.shape[1::-1],'자른 자리',y,y+h)
cv2.imwrite(f'{A}/base_sheet.jpg',np.vstack([np.hstack(T[:4]),np.hstack(T[4:]+[np.full((600,450,3),255,np.uint8)])]),[1,91])
