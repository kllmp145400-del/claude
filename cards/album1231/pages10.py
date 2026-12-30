# 3:4 바탕 10장(1080x1440)
import sys,cv2,numpy as np
A=sys.argv[1]; P={'1':('f_24.png',245),'2':('c_28.png',552),'3':('c_27.png',0),'4':('c_21.png',330),'6':('src/34.jpg',110),'7':('p_33.png',50),'8':('p_25.png',400),'9':('src/37.jpg',62),'10':('src/31.jpg',300)}
import os; D=f'{A}/base10'; os.makedirs(D,exist_ok=True)
for k,(f,y) in P.items():
    im=cv2.imread(f'{A}/{f}'); W=im.shape[1]; h=round(W*4/3); y=min(y,im.shape[0]-h); cv2.imwrite(f'{D}/b{k}.jpg',cv2.resize(im[y:y+h],(1080,1440),interpolation=cv2.INTER_AREA if W>1080 else cv2.INTER_CUBIC),[1,97]); print(k,f,y,y+h,im.shape[1::-1])
im=cv2.imread(f'{A}/f_23.png')[0:1492,20:1139]; cv2.imwrite(f'{D}/b5.jpg',cv2.resize(im,(1080,1440),interpolation=cv2.INTER_CUBIC),[1,97])
