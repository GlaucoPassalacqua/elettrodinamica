"""Esporta la vista 3D offline con gli stessi solidi dei piani di stampa."""
from genera import *
import base64,json
def enc(arr):
    return base64.b64encode(arr.tobytes()).decode()
items=[]
def put(s,group='fisso',color='blu',pivot=(0,0),spin=0):
    m=s.to_mesh()
    p=m.vert_properties[:,:3].copy()
    p[:,:2]-=pivot
    assert abs(p).max()<327 and m.tri_verts.max()<65535
    items.append([group,color,pivot,spin,enc(np.round(p*100).astype('<i2')),enc(m.tri_verts.astype('<u2'))])
put(box(-69,-107,-158,150,-92,167),color='legno')
put(standL)
put(standR)
for x in (-12,96):
    for z in (-101,101):
        put(cyl(5,0,3,n=6).rotate((-90,0,0)).translate((x,-78,z)),color='nero')
for s in rods+[feed,spindle]:
    put(s,color='acciaio')
for x,r,w,h in ((0,11,4,7),(84,9.5,3,6)):
    for z in (-126,126-h):
        put(trans(ring(r,w,h),x,0,z),color='acciaio')
def nut(r,x,z,grp='fisso',spin=0):
    put(cyl(7.5 if r==4 else 5.7,z,z+(6.5 if r==4 else 5),x,0,6)-cyl(r,z-1,z+8,x),grp,'metallo',(x,0),spin)
for h in (-188,-168,-154.5,-144.9,-113,106,132.5,149):
    nut(4,0,h,'rotore',1)
for h in (-134,-112,106,128,134,149):
    nut(3,84,h)
put(crank,'rotore','verde',spin=1)
put(grip,'rotore','ambra',spin=1)
put(cyl(2.5,-231,-168,52),'rotore','acciaio',spin=1)
put(cyl(4.5,-232,-229,52,0,6),'rotore','metallo',spin=1)
put(disc,'ottico','nero',spin=1)
for br in (bridge1,bridge2):
    put(br,'ottico','verde')
for x in (-16,16):
    put(cyl(1.5,-160,-109,x,-49),'ottico','acciaio')
    for z,h in ((-149,6),(-136,10)):
        put(trans(ring(4,1.7,h),x,-49,z),'ottico','ambra')
for x in (-1,1):
    for z in (-157,-138):
        put(cyl(1.55,z,z+4,x*33*sin(pi*5/32),-33*cos(pi*5/32)),'ottico','ambra')
put(trans(car,84),'guida','verde')
put(trans(cap,84,0,11),'guida','blu')
put(trans(cyl(2,-23,18).rotate((0,90,0)),84,39,0),'guida','avorio')
for x in (74.5,93.5):
    put(cyl(2.9,14,16,x,0,6),'guida','metallo')
for mode in modes:
    ph=placed(mode,0)
    ratios=placed(mode,1)
    for k in mode:
        put(trans(rz(solids[k],ph[k]),*pos[k],140),mode[0],
            'ambra' if k==mode[0] else ('verde' if k=='R24' else 'azzurro'),pos[k],ratios[k]-ph[k])
put(cyl(3,111,156,ix,iy),'R16','acciaio')
put(cyl(5.5,149,154,ix,iy,6),'R16','metallo')
put(trans(dima,z=-89.8),'campo','blu',spin=1)
put(trans(flip(dima),z=89.8),'campo','blu',spin=1)
for z in (-97,90.5):nut(4,0,z,'campo',1)
a=trans(solids['Guscio-40'],z=-59.8)
put(a,'campo','azzurro',spin=1)
put(rz(a),'campo','azzurro',spin=1)
for k in (spool,flange,solids['Bussola-sonda']):
    put(trans(k,z=-6.4),'sonda','verde',spin=1)
for z in (-9.4,6.4):put(trans(solids['Rondella-sonda'],z=z),'sonda','avorio',spin=1)
for z in (-15.9,9.4):nut(4,0,z,'sonda',1)
# Vista dell'incastro, separazione laterale con la stessa geometria.
sample=trans(solids['Campione'],z=-29)
put(sample,'prova','verde')
put(rz(sample),'mobile','azzurro')
lib=root.parent/'sorgenti'
html=(root/'vista.html').read_text(encoding='utf-8-sig')
html=html.replace('@@DATA@@',json.dumps(items,separators=(',',':'))).replace('@@THREE@@',(lib/'three160.min.js').read_text(encoding='utf-8-sig')).replace('@@LICENSE@@',(lib/'three-license.txt').read_text(encoding='utf-8-sig'))
(root/'Avvolgitrice-3D.html').write_text(html,encoding='utf-8')

# Dati temporanei per la tavola statica e per la verifica fuori dal browser.
tmp=root.parent/'build'
tmp.mkdir(exist_ok=True)
(tmp/'tavola.json').write_text(json.dumps(items),encoding='utf-8')
