"""크리스마스 바 사진을 덜 당겨서 자르고(왼쪽 시작 위치 X0) 같은 미세 보정을 입힘. 사용(작업 폴더에 wide/ 필요): python3 wide.py 735 out.jpg
735 = 여자분·리본 없이 제일 넓은 자르기(모멘츠용), 1050 = 등불 없이 세로 3:4(게시물용)"""
import re,sys,cv2,numpy as np
O='/root/.claude/uploads/1b1a3717-eaad-5b6d-aaf7-2368d1844e62/70223b97-image.jpg'
X0=int(sys.argv[1]); out=sys.argv[2]; srp=sys.argv[3] if len(sys.argv)>3 else ''
o=cv2.imread(O); c=o[:, X0:]; h,w=c.shape[:2]; k=1.35; W,H=int(round(w*k)),int(round(h*k))
cv2.imwrite('wide/src.png',c)
sr=srp or 'wide/src.png'
s=open('/home/user/claude/cards/retouch/retouch.py',encoding='utf8').read()
dx,dy=(1025-X0)*k,5*k
sh=lambda p:[(int(round(x+dx)),int(round(y+dy))) for x,y in p]
P=[(668, 866), (692, 868), (736, 872), (766, 877), (766, 898), (728, 909), (700, 911), (688, 903), (674, 884)]
S=[(598, 800), (640, 790), (700, 800), (790, 810), (860, 820), (900, 850), (895, 930), (885, 1000), (850, 1050), (770, 1075), (715, 1040), (690, 1015), (640, 1005), (620, 960), (598, 900)]
v=lambda x,y:(int(round((x*1.28-X0)*k)),int(round(y*1.28*k)))
coat=[v(1190,590),v(1110,640),v(1045,800),v(1030,880),v(1060,930),v(1100,1000),v(1500,1000),v(1500,700),v(1480,620),v(1400,580),v(1330,560),v(1240,650)]
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub('W, H = 1080, 1440',f'W, H = {W}, {H}')
s=re.sub(r'^PATCH = .*$',f'PATCH = {sh(P)}',s,flags=re.M); s=re.sub(r'^SKIN = .*$',f'SKIN = {sh(S)}',s,flags=re.M)
s=re.sub(r'^EYE = .*$',f'EYE = ({int(694+dx)}, {int(826+dy)}, 22, 13); UNDER = ({int(720+dx)}, {int(852+dy)}, 40, 15)',s,flags=re.M)
sub('[np.array([(430, 1300), (520, 1110), (650, 1010), (760, 1090), (870, 1030), (1080, 940), (1080, 1440), (400, 1440)], np.int32)]',f'[np.array({coat}, np.int32)]')
sub('cv2.rectangle(dark, (715, 1020), (815, 1150), 0, -1)',f'cv2.rectangle(dark, ({int(715+dx)}, {int(1020+dy)}), ({int(815+dx)}, {int(1150+dy)}), 0, -1)')
if not srp: sub('k = (.78 - .12*skin_poly)[..., None]','k = (0*skin_poly)[..., None]')
open('wide/rt.py','w',encoding='utf8').write(s)
import subprocess
print(W,H); print(subprocess.run([sys.executable,'wide/rt.py','wide/src.png',sr,out],capture_output=True,text=True))
