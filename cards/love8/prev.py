import cv2,numpy as np
A=[cv2.imread(f'final/{n}_抖音_9x16.jpg') for n in (1,2)]
cv2.imwrite('chk.jpg',np.hstack(A))
u=A[0].copy();o=u.copy()
for y in (850,1010,1170,1330,1490): cv2.circle(o,(1000,y),50,(255,255,255),-1)
cv2.rectangle(o,(30,1600),(850,1880),(255,255,255),-1)
u=cv2.addWeighted(o,.6,u,.4,0)
g=np.full((1920,1080,3),30,np.uint8); c=cv2.resize(A[0][240:1680],(540,720),interpolation=3); g[100:820,270:810]=c; s=cv2.resize(A[0][240:1680],(300,400),interpolation=3); g[1000:1400,390:690]=s
cv2.imwrite('ui.jpg',cv2.resize(np.hstack([u,g]),(1350,1200),interpolation=3))
