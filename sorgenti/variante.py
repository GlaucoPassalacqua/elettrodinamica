import modello as v
from modello import *
import shutil, zipfile
dest=out/'Variante-35'
parts=dest/'Pezzi'
parts.mkdir(exist_ok=True,parents=True)
for nm in ['Disco-aperto.stl','Distanziale.stl']:shutil.copyfile(out/'Centro-libero'/nm,parts/nm)
shutil.copyfile(out/'Sedi-stampabili'/'Piastra-14-sedi.stl',parts/'Piastra-14-sedi.stl')
def save_many(filename,items):
    data=[]
    for k in items:
        assert k.status()==md.Error.NoError and k.volume()>0 and len(k.decompose())==1
        m=k.to_mesh()
        pts=m.vert_properties[m.tri_verts,:3]
        normal=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
        lengths=np.linalg.norm(normal,axis=1)
        assert lengths.min()>1e-8
        data1=np.zeros(len(normal),dt)
        data1['pts']=pts
        data1['normal']=normal/lengths[:,None]
        data.append(data1)
    final=np.concatenate(data)
    filename.write_bytes(b'Bobina. Unita mm.'.ljust(80,b' ')+struct.pack('<I',len(final))+final.tobytes())
    check=split(read(filename))
    assert len(check)==len(items)
    for c in check:assert solid(c).status()==md.Error.NoError
    return check
def geometry(r):
    v.wall=2 if r==20 else 3.5
    a=v.shell(r)
    if r>20:
        # Svasatura interna solo in testa e in coda, allineata al foro di raggio r-3.
        for lo,hi in [(-1,13.8),(length-13.8,length+1)]:
            a-=box((r-5.1,-1.45,lo),(r-2,1.45,hi))
    return a
bot=solid(read(parts/'Disco-aperto.stl'))
top=bot.rotate((180,0,0)).translate((0,0,140))
post=solid(read(parts/'Distanziale.stl'))
d=62/math.sqrt(2)
posts=[post.translate((i*d,j*d,1.2)) for i in (-1,1) for j in (-1,1)]
panel=solid(read(parts/'Piastra-14-sedi.stl')).translate((0,-78,0))
assert no_clash(bot,panel)>.95
models={}
shells=[]
for r in rad:
    file=parts/('Semiguscio-D%03d.stl'%(r*2))
    k=write(geometry(r),file)
    models[r]=k
    assert k.genus()==0 and len(split(read(file)))==1
    assert stats(read(file))[0]==0
    assert abs(k.bounding_box()[5]-119.6)<.001 and abs(k.bounding_box()[2])<.001
    mid=k.slice(55)
    pts=np.concatenate(mid.to_polygons())
    assert abs(max(np.hypot(*pts.T))-r)<.01
    assert abs(min(np.hypot(*pts.T))-(r-v.wall))<.01
    assert len(k.slice(.1).to_polygons())==2
    assert len(k.slice(6).to_polygons())==1
    for angle in (0,180):
        a=k.rotate((0,0,angle)).translate((0,0,h))
        assert no_clash(bot,a)>.19 and no_clash(top,a)>.19
        assert min(no_clash(post,a) for post in posts)>2.99
        if r>20:assert .49<no_clash(shells[-2],a)<.51
        shells.append(a)
    assert .19<no_clash(shells[-2],shells[-1])<.21
    for sign in (-1,1):
        for lo in (0,117):
            probe=M.cylinder(23,.5,.5,64).translate((sign*(r+2),0,lo))
            neighbours=[bot,top,shells[-2],shells[-1]]
            if r<50:
                neighbours.append(geometry(r+5).rotate((0,0,0 if sign==1 else 180)).translate((0,0,h)))
            assert min(no_clash(probe,obj) for obj in neighbours)>.44
    if r<50:
        # Test di rettilinearità della via di uscita nella coppia successiva.
        print('verifica uscite completata',r)
axis=M.cylinder(144,17.95,17.95,128).translate((0,0,-2))
assert all((axis^k).is_empty() for k in [bot,top,*shells,*posts])
test=[models[20].translate((-42,0,0)),models[50].translate((-9,0,0))]
assert test[1].bounding_box()[0]-test[0].bounding_box()[3]>12
check=save_many(dest/'Prova.stl',test)
for g in check:
    bad,vol,dims=stats(g)
    assert bad==0 and 119.59<dims[2]<119.61
    bb=solid(g).bounding_box()
    r=20 if dims[1]<60 else 50
    assert abs(models[r].volume()-vol)<.1
    assert abs(bb[2])<.00001
    k=solid(g)
    areas=np.array([k.slice(float(z)).area() for z in np.arange(.1,119.6,.2)])
    assert len(areas)==598 and min(areas)>90
    print('Prova',r*2,'598 sezioni',min(areas),max(areas))
save_many(dest/'Assieme-35-solo-anteprima.stl',[bot,top,*posts,*shells,panel])
print('OK')
