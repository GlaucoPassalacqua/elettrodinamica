from modello import *
target=out/'Centro-libero'
target.mkdir(exist_ok=True)
def cylinder(r,z0,z1,x=0,y=0,n=96):
    return M.cylinder(z1-z0,r,r,n).translate((x,y,z0))
d=62/math.sqrt(2)
source=solid(read(out/'Mezza-bobina-pulita.stl')).translate((-2,-.005,0))
base2=source-cylinder(18.01,-2,76,n=256)
ears=[]
for i in [45,135,225,315]:
    ear=(box((46,-8.5,0),(62,8.5,10))+cylinder(8.5,0,10,62,0))-cylinder(2.75,-1,11,62,0)
    # Solo la zona esterna, senza coprire i fori del filo.
    base2+=ear.rotate((0,0,i))
    ears.append((62*math.cos(math.radians(i)),62*math.sin(math.radians(i))))
bottom=write(base2,target/'Disco-aperto.stl')
top=bottom.rotate((180,0,0)).translate((0,0,140))
# Centraggio cilindrico su entrambe le orecchie, spallamento lungo 120 mm.
post=(cylinder(5.5,0,120)+cylinder(2.5,-8.8,128.8))
post=write(post.translate((0,0,8.8)),target/'Distanziale.stl')
posts=[post.translate((a,b,1.2)) for a,b in ears]
for part in posts:
    assert (part^bottom).volume()<.001 and (part^top).volume()<.001
