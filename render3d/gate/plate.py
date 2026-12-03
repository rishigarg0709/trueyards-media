import cv2, numpy as np
from cam import proj
b=cv2.imread('fit-gate-paper-b.png').astype(np.float32); o=cv2.imread('empty.jpg').astype(np.float32)
H,W=b.shape[:2]
# road mask from the original render (lilac asphalt vs pink ground), kept only where the paper still is plain paper
ob=cv2.GaussianBlur(o,(0,0),2); road=((ob[...,0]-ob[...,2])>-6)&(ob.sum(2)>330)
mn=b.min(2); mx=b.max(2); paper=(mn>120)&((mx-mn)<62)
m=(road&paper).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(m); keep=np.zeros_like(m)
for i in range(1,n):
    if st[i,4]>60000: keep[lab==i]=1
cv2.imwrite('road_mask.png',keep*255)
rm=cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.6)[...,None]
# white balance: sunlit paper -> near white, then grey roads
gain=np.array([240/203,241/217,243/235],np.float32); p=np.clip(b*gain,0,255)
tint=np.array([0.80,0.775,0.76],np.float32)   # BGR, cool light grey
p=p*(1-rm)+p*tint*rm
cv2.imwrite('plate.png',np.clip(p,0,255).astype(np.uint8))
cv2.imwrite('plate_s.jpg',cv2.resize(p,(1720,960)).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88])
