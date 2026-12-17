"""Supporto della sonda assiale. Millimetri, z=0 alla faccia esterna del disco."""
from modello import *
from aste_piane import save,original
import zipfile
kit=out/'Pohl'
kit.mkdir(exist_ok=True)
def c(r,z0,z1,x=0,y=0,n=128):
    return M.cylinder(z1-z0,r,r,n).translate((x,y,z0))

holes=[(10.35,-1.7),(11.55,1.7)]
stem=c(20.5,-3,0)+c(17.3,0,6)+c(8,6,63.6)+c(5.95,63.6,73.8)
stem-=c(3.9,-4,76)
stem-=box((18,-3,-4),(22,3,.1))
stem-=box((-22,-3,-4),(-18,3,.1))
stem-=c(3.2,-4,7,10.95,0)
body=c(17.3,63.6,66)+c(10,66,74)+c(8,74,76.4)
body-=c(6.2,62,78)
for x,y in holes:body-=c(.8,63,66,x,y,48)
cap=c(17.3,74,76.4)-c(8.25,73,78)
assert abs((body^stem).volume())<.0001 and abs((body^cap).volume())<.0001
for x,y in holes:
    wire=c(.12,-6,65.999,x,y,32)
    for k in (stem,body,cap):assert abs((wire^k).volume())<.0001
pack=c(11.92,66.4,73.6)-c(10,66,74)
for k in (stem,body,cap):assert (pack^k).volume()<.0001
lower=original('Disco-aperto')
upper=lower.rotate((180,0,0)).translate((0,0,140))
inner=original('Semiguscio-D040').translate((0,0,10.2))
mount=[lower,upper,inner,inner.rotate((0,0,180))]
for k in (stem,body,cap,pack):
    for other in mount:
        assert abs((k^other).volume())<.0001
        if k is not stem or other is not lower:assert k.min_gap(other,.75)>.65
# Inviluppo continuo di inserimento della parte interna nel foro assiale.
clear=c(17.3,-4,76.4)
print('Giochi di inserimento', [clear.min_gap(k,1) for k in mount])
assert min(clear.min_gap(k,1) for k in mount)>.65
for s in (-1,1):
    assert stem.min_gap(c(.5,-3,15,s*22,0),2)>.7
assert abs(stem.slice(-.05).area()-(stem-lower).slice(-.05).area())<.1
contact=(stem.slice(-.05)^lower.slice(.05)).area()
assert contact>185
print('Area di battuta',contact)
parts=[stem.translate((-22,0,3)),body.translate((22,20,-63.6)),cap.translate((22,-20,-74))]
reloaded=save(kit/'Sonda-Pohl-3-pezzi.stl',parts)
for p in reloaded:
    heights=np.arange(.1,p.bounding_box()[5],.2)
    assert all(len(p.slice(zz).to_polygons())>=2 for zz in heights)
    print('Strati',len(heights))
assert min(one.min_gap(two,10) for n,one in enumerate(parts) for two in parts[:n])>4.9
print('Verifica 3 pezzi, montaggio e corsa OK')
