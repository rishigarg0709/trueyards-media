from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
import numpy as np
import scipy.ndimage as nd
R="/home/claude/trueyards-media/"
im=Image.open(R+"library/media/2026-12-18-midday-1-4k.jpg").convert("RGB"); w,h=im.size
a=np.asarray(im.convert("L")).astype(float).mean(1); d=np.abs(np.diff(a)); print(w,h,sorted(np.argsort(d)[-6:]))
y0=int(h*.3135)+14; y1=int(h*.6865)-14
b=im.crop((0,y0,w,y1)); W,H=2160,3840; bh=int(b.height*W/w); b=b.resize((W,bh),Image.LANCZOS); Y=1560
def canvas(b):
    c=Image.new("RGB",(W,H)); B=np.asarray(b).astype(float)
    top=B[:30].mean((0,1)); # sky extends up, slightly deeper
    g=np.linspace(0,1,Y)[:,None,None]; row=B[:30].mean(0); k=np.ones(301)/301
    row=np.stack([np.convolve(np.pad(row[:,i],150,mode='edge'),k,'valid') for i in range(3)],1)
    sky=row[None]*(0.80+0.20*g); arr=np.zeros((H,W,3)); arr[:Y]=sky; arr[Y:Y+bh]=B
    f=60; m=np.linspace(0,1,f)[:,None,None]; arr[Y:Y+f]=arr[Y:Y+f]*m+row[None]*(1-m)
    rest=H-Y-bh; grass=B[int(bh*.66):]; g2=Image.fromarray(grass.astype('uint8')).transpose(1).resize((W,rest+40),Image.LANCZOS)
    g2=np.asarray(g2).astype(float); arr[Y+bh:]=g2[:rest]
    f=40; m=np.linspace(0,1,f)[:,None,None]
    return Image.fromarray(np.clip(arr+np.random.normal(0,2,(H,W,1)),0,255).astype('uint8'))
full=canvas(b); full.save("gfx/full.jpg",quality=95)
# sea version: right of the field is open sea
sea=Image.open("gfx/sea.png").convert("RGB"); sw,sh=sea.size; print('sea',sw,sh)
ml=Image.open(R+"library/stock/2026-12-18-marinelines.jpg").convert("RGB").crop((20,984,1180,1300))
hz=int(3840*553/854)+6
A=np.asarray(full).astype(float); out=A.copy()
yy,xx=np.mgrid[0:H,0:W]
# sky over the right-hand buildings
skyc=A[1700:1740].mean((0))[None]; base=np.repeat(A[1500:1560].mean(0)[None],H,0)
cs=A[:,925:955].mean(1); cs[2180:]=cs[2140:2180].mean(0); cs=nd.gaussian_filter1d(cs,40,axis=0); hor=base[:1]-A[1530,925:955].mean(0); skyf=cs[:,None]+hor*np.clip((2100-yy)/600,0,1)[...,None]; xm=942; sm=np.clip((xx-xm-(yy<1950)*(np.clip((1950-yy)/450,0,1)*-500))/np.where(yy<1950,60+np.clip((1950-yy)/450,0,1)*900,14),0,1)*(yy<hz)*np.clip((yy-1500)/60,0,1); out=out*(1-sm[...,None])+skyf*sm[...,None]
# water: perspective stretch (finer near the horizon)
Wt=np.asarray(ml.resize((1500,900),Image.LANCZOS)).astype(float); L=Wt.mean(2); L=(L-L.mean())/L.std()
hh=H-hz; v=np.linspace(0,1,hh); src=np.clip((v**0.8)*899,0,899)
mapy=np.repeat(src[:,None],W,1); mapx=(np.arange(W)[None]-W/2)*(1.25-0.55*v[:,None])+750
T=nd.map_coordinates(L,[mapy,mapx-0],order=1,mode='reflect')
deep=np.array([38,104,150.]); near=np.array([58,150,170.]); col=(deep*(1-v[:,None,None])+near*v[:,None,None])+T[...,None]*np.array([17,20,20.])
col=col*1.0
sh=lambda v:1120-260*v**1.1+22*np.sin(v*26)+14*np.sin(v*61+1)
e=sh(v)[:,None]; X=np.arange(W)[None]; m=np.clip((X-e)/10,0,1)
rng=np.random.default_rng(4); n=nd.gaussian_filter(rng.normal(size=(hh,W)),(5,14)); n/=n.std()
wfo=(14+90*v)[:,None]; dist=(X-e)/wfo; foam=np.exp(-((dist-.35)/.35)**2)*np.clip(.75+.3*n,0,1)+.6*np.exp(-((dist-1.7)/.25)**2)*np.clip(.3+.6*n,0,1)
foam=np.clip(foam,0,1)*m
wet=np.clip(1-(e-X)/(10+50*v[:,None]),0,1)*(X<e)*.45
g=out[hz:]; g=g*(1-wet[...,None])+np.array([120,104,76.])*wet[...,None]
wcol=col*(1-foam[...,None])+np.array([244,249,250.])*foam[...,None]
out[hz:]=g*(1-m[...,None])+wcol*m[...,None]
s=Image.fromarray(np.clip(out,0,255).astype('uint8')); s.save("gfx/seafield.jpg",quality=95); s.resize((562,1000)).save("/tmp/p/h.jpg")
