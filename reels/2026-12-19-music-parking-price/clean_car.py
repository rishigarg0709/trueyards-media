# Removes the car maker's badge and softens two passers-by in the supercar photo (no brands, no real people).
import cv2, numpy as np
p="reels/2026-12-19-music-parking-price/img/supercar.jpg"; im=cv2.imread(p); h,w=im.shape[:2]
m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(int(w*.5125),int(h*.4655)),(int(w*.027),int(h*.0155)),0,0,360,255,-1)
im=cv2.inpaint(im,m,25,cv2.INPAINT_TELEA)
s=np.zeros((h,w),np.float32); cv2.ellipse(s,(int(w*.775),int(h*.285)),(int(w*.045),int(h*.055)),0,0,360,1,-1)
s=cv2.GaussianBlur(s,(0,0),w*.01)[...,None]; b=cv2.GaussianBlur(im,(0,0),w*.014)
cv2.imwrite(p,(im*(1-s)+b*s).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
