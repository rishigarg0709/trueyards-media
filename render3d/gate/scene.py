# Traffic choreography for the FIT gate hero. World metres: x along main road (+x = image right), y into the township, origin at the entry median nose.
import numpy as np, math
T=20.0; FPS=24; NF=int(T*FPS); M=0.012; KY=0.015   # measured on a top-down rectification of the final plate
F1=lambda x:-15.1+M*x   # far carriageway, left lane (next to the gate kerb), traffic +x
F2=lambda x:-19.8+M*x   # far carriageway, right (fast) lane
N1=lambda x:-27.9+M*x   # near carriageway, fast lane (next to median), traffic -x
N2=lambda x:-32.8+M*x   # near carriageway, left lane (closest to camera)
KIND={ # L,W,H, wheelbase, rear overhang
 'car':(4.4,1.8,1.45,2.6,0.9),'pickup':(5.3,1.9,1.8,3.2,1.1),'tipper':(8.0,2.5,3.1,4.6,1.7),
 'tractor':(5.9,2.5,3.2,3.7,0.8),'van':(5.6,2.0,2.5,3.4,1.0)}
TRAILER=dict(L=10.6,W=2.5,H=3.9,hitch=0.4,axle=7.4,rear=2.2)   # hitch ahead of tractor rear axle; axle group behind hitch
def fillet(pts,radii,step=0.1):
    """polyline with rounded corners -> dense points"""
    pts=[np.array(p,float) for p in pts]; out=[pts[0]]
    for i in range(1,len(pts)-1):
        a,b,c=pts[i-1],pts[i],pts[i+1]; r=radii[i-1]
        u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b)
        ang=math.acos(np.clip(u@v,-1,1)); d=r/math.tan(ang/2)
        p1=b+u*d; p2=b+v*d; bis=(u+v)/np.linalg.norm(u+v); cen=b+bis*(r/math.sin(ang/2))
        a1=math.atan2(*(p1-cen)[::-1]); a2=math.atan2(*(p2-cen)[::-1]); da=(a2-a1+math.pi)%(2*math.pi)-math.pi
        out.append(p1)
        for k in range(1,int(abs(da)*r/step)+1):
            t=a1+da*k/(int(abs(da)*r/step)+1); out.append(cen+r*np.array([math.cos(t),math.sin(t)]))
        out.append(p2)
    out.append(pts[-1])
    P=[out[0]]
    for q in out[1:]:
        n=max(1,int(np.linalg.norm(q-P[-1])/step))
        for k in range(1,n+1): P.append(P[-1]+(q-P[-1])*k/n) if False else None
        seg=[out[0]]
    # resample uniformly
    P=np.array(out); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    s=np.arange(0,d[-1],step); return np.c_[np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]
class Path:
    def __init__(s,pts,radii=()): s.P=fillet(pts,list(radii)) if len(pts)>2 else fillet(pts,[]); s.step=0.1; s.len=(len(s.P)-1)*s.step
    def at(s,d):
        i=np.clip(d/s.step,0,len(s.P)-1.001); k=int(i); f=i-k; return s.P[k]*(1-f)+s.P[k+1]*f
    def find(s,cond):  # first distance where cond(point) is true
        for k,p in enumerate(s.P):
            if cond(p): return k*s.step
        return s.len
XE_T=-6.05; XE_P=-11.9; XO=8.3      # lane centres at y=0; the gate road leans KY metres of x per metre of y
GX=lambda x0,y: x0+KY*y
def cross(x0,line):                   # where gate lane x0 meets a main-road line
    y=line(x0)
    for _ in range(4): y=line(GX(x0,y))
    return (GX(x0,y),y)
FD=lambda x:-17.3+M*x                 # the semi swings out towards the lane divider before its left turn, so the trailer clears the kerb corner
cT=cross(XE_T,FD); cP=cross(XE_P,F1); cO=cross(XO,F1)
PATHS={
 'in_truck': Path([(-100,F1(-100)),(-62,F1(-62)),(-38,FD(-38)),cT,(GX(XE_T,225),225)],[60.0,60.0,13.0]),
 'in_pick':  Path([(-100,F1(-100)),cP,(GX(XE_P,225),225)],[7.5]),
 'out':      Path([(GX(XO,225),225),cO,(95,F1(95))],[8.5]),
 'far1':     Path([(-100,F1(-100)),(95,F1(95))]),
 'far2':     Path([(-100,F2(-100)),(95,F2(95))]),
 'near1':    Path([(60,N1(60)),(-80,N1(-80))]),
 'near2':    Path([(40,N2(40)),(-80,N2(-80))]),
}
def simulate(kind,path,zones,stops=(),v0=None,amax=1.6,dmax=2.2,dt=1/240):
    """zones: [(until_distance, speed)], stops: [(distance_of_rear_axle, seconds)] -> arrays t, s"""
    P=PATHS[path]; s=0.0; v=v0 if v0 is not None else zones[0][1]; t=0.0; ts=[0.0]; ss=[0.0]; stops=list(stops); wait=0.0
    def vlim(d):
        for u,sp in zones:
            if d<u: return sp
        return zones[-1][1]
    while s<P.len-0.2 and t<80:
        vt=vlim(s)
        # look ahead for slower zones and stops (brake in time)
        for u,sp in zones:
            if u>s:
                nxt=[z for z in zones if z[0]>u]
                if nxt and nxt[0][1]<vt: vt=min(vt,math.sqrt(nxt[0][1]**2+2*dmax*max(u-s,0)))
        if stops:
            ds=stops[0][0]-s
            if ds<=0.02 and v<0.05:
                wait+=dt; v=0.0
                if wait>=stops[0][1]: stops.pop(0); wait=0.0
                t+=dt; ts.append(t); ss.append(s); continue
            vt=min(vt,math.sqrt(max(2*dmax*0.8*max(ds,0),0))+0.02)
        v=min(v+amax*dt,vt) if v<vt else max(v-dmax*dt,vt)
        s+=v*dt; t+=dt; ts.append(t); ss.append(s)
    return np.array(ts),np.array(ss)
def pose_series(kind,path,ts,ss):
    P=PATHS[path]; L,W,H,wb,ro=KIND[kind]; out=[]
    for s in ss:
        r=P.at(s); f=P.at(min(s+wb,P.len)); 
        if s+wb>P.len: f=r+(P.at(P.len)-P.at(P.len-1.0))*wb
        th=math.atan2(f[1]-r[1],f[0]-r[0]); out.append((r[0],r[1],th))
    return np.array(out)
def trailer_series(tr):
    """tr: tractor poses (rear axle x,y,theta) -> trailer poses (axle x,y,theta)"""
    h0=tr[0,:2]+TRAILER['hitch']*np.array([math.cos(tr[0,2]),math.sin(tr[0,2])]); a=h0-TRAILER['axle']*np.array([math.cos(tr[0,2]),math.sin(tr[0,2])]); out=[]
    for x,y,th in tr:
        h=np.array([x,y])+TRAILER['hitch']*np.array([math.cos(th),math.sin(th)]); d=h-a; d/=np.linalg.norm(d); a=h-TRAILER['axle']*d
        out.append((a[0],a[1],math.atan2(d[1],d[0])))
    return np.array(out)
def rect(kind_dims,pose,grow=0.0):
    L,W,ro=kind_dims; x,y,th=pose; c,s=math.cos(th),math.sin(th); fwd=np.array([c,s]); lat=np.array([-s,c])
    b=np.array([x,y])-fwd*(ro+grow); f=np.array([x,y])+fwd*(L-ro+grow); w=W/2+grow
    return np.array([b-lat*w,b+lat*w,f+lat*w,f-lat*w])
def overlap(A,B):
    for R in (A,B):
        for i in range(4):
            e=R[(i+1)%4]-R[i]; n=np.array([-e[1],e[0]]); a=A@n; b=B@n
            if a.max()<b.min() or b.max()<a.min(): return False
    return True
