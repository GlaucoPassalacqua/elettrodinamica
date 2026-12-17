import numpy as np
from pathlib import Path
from collections import Counter,defaultdict
import struct
base=Path(__file__).parent
out=base.parent/'build'
out.mkdir(exist_ok=True)
dt=np.dtype([('normal','<3f4'),('pts','<f4',(3,3)),('attr','<u2')])
def read(src):
    raw=Path(src).read_bytes()
    assert len(raw)==84+50*struct.unpack_from('<I',raw,80)[0]
    return np.frombuffer(raw,dt,offset=84).copy()
def split(geom):
    pts,idx=np.unique(geom['pts'].reshape(-1,3),axis=0,return_inverse=True)
    faces=idx.reshape(-1,3)
    adj=defaultdict(list)
    for i,f in enumerate(faces):
        for v in f:adj[v].append(i)
    unseen=set(range(len(faces)))
    result=[]
    while unseen:
        stack=[unseen.pop()]
        group=[]
        while stack:
            i=stack.pop()
            group.append(i)
            for v in faces[i]:
                for j in adj[v]:
                    if j in unseen:stack.append(j);unseen.remove(j)
        result.append(geom[sorted(group)])
    return sorted(result,key=len,reverse=True)
def stats(m):
    p=m['pts'].astype(float)
    verts,F=np.unique(p.reshape(-1,3),axis=0,return_inverse=True)
    F=F.reshape(-1,3)
    directed=Counter((a,b) for f in F for a,b in zip(f,np.roll(f,-1)))
    bad=sum(1 for (a,b),c in directed.items() if c!=1 or directed[(b,a)]!=1)
    lo,hi=verts.min(0),verts.max(0)
    vol=(np.cross(p[:,0],p[:,1])*p[:,2]).sum()/6
    print(len(m),'min',lo.round(3),'max',hi.round(3),'size',(hi-lo).round(3),'vol',round(vol,2),'bad edges',bad)
    return bad,vol,hi-lo
