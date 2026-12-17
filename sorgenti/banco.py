from modello import *
from aste_piane import original, model
import json,base64
kit=out/'Pohl'
models={}
def include(key,obj):
    assert obj.status()==md.Error.NoError and obj.volume()>0,key
    me=obj.to_mesh()
    v=me.vert_properties[:,:3]
    ids=me.tri_verts
    assert abs(v).max()<327 and ids.max()<65535
    models[key]=[base64.b64encode(k.tobytes()).decode() for k in (np.round(v*100).astype('<i2'),ids.astype('<u2'))]
def cyl(r,z0,z1):
    return M.cylinder(z1-z0,r,r,128).translate((0,0,z0))
def X(o):
    return o.rotate((90,0,90)).translate((0,0,85))
disc=original('Disco-aperto')
include('disc',X(disc))
include('far',X(disc.rotate((180,0,0)).translate((0,0,140))))
d=62/math.sqrt(2)
rod=model()[0].translate((68.8,0,-3.9)).rotate((0,-90,0))
posts=[X(rod.rotate((0,0,a)).translate((s*d,t*d,1.2))) for a,(s,t) in enumerate([(1,1),(1,-1),(-1,1),(-1,-1)])]
for j,p in enumerate(posts):include('p'+str(j),p)
for i in range(40,101,10):
    half=original(f'Semiguscio-D{i:03d}').translate((0,0,10.2))
    include('s'+str(i),X(half+half.rotate((0,0,180))))
parts=sorted([solid(k) for k in split(read(kit/'Sonda-Pohl-3-pezzi.stl'))],key=lambda o:-o.bounding_box()[5])
for j,(k,shift) in enumerate(zip(parts,[(22,0,-3),(-22,-20,63.6),(-22,20,74)])):
    include('m'+str(j),X(k.translate(shift)))
# Sella appoggiata al bordo del disco, con due sedi per le orecchie.
cradle=box((-.0,-60,16),(10,60,48))-X(cyl(55,-1,11))
for sign in (-1,1):
    cradle-=X(cyl(8.9,-1,11).translate((sign*d,-d,0)))
    cradle-=box((-1,sign*d-8.9,85-d),(11,sign*d+8.9,50))
cradle-=X(disc)
cradle-=X(disc.rotate((180,0,0)).translate((0,0,10)))
include('cradle',cradle)
print('Intersezioni appoggi',[(cradle^X(disc)).volume(),(cradle.translate((130,0,0))^X(disc.rotate((180,0,0)).translate((0,0,140)))).volume()])
assert all((p^cradle).volume()<.001 for p in posts)
assert abs((cradle^X(disc)).volume())<.001
assert abs((cradle.translate((130,0,0))^X(disc.rotate((180,0,0)).translate((0,0,140)))).volume())<.001
ring=X(cyl(18,-42,-3)-cyl(14.8,-44,0))
stalk=box((-36,-7,31),(-16,7,69))
include('holder',ring+stalk)
assert abs(((ring+stalk)^X(cyl(3.2,-48,-2).translate((10.95,0,0)))).volume())<.00001
for c in [cradle,cradle.translate((130,0,0))]:assert c.min_gap(X(cyl(20.5,-150,78)),8)>7.8
assert -28-100-20>=-162 and -28+20<=-7
assert -100+76.4<0
def roundbox(x,y,l,w,r,z0,z1):
    return M.batch_hull([cyl(r,z0,z1).translate((x+i*(l/2-r),y+j*(w/2-r),0)) for i in [-1,1] for j in [-1,1]])
include('plinth',roundbox(-3,-16,350,194,10,5,16))
include('baseEdge',roundbox(-3,-16,348,192,9,3,7))
include('tray',roundbox(62,-86,201,46,5,16.05,24))
include('slide',roundbox(-28,0,40,59,4,22,32))
include('lock',roundbox(-28,-20,12,12,5,32,41))
html=(base/'banco.html').read_text(encoding='utf-8')
for k,ss in [('@@GEO@@',json.dumps(models)),('@@THREE@@',(base/'three160.min.js').read_text(encoding='utf-8')),('@@LICENSE@@',(base/'three-license.txt').read_text(encoding='utf-8'))]:html=html.replace(k,ss)
(kit/'Banco-3D.html').write_text(html,encoding='utf8')
