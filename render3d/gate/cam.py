import numpy as np, json
W,H=2752,1536; f=5370.0; c=np.array([W/2,H/2])
vp=json.load(open('vps.json'))
K=np.array([[f,0,c[0]],[0,f,c[1]],[0,0,1.0]]); Ki=np.linalg.inv(K)
def n(v): return v/np.linalg.norm(v)
Z=-n(Ki@np.array([*vp['vert'],1.0]))          # world up in camera coords
Y=n(Ki@np.array([*vp['entry'],1.0])); Y=n(Y-Z*(Y@Z))   # entry road direction (into township)
X=np.cross(Y,Z)                                 # along main road
R=np.stack([X,Y,Z],axis=1)                      # cam_from_world rotation (columns = world axes in cam)
S=json.load(open('scale.json')) if __import__('os').path.exists('scale.json') else {'h':100.0,'ox':0.0,'oy':0.0}
h=S['h']; C=np.array([S['ox'],S['oy'],h])       # camera centre in world
def ground(u,v):
    r=R.T@(Ki@np.array([u,v,1.0])); t=-C[2]/r[2]; return (C+t*r)[:2]
def proj(P):
    P=np.atleast_2d(np.asarray(P,float)); pc=(R@(P-C).T).T; uv=(K@pc.T).T; return uv[:,:2]/uv[:,2:3]
if __name__=='__main__':
    print('X',X,'Y',Y,'Z',Z); print('centre ground',ground(W/2,H/2))
