"""Semigusci e attacco per il supporto importato. Tutte le quote sono in millimetri."""
import sys,struct,math
from pathlib import Path
import numpy as np
from analisi import out,base,read,split,stats,dt
sys.path.insert(0,str(base/'lib'))
import manifold3d as md
M=md.Manifold
folder=out/'Kit'
folder.mkdir(exist_ok=True)
wall=2.0
ribs=1.
length=119.6
notch=5.6
depth=5.4
small=2.6
small_depth=1.4
pitch=5.
sep=.10
h=10.2
rad=list(range(20,51,5))
def box(lo,hi):
    return M.cube(np.subtract(hi,lo)).translate(lo)
def solid(data):
    v,f=np.unique(data['pts'].reshape(-1,3),axis=0,return_inverse=True)
    return M(md.Mesh(v.astype('float32'),f.reshape(-1,3).astype('uint32')))
def write(mesh,path):
    assert mesh.status()==md.Error.NoError and mesh.volume()>0 and len(mesh.decompose())==1,(path,mesh.status(),len(mesh.decompose()))
    m=mesh.to_mesh()
    pts=m.vert_properties[m.tri_verts,:3]
    face=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
    sizes=np.linalg.norm(face,axis=1)
    assert sizes.min()>1e-8,(path,sizes.min())
    data=np.zeros(len(face),dt)
    data['pts']=pts
    data['normal']=face/sizes[:,None]
    path.write_bytes(b'Bobina - dimensioni in mm'.ljust(80,b' ')+struct.pack('<I',len(data))+data.tobytes())
    healed=solid(read(path))
    assert healed.status()==md.Error.NoError and len(healed.decompose())==1 and healed.genus()==mesh.genus()
    assert abs(mesh.volume()-healed.volume())<.05
    print(path.name,round(healed.volume(),2),np.round(healed.bounding_box(),3))
    return healed
def shell(r,L=length,stub=False):
    # La corona è ricavata con la parete da un solo profilo. Spalle smussate.
    p=[(r-wall,0),(r,0),(r,8),(r+ribs,9),(r+ribs,10.2),(r,11.2)]
    if not stub:p+= [(a,L-b) for a,b in reversed(p)]
    else:p+=[(r,L),(r-wall,L)]
    mesh=M.revolve(md.CrossSection([p]),256)
    mesh=mesh ^ box((sep,-62,-1),(62,62,L+1))
    # Luce per il filo attraverso i bordini, senza intaccare tutta la parete.
    mesh-=box((r-.055,-1.2,-1),(62,1.2,L+1))
    for z in ([0] if stub else [L]):
        mesh-=box((-1,-notch/2,-1),(62,notch/2,depth))
        mesh-=box((-1,-62,-1),(small/2,62,small_depth))
        if z>0:
            mesh-=box((-1,-notch/2,L-depth),(62,notch/2,L+1))
            mesh-=box((-1,-62,L-small_depth),(small/2,62,L+1))
    return mesh
def no_clash(a,b):
    v=(a^b).volume()
    assert abs(v)<.00001,v
    return a.min_gap(b,3)
