import numpy as np, math, json, itertools, sys
from scene import *
P=PATHS
def front_at(path,kind,cond):   # rear-axle distance at which the FRONT bumper reaches cond
    L,W,H,wb,ro=KIND[kind]; return P[path].find(cond)-(L-ro)
xs=lambda x0: (lambda p: p[0]>=x0)
t_turn_T=P['in_truck'].find(lambda p:p[0]>-36); t_up_T=P['in_truck'].find(lambda p:p[1]>4)
t_turn_P=P['in_pick'].find(lambda p:p[0]>-27); t_up_P=P['in_pick'].find(lambda p:p[1]>-2)
o_gate=P['out'].find(lambda p:p[1]<60); o_turn_end=P['out'].find(lambda p:p[0]>18)
CAST=[
 dict(name='semi',kind='tractor',trailer=True,path='in_truck',s0=22,colour='white',off=0.0,want=0.0,
      zones=[(t_turn_T-4,8.0),(t_up_T+6,3.4),(P['in_truck'].find(lambda p:p[1]>50),4.5),(1e9,8.0)],
      stops=[(front_at('in_truck','tractor',lambda p:p[1]>7.5),1.6)]),
 dict(name='pickup',kind='pickup',path='in_pick',s0=25,colour='white',off=10.5,want=10.5,
      zones=[(t_turn_P-3,10.0),(t_up_P+3,4.2),(P['in_pick'].find(lambda p:p[1]>48),5.5),(1e9,9.0)],
      stops=[(front_at('in_pick','pickup',lambda p:p[1]>7.5),1.2)]),
 dict(name='tipper',kind='tipper',path='out',s0=12,colour='orange',off=4.0,want=4.0,
      zones=[(o_gate-25,8.0),(front_at('out','tipper',lambda p:p[1]<-11.0),4.5),(o_turn_end,3.6),(1e9,9.0)],
      stops=[(front_at('out','tipper',lambda p:p[1]<-11.0),1.4)]),
 dict(name='carout',kind='car',path='out',s0=12,colour='silver',off=13.5,want=13.5,
      zones=[(o_gate-25,10.0),(front_at('out','car',lambda p:p[1]<-11.0),5.0),(o_turn_end,4.6),(1e9,11.0)],
      stops=[(front_at('out','car',lambda p:p[1]<-11.0),1.0)]),
 dict(name='f2a',kind='car',path='far2',s0=25,colour='graphite',off=1.0,want=1.0,zones=[(1e9,11.0)]),
 dict(name='f2b',kind='car',path='far2',s0=25,colour='red',off=8.2,want=8.2,zones=[(1e9,11.0)]),
 dict(name='f2c',kind='van',path='far2',s0=25,colour='white',off=14.6,want=14.6,zones=[(1e9,11.0)]),
 dict(name='n2a',kind='van',path='near2',s0=5,colour='yellow',off=6.5,want=6.5,zones=[(1e9,10.0)]),
 dict(name='n2b',kind='car',path='near2',s0=5,colour='blue',off=16.0,want=16.0,zones=[(1e9,10.0)]),
 dict(name='n2c',kind='car',path='near2',s0=5,colour='white',off=11.0,want=11.0,zones=[(1e9,10.0)]),
]
SIM={}
def build(only=None):
    inst=[]
    for c in CAST:
        if only and c['name'] not in only: continue
        if c['name'] not in SIM: SIM[c['name']]=simulate(c['kind'],c['path'],[(u-0,sp) for u,sp in c['zones']],[(d,w) for d,w in c.get('stops',[])])
        ts,ss=SIM[c['name']]
        # start at s0
        k0=np.searchsorted(ss,c['s0']); ts=ts[k0:]-ts[k0]; ss=ss[k0:]; D=ts[-1]; c['D']=D
        for k in range(0,int(math.ceil(D/T))):
            fr=[]; 
            tau=np.arange(NF)/FPS-c['off']+T*k; tau=np.where(tau<0,tau+T*0,tau)
            # periodic: instance k covers tau in [0,D) where tau = (t-off) mod T + T*k
            tau=((np.arange(NF)/FPS-c['off'])%T)+T*k
            sv=np.interp(tau,ts,ss); ok=tau<D
            poses=pose_series(c['kind'],c['path'],None,sv)
            inst.append(dict(name=f"{c['name']}{k}",cast=c,ok=ok,poses=poses,tau=tau))
    # trailers need continuous history: simulate along full s then sample
    for i in inst:
        c=i['cast']
        if c.get('trailer'):
            ts,ss=SIM[c['name']]
            full=pose_series(c['kind'],c['path'],None,ss[::4]); tr=trailer_series(full); k0=np.searchsorted(ss,c['s0']); tt=ts[::4]-ts[k0]
            i['trailer']=np.c_[np.interp(i['tau'],tt,tr[:,0]),np.interp(i['tau'],tt,tr[:,1]),np.interp(i['tau'],tt,np.unwrap(tr[:,2]))]
    return inst
def rects(i,f,grow=0.0):
    c=i['cast']; L,W,H,wb,ro=KIND[c['kind']]; out=[rect((L,W,ro),i['poses'][f],grow)]
    if 'trailer' in i:
        t=TRAILER; out.append(rect((t['L'],t['W'],t['rear']),i['trailer'][f],grow))
    return out
def conflicts(inst,grow):
    n=0
    for f in range(0,NF,4):
        act=[i for i in inst if i['ok'][f]]
        for a,b in itertools.combinations(act,2):
            if a['cast'] is b['cast'] and False: continue
            if any(overlap(ra,rb) for ra in rects(a,f,grow) for rb in rects(b,f,grow)): n+=1
    return n
if __name__=='__main__':
    placed=['semi']
    for c in CAST[1:]:
        best=(0,c['off'])
        # prefer zero-conflict offset closest to the wanted one
        zs=[]
        for off in np.arange(0,20,1.0):
            c['off']=float(off)
            if conflicts(build(placed+[c['name']]),0.95)==0: zs.append(float(off))
        c['off']=min(zs,key=lambda o:min(abs(o-c['want']),20-abs(o-c['want']))) if zs else best[1]; placed.append(c['name']); print(c['name'],'offset',c['off'],'zero-conflict options',len(zs))
    json.dump({c['name']:c['off'] for c in CAST},open('offsets.json','w'))
    inst=build()
    for c in CAST: print(f"{c['name']:8} D={c['D']:.1f}s copies={math.ceil(c['D']/T)}")
    bad=0; mind=1e9
    for f in range(NF):
        act=[i for i in inst if i['ok'][f]]
        for a,b in itertools.combinations(act,2):
            for ra in rects(a,f,0.6):
                for rb in rects(b,f,0.6):
                    if overlap(ra,rb):
                        bad+=1
                        if bad<12: print('CONFLICT t=%.2f'%(f/FPS),a['name'],b['name'],a['poses'][f][:2].round(1),b['poses'][f][:2].round(1))
    print('conflict frames',bad)
    out=[]
    for i in inst:
        c=i['cast']; out.append(dict(name=i['name'],kind=c['kind'],colour=c['colour'],ok=i['ok'].tolist(),poses=i['poses'].round(4).tolist(),trailer=i['trailer'].round(4).tolist() if 'trailer' in i else None))
    json.dump(out,open('poses.json','w'))
    if len(sys.argv)>1:
        import cv2; from cam import proj
        im=cv2.imread('empty.jpg'); cols=[(0,0,255),(0,200,0),(255,0,0),(0,160,255)]
        for n,tt in enumerate((0,5,10,15)):
            f=int(tt*FPS)
            for i in inst:
                if not i['ok'][f]: continue
                for r in rects(i,f):
                    p=proj(np.c_[r,np.zeros(4)]).astype(np.int32); cv2.polylines(im,[p],True,cols[n],4)
                p=proj([[*i['poses'][f][:2],0]])[0].astype(int); cv2.putText(im,f"{i['name']}@{tt}",(p[0]+10,p[1]),cv2.FONT_HERSHEY_SIMPLEX,0.8,cols[n],2)
        for k,pp in PATHS.items():
            q=proj(np.c_[pp.P[::20],np.zeros(len(pp.P[::20]))]).astype(np.int32); cv2.polylines(im,[q],False,(255,255,255),1)
        cv2.imwrite('cast.jpg',cv2.resize(im,(1800,1005)),[cv2.IMWRITE_JPEG_QUALITY,85])
