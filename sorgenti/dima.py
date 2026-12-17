from modello import *
from aste_piane import original,save
kit=out/'Pohl'
kit.mkdir(exist_ok=True)
def c(r,z0,z1):
    return M.cylinder(z1-z0,r,r,192).translate((0,0,z0))
radii=[18,21.5,26.5,31.5,36.5,41.5,46.5]
mandrel=c(51.5,0,6)
for i,r in enumerate(radii):
    z=6+4*(6-i)
    mandrel+=c(r-.35,z,z+4)
mandrel-=c(4.3,-1,36)
for x in (-56,13):
    mandrel-=box((x,-3.3,-1),(x+43,3.3,36))
part=kit/'Dima-universale-stampare-2-volte.stl'
mandrel=save(part,[mandrel])[0]
for z in np.arange(.1,34,.2):assert len(mandrel.slice(z).to_polygons())==2
for i,r in enumerate(radii):
    d=40+i*10
    half=original(f'Semiguscio-D{d:03d}')
    pair=half+half.rotate((0,0,180))
    seat=6+4*(6-i)
    bot=mandrel.translate((0,0,-seat))
    top=bot.rotate((180,0,0)).translate((0,0,119.6))
    pads=[]
    for endpoint,face,probe in [(bot,-.01,.01),(top,119.61,119.59)]:
        assert abs((pair^endpoint).volume())<.0001
        area=(endpoint.slice(face)^pair.slice(probe)).area()
        pads.append(round(area,2))
        assert area>140
        assert endpoint.min_gap(c(4,-42,162),1)>.27
        for side in (-1,1):
            wire=c(.45,-38,160).translate((side*(d/2+2),0,0))
            assert endpoint.min_gap(wire,4)>2.7
            assert pair.min_gap(wire,4)>.48
    plug=bot^box((-55,-55,.1),(55,55,3.9))
    gap=pair.min_gap(plug,.5)
    print(d,'gap',round(gap,3),'superfici',pads,'estensione',119.6+2*seat)
    assert .33<gap<.36
