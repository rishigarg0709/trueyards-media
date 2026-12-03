"""Composite rendered vehicle frames over the gate plate with occlusion mattes. python3 comp.py <frames_dir> <out_dir_or_-> [frame numbers...]"""
import cv2, numpy as np, json, sys, os, math, subprocess
from cam import proj, ground, W, H
from scene import KIND, TRAILER
plate=cv2.imread('plate.png').astype(np.float32); L=json.load(open('farm/layout.json')); POSES=json.load(open('poses.json'))
az,el=math.radians(L['sun_az']),math.radians(L['sun_el']); SD=np.array([-math.cos(az),-math.sin(az)])/math.tan(el)   # ground shadow offset per metre of height
# static mattes
slab=np.array([(760,744),(800,677),(2110,817),(2077,916),(1140,828),(830,780)],np.int32); pil=np.array([(1880,896),(2062,912),(2062,1178),(1872,1152)],np.int32)
M_all=np.zeros((H,W),np.uint8); cv2.fillPoly(M_all,[slab,pil],255)
b=plate; green=((b[...,1]>b[...,2]+4)&(b[...,1]>b[...,0]+14)&(b[...,1]<200)).astype(np.uint8)
green=cv2.morphologyEx(green,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
reg=np.zeros((H,W),np.uint8); box=np.array([[x,y,z] for x in (-4.5,4.5) for y in (-3,300) for z in (0,7)]); cv2.fillPoly(reg,[cv2.convexHull(proj(box).astype(np.int32))],1)
M_tree=green*reg*255
vv,uu=np.mgrid[0:H,0:W]; hreg=np.zeros((H,W),np.uint8)
for x in (-200,200): pass
pts=proj([[x,-17.5+0.078*x,0] for x in (-200,120)]); k=(pts[1,1]-pts[0,1])/(pts[1,0]-pts[0,0]); hreg=(vv>pts[0,1]+k*(uu-pts[0,0])-40).astype(np.uint8)
M_hedge=green*hreg*255
f32=lambda m: cv2.GaussianBlur(m,(0,0),0.8).astype(np.float32)/255
M_all,M_tree,M_hedge=f32(M_all),f32(M_tree),f32(M_hedge)
if len(sys.argv)>1 and sys.argv[1]=='mattes':
    o=plate.copy(); o[...,2]=np.clip(o[...,2]+120*M_all,0,255); o[...,0]=np.clip(o[...,0]+160*M_tree,0,255); o[...,1]=np.clip(o[...,1]-120*M_hedge,0,255)
    cv2.imwrite('mattes.jpg',cv2.resize(o,(1720,960)).astype(np.uint8)); sys.exit()
def hull(mask,dims,pose,shadow):
    Lg,Wd,Hh,ro=dims; x,y,th=pose; c,s=math.cos(th),math.sin(th)
    base=[(x+c*a-s*w,y+s*a+c*w) for a in (-ro,Lg-ro) for w in (-Wd/2,Wd/2)]
    P=[[px,py,0] for px,py in base]+[[px,py,Hh] for px,py in base]
    if shadow: P+=[[px+SD[0]*Hh,py+SD[1]*Hh,0] for px,py in base]
    cv2.fillConvexPoly(mask,cv2.convexHull(proj(P).astype(np.int32)),255)
def masks(f):
    A=np.zeros((H,W),np.uint8); Bm=np.zeros((H,W),np.uint8); N=np.zeros((H,W),np.uint8)
    for i in POSES:
        if not i['ok'][f]: continue
        n=i['name']; Lg,Wd,Hh,wb,ro=KIND[i['kind']]; parts=[((Lg,Wd,Hh,ro),i['poses'][f])]
        if i.get('trailer'): parts.append(((TRAILER['L'],TRAILER['W'],TRAILER['H'],TRAILER['rear']),i['trailer'][f]))
        for d,p in parts:
            if n.startswith(('semi','pickup')): hull(A,d,p,True)
            elif n.startswith(('tipper','carout')): hull(Bm,d,p,False)
            elif n.startswith('n2'): hull(N,d,p,False)
    k=np.ones((9,9),np.uint8); return cv2.dilate(A,k).astype(np.float32)/255, Bm.astype(np.float32)/255, N.astype(np.float32)/255
def frame(f,src):
    p=os.path.join(src,f'f{f:04d}.png'); p=p if os.path.exists(p) else p[:-3]+'webp'; r=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255
    pm=np.dstack([r[...,:3]*r[...,3:],r[...,3]])
    if pm.shape[1]!=W: pm=cv2.resize(pm,(W,H),interpolation=cv2.INTER_CUBIC)
    A,Bm,N=masks(f)
    occ=np.clip(M_all+M_tree*A*(1-Bm)+M_hedge*(1-N),0,1)[...,None]
    pm=np.clip(pm,0,1)*(1-occ)
    return plate*(1-pm[...,3:])+pm[...,:3]*255
OW,OH=2560,1392
def final(img):
    s=cv2.resize(img,(OW,round(H*OW/W)),interpolation=cv2.INTER_AREA); y0=(s.shape[0]-OH)//2; return np.clip(s[y0:y0+OH],0,255).astype(np.uint8)
if __name__=='__main__':
    src,out=sys.argv[1],sys.argv[2]; fr=[int(x) for x in sys.argv[3:]] or list(range(480))
    if out.endswith('.mp4'):
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','8','-pix_fmt','yuv444p',out],stdin=subprocess.PIPE)
        for f in fr:
            p.stdin.write(final(frame(f,src)).tobytes())
            if f%40==0: print('comp',f,flush=True)
        p.stdin.close(); p.wait()
    else:
        os.makedirs(out,exist_ok=True)
        for f in fr: cv2.imwrite(f'{out}/c{f:04d}.jpg',final(frame(f,src)),[cv2.IMWRITE_JPEG_QUALITY,90])
