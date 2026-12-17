"""Aste con spianatura e appoggi indipendenti. Quote in mm."""
from modello import *
from itertools import product, combinations
pieces = out/'Variante-35'/'Pezzi'
dest = out/'Stampa-21-pezzi'
options = dest/'Alternative'
options.mkdir(parents=True,exist_ok=True)
axis_z = 3.9
def original(name):
    return solid(read(pieces/(name+'.stl')))

def save(path,objs):
    arrays=[]
    for obj in objs:
        assert obj.status()==md.Error.NoError and len(obj.decompose())==1
        mesh=obj.to_mesh()
        pts=mesh.vert_properties[mesh.tri_verts,:3]
        normal=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
        lengths=np.linalg.norm(normal,axis=1)
        assert min(lengths)>1e-8
        data=np.zeros(len(pts),dt)
        data['pts']=pts
        data['normal']=normal/lengths[:,None]
        arrays.append(data)
    arr=np.concatenate(arrays)
    path.write_bytes(b'Bobina. Unita mm. Appoggi dei perni rimovibili.'.ljust(80,b' ')+struct.pack('<I',len(arr))+arr.tobytes())
    loaded=read(path)
    parts=split(loaded)
    assert len(parts)==len(objs)
    for stl in parts:
        obj=solid(stl)
        bad,volume,dimensions=stats(stl)
        assert bad==0 and volume>0 and obj.status()==md.Error.NoError
        assert abs(obj.bounding_box()[2])<.00001 and len(obj.decompose())==1
    result=[]
    start=0
    for src,buf in zip(objs,arrays):
        test=solid(loaded[start:start+len(buf)])
        start+=len(buf)
        assert test.status()==md.Error.NoError and len(test.decompose())==1
        assert abs(test.volume()/src.volume()-1)<.00001 and src.genus()==test.genus()
        assert np.allclose(test.bounding_box(),src.bounding_box(),atol=2e-5,rtol=0)
        result.append(test)
    print(path.name,len(result),'ingombro',np.ptp(loaded['pts'].reshape(-1,3),axis=0))
    return result

def model():
    full=original('Distanziale').rotate((0,90,0)).translate((-68.8,0,axis_z))
    rod=full ^ box((-70,-7,0),(70,7,10))
    # La sella riprende la superficie del perno ribassata di uno strato.
    seat=box((60.55,-1.9,0),(68.8,1.9,2.1))-full.translate((.001,0,-.2))
    foot=box((60.55,-3.5,0),(69.55,3.5,.4))
    shoe=seat+foot
    return [rod,shoe,shoe.mirror((1,0,0))]

def test(rod,one,two):
    footprint=rod.slice(.00001)
    print('Area spianatura',footprint.area(),'mm2')
    assert 920<footprint.area()<940
    assert np.allclose(rod.bounding_box(),[-68.8,-5.5,0,68.8,5.5,9.4],atol=1e-4)
    for sign,seat in ((1,one),(-1,two)):
        clearance=seat.min_gap(rod,.6)
        assert (seat^rod).is_empty() and .115<clearance<.21
        # Per ogni linea a y fisso controlla la distanza verticale dei due profili.
        for y in np.linspace(-1.85,1.85,35):
            probe=box((sign*65-.01,y-.0001,-1),(sign*65+.01,y+.0001,10))
            gap=(rod^probe).bounding_box()[2]-(seat^probe).bounding_box()[5]
            assert .199<gap<.205, gap
        for z in np.arange(.1,2.1,.2):assert seat.slice(z).area()>1
    for z in np.arange(.1,9.4,.2):
        assert rod.slice(z).area()>0
    upright=rod.translate((68.8,0,-axis_z)).rotate((0,-90,0))
    baseline=original('Distanziale')
    for z1,z2 in [(-.1,8.7999),(128.8001,138)]:
        region=box((-6,-6,z1),(6,6,z2))
        pin=upright^region
        assert abs((pin-(baseline^region)).volume())<.0003
        assert abs(((baseline^region)-pin).volume())<.0003
        assert np.allclose(np.diff(np.array(pin.bounding_box()).reshape(2,3),axis=0),[5,5,8.8],atol=.0002)
    disc=original('Disco-aperto')
    top=disc.rotate((180,0,0)).translate((0,0,140))
    d=62/math.sqrt(2)
    for i,j in product((-1,1),repeat=2):
        mounted=upright.translate((i*d,j*d,1.2))
        for end in (disc,top):
            assert abs((end^mounted).volume())<.001
            tip=mounted ^ box((-80,-80,0 if end is disc else 130.01),(80,80,9.99 if end is disc else 140))
            assert .246<tip.min_gap(end,1)<.251
    print('Verificati 8 innesti con perni invariati e gioco radiale 0,25 mm.')

if __name__=='__main__':
    elements=save(options/'Asta-orizzontale.stl',model())
    test(*elements)
    save(options/'Asta-senza-appoggi.stl',elements[:1])
    save(options/'Quattro-aste.stl',[k.translate((0,y,0)) for y in (-27,-9,9,27) for k in elements])
