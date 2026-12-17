"""Generatore dell'avvolgitrice manuale di Pohl. Dimensioni in mm.
Z coincide con il mandrino, Y è verticale. Verifiche geometriche incluse.
"""
from pathlib import Path
from math import sin,cos,atan2,acos,sqrt,tan,radians,degrees,pi
import numpy as np
import manifold3d as md
import trimesh as tr

root=Path(__file__).resolve().parent
src=root.parent/'stampa'
out=root/'stl'
single=out/'singoli'
single.mkdir(parents=True,exist_ok=True)
M,C=md.Manifold,md.CrossSection
report=[]
def ok(s):
    report.append(s)
    print(s,flush=True)
def box(x,y,z,X,Y,Z):
    return M.cube((X-x,Y-y,Z-z)).translate((x,y,z))
def cyl(r,z,Z,x=0,y=0,n=96):
    return M.cylinder(Z-z,r,r,n).translate((x,y,z))
def ring(r,b,h):
    return cyl(r,0,h)-cyl(b,-1,h+1)
def trans(s,x=0,y=0,z=0):
    return s.translate((x,y,z))
def rz(s,t=180):
    return s.rotate((0,0,t))
def flip(s):
    return s.mirror((0,0,1))
def model(t):
    return M(md.Mesh(np.ascontiguousarray(t.vertices,np.float32),np.ascontiguousarray(t.faces,np.uint32)))
def mesh(s):
    assert s.status()==md.Error.NoError and s.volume()>0,s.status()
    m=s.to_mesh()
    return tr.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=False)
def clear(a,b,tag):
    v=(a^b).volume()
    assert abs(v)<0.0001,(tag,v)
def save(t,p,num):
    t.apply_translation([-t.bounds[:,0].mean(),-t.bounds[:,1].mean(),-t.bounds[0,2]])
    t.export(p)
    u=tr.load_mesh(p)
    parts=u.split(only_watertight=False)
    assert u.is_volume and u.is_watertight and len(parts)==num and all(k.is_volume for k in parts),(p,len(parts),u.is_volume,u.is_watertight)
    assert abs(u.bounds[0,2])<0.0001 and max(u.extents[:2])<160,(p,u.bounds)
    return u
solids={}
stls={}
def add(name,s):
    solids[name]=s
    stls[name]=save(mesh(s),single/(name+'.stl'),1)
def plate(name,*items):
    ts=[]
    for spec in items:
        key,x,y,*rr=spec
        t=stls[key].copy()
        if rr:t.apply_transform(tr.transformations.rotation_matrix(radians(rr[0]),[0,0,1]))
        t.apply_translation([x,y,0])
        for prev in ts:
            # Separazione effettiva dei pezzi, inclusi quelli dentro i vani liberi.
            if max(np.maximum(prev.bounds[0]-t.bounds[1],t.bounds[0]-prev.bounds[1])[:2])<3:
                assert model(prev).min_gap(model(t),4)>2.99,(name,spec)
        ts.append(t)
    st=save(tr.util.concatenate(ts),out/(name+'.stl'),len(ts))
    ok(f"{name} | {len(ts)} {'corpo' if len(ts)==1 else 'corpi'} | "+' × '.join(f'{v:.1f}' for v in st.extents)+' mm')
# Le linguette hanno una rampa inferiore. Le due metà entrano lateralmente.
def key(d):
    r=d/2
    t=2 if d==40 else 3.5
    orig=model(tr.load_mesh(src/'componenti'/f'Semiguscio-D{d:03}.stl'))
    wall=cyl(r-.95,0,119.6,n=256)-cyl(r-t+.04,-1,120,n=256)
    pocket=cyl(r-.70,0,119.6,n=256)
    profile=C([np.array([[.6,-3.1],[.6,4.2],[-1.60,4.2],[-3.65,6.25],[-3.65,1.15]])])
    def lug(z,delta=0):
        c=profile.offset(delta,md.JoinType.Miter) if delta else profile
        return trans(c.extrude(11).rotate((90,0,0)),0,r+2,z)
    a=orig
    for z in (28,58,88):
        a=(a+(lug(z)^wall))-rz(lug(z,.23)^pocket)
    b=rz(a)
    for dy in np.linspace(0,t+1,19):
        clear(a,trans(b,y=dy),(d,dy))
    assert (a^trans(b,x=-1)).volume()>1.0,d
    assert (a^trans(b,y=-.8)).volume()>1.0,d
    return a
dima=model(tr.load_mesh(src/'05-Dima-a-gradini-x2.stl'))
for i,d in enumerate(range(40,101,10)):
    a=key(d)
    add(f'Guscio-{d}',a)
    seat=30-4*i
    for s in [trans(dima,z=-seat),trans(flip(dima),z=119.6+seat)]:
        clear(s,a,('dima',d))
        clear(s,rz(a),('dima2',d))
        for sign in (-1,1):
            wire=cyl(.45,-38,160,sign*(d/2+2))
            assert s.min_gap(wire,4)>2.7 and (a+rz(a)).min_gap(wire,4)>.48
    for z,face,probe in ((-seat,-.01,.01),(119.6+seat,119.61,119.59)):
        end=trans(dima if z<0 else flip(dima),z=z)
        assert (end.slice(face)^(a+rz(a)).slice(probe)).area()>140
    if i:clear(prev+rz(prev),a+rz(a),('gusci',d))
    prev=a
ok('Sette diametri, tre denti per bordo maschio. Scorrimento campionato, ritenuta trasversale, dime e gusci adiacenti verificati.')
add('Campione',solids['Guscio-40']^box(-9,-25,19,23,25,39))
add('Dima',dima)
plate('01-Prova-breve',('Campione',-16,0,180),('Campione',16,0))
plate('02-Coppia-40',('Guscio-40',-16,0,180),('Guscio-40',16,0))
plate('03-Dima-x2',('Dima',0,0))

# Le due spalle si stampano con l'esterno sul piatto, i piedi sporgono verso l'interno.
ix=(84**2+30**2-69**2)/168
iy=sqrt(30**2-ix**2)
def side(left):
    s=box(-28,-92,0,112,46,12)
    # Piedi profondi, con passaggi per due viti da legno.
    for x in (-12,96):
        s+=box(x-15,-92,0,x+15,-78,36)
        s-=trans(cyl(2.7,-95,-76).rotate((-90,0,0)),x,0,25)
    for x,r,R,b in [(0,9,11.15,7.15),(84,7.6,9.65,6.15)]:
        s-=cyl(r,-1,13,x)
        s-=cyl(R,-1,b,x)
    for y in (-23,23):
        s-=cyl(4.16,-1,13,84,y)
    if left:
        for x in (-16,16):s-=cyl(1.7,-1,13,x,-49)
    else:
        s-=cyl(3.2,-1,13,ix,iy)
    # Alleggerimento e passaggio per le mani.
    for x,y,r in [(40,-41,17),(46,2,12), (0,26,10),(80,-53,12)]:
        s-=cyl(r,-1,13,x,y)
    return s
L=side(True)
R=side(False)
add('Spalla-manovella',L)
add('Spalla-ruote',R.mirror((1,0,0)))
plate('04-Spalla-manovella',('Spalla-manovella',0,0))
plate('05-Spalla-ruote',('Spalla-ruote',0,0))
# Chiocciola M6 inserita dall'alto in stampa e trattenuta con coperchio.
car=box(-14,-33,-11,14,48,11)
for y in (-23,23):car-=cyl(4.24,-12,12,0,y)
car-=cyl(3.45,-12,12)
car-=cyl(10.5/sqrt(3),5.8,12,n=6)
cap=box(-13,-8,0,13,8,3)-cyl(3.5,-1,4)
for x in (-9.5,9.5):
    car-=cyl(1.68,-12,12,x)
    cap-=cyl(1.68,-1,4,x)
car-=trans(cyl(2.24,-16,16).rotate((0,90,0)),0,39,0)
add('Carrello',car)
add('Coperchio',cap)
handle=cyl(13,0,11)+box(0,-10,0,52,10,11)+cyl(10,0,11,52)
handle-=cyl(4.22,-1,12)
handle-=cyl(2.72,-1,12,52)
add('Manovella',handle)
add('Impugnatura',ring(9,2.95,46))
add('Bussola-sonda',ring(5.96,4.24,12.55))
add('Rondella-sonda',ring(9.35,4.25,3))
plate('06-Manovella-carrello',('Carrello',-51,0),('Manovella',15,28),('Impugnatura',-15,-6),('Coperchio',22,-6),('Bussola-sonda',-15,-30),('Rondella-sonda',7,-30),('Rondella-sonda',32,-30))
# Ruota fonica e barrette ottiche con diaframmi, montaggio sui due distanziali.
disk=ring(39,4.22,1.8)
for i in range(8):
    arc=[(r*cos(t),r*sin(t)) for r,sign in ((36.4,1),(24,-1)) for t in np.linspace(-sign*pi/16,sign*pi/16,12)]
    disk-=trans(rz(C([np.array(arc)]).extrude(4),45*i),z=-1)
bar=box(-26,-56,0,26,-21,7)
for n in (-1,1):
    x=n*33*sin(pi*5/32)
    y=-33*cos(pi*5/32)
    bar-=cyl(1,-1,8,x,y)
    bar-=cyl(1.67,1.3,8,x,y)
    bar-=cyl(2.25,5.6,8,x,y)
    bar-=cyl(1.72,-1,8,n*16,-49)
add('Disco-ottico',disk)
add('Ponte-ottico',bar)
for h in (6,10):add(f'Distanziale-{h}',ring(4,1.7,h))
plate('07-Contaspire',('Disco-ottico',-31,0),('Ponte-ottico',40,20),('Ponte-ottico',40,-20),*[('Distanziale-'+str(h),x,-49) for h,k in ((6,0),(10,1)) for x in (k*25-15,k*25-3)])

# Ingranaggi a evolvente. La sottrazione è sullo spessore al primitivo per ogni ruota.
def profile(n,m):
    a=radians(25)
    r=n*m/2
    b=r*cos(a)
    rf,ra=r-1.25*m,r+m
    def flank(t):
        return pi/(2*n)-.20/(2*r)+tan(a)-a-(sqrt((t/b)**2-1)-acos(b/t))
    pts=[]
    def polar(rad,ang):
        pts.append([rad*cos(ang),rad*sin(ang)])
    for k in range(n):
        c=2*pi*k/n
        radii=np.linspace(max(rf,b),ra,10)
        th=flank(radii[0])
        if rf<b:polar(rf,c-th)
        for t in radii:polar(t,c-flank(t))
        polar(ra,c)
        for t in reversed(radii):polar(t,c+flank(t))
        if rf<b:polar(rf,c+th)
        polar(rf,c+pi/n)
    return C([np.array(pts)])
F=168/58
data={'G27':(27,F,4.22),'G31':(31,F,3.2),'A16':(16,2,4.22),'A68':(68,2,3.2),
      'R16':(16,1.5,4.22),'R24':(24,1.5,3.3),'R68':(68,1.5,3.2)}
profiles={}
for keygear,(n,m,b) in data.items():
    shape=profile(n,m)
    profiles[keygear]=shape
    add(keygear,shape.extrude(8)-cyl(b,-1,9))
plate('08-Campo',('G27',-34,-34),('G31',34,34))
plate('09-Sonda-andata',('A68',0,0),('A16',-66,66))
plate('10-Sonda-ritorno',('R68',-22,0),('R16',54,27),('R24',54,-26))
def phase(p1,p2,n1,n2,angle):
    beta=degrees(atan2(p2[1]-p1[1],p2[0]-p1[0]))
    return beta+180-(180-n1*(beta-angle))/n2
pos={'G27':(0,0),'G31':(84,0),'A16':(0,0),'A68':(84,0),'R16':(0,0),'R24':(ix,iy),'R68':(84,0)}
modes=[('G27','G31'),('A16','A68'),('R16','R24','R68')]
def placed(mode,theta):
    angles=[theta]
    for v,w in zip(mode,mode[1:]):
        n,m,_=data[v]
        k,m2,_=data[w]
        dist=np.linalg.norm(np.subtract(pos[w],pos[v]))
        assert abs(dist-m*(n+k)/2)<1e-6 and m==m2
        angles.append(phase(pos[v],pos[w],n,k,angles[-1]))
    return dict(zip(mode,angles))
for mode in modes:
    for th in np.linspace(0,360/data[mode[0]][0],65):
        ph=placed(mode,th)
        ps=[profiles[k].rotate(ph[k]).translate(pos[k]) for k in mode]
        for j,new in enumerate(ps):
            for old in ps[:j]:assert (old^new).area()<.00001,(mode,th)
    ratio=data[mode[0]][0]/data[mode[-1]][0]
    turns=100 if mode==modes[0] else 30
    ok(f"{' / '.join(mode)} | 65 posizioni | {ratio:.6f} mm/giro | {turns} giri | {turns*ratio:.3f} mm")
# Montaggio nelle coordinate del banco. I componenti standard si rappresentano per ingombro.
standL=trans(L,z=-126)
standR=trans(flip(R),z=126)
disc=trans(disk,z=-146.9)
# Il diaframma guarda il disco.
bridge1=trans(flip(bar),z=-149)
bridge2=trans(bar,z=-143)
crank=trans(handle,z=-180)
grip=trans(solids['Impugnatura'],52,0,-229)
rods=[cyl(4,-125,125,84,y) for y in (-23,23)]
feed=cyl(3,-150,170,84)
spindle=cyl(4,-190,170)
supports=[standL,standR,disc,bridge1,bridge2,crank,grip,*rods,feed,spindle]
for i,a in enumerate(supports):
    for b in supports[:i]:clear(a,b,'sostegni')
for mode in modes:
    for keygear,deg in placed(mode,0).items():
        g=trans(rz(solids[keygear],deg),*pos[keygear],140)
        for item in supports:clear(g,item,keygear)
# Verifica dei raggi spazzati nella corsa e dello spazio per i dadi di serraggio M8.
def carriage(z):
    return trans(car+trans(cap,z=11),84,0,z)
for z in (-46,-43.55,-3.53,0,3.53,43.55,46):
    q=carriage(z)
    for it in supports:clear(q,it,'corsa')
    clear(q,cyl(51.5,-90,90),'raggio massimo')
ok('Alberi, spalle, ruota ottica e portaled. Controllate sette posizioni del carrello e tre treni di ruote.')
# Fasi ricavate dal disco esportato. I raggi in quadratura attraversano otto finestre.
def beams(deg):
    cut=rz(disk,deg)
    state=0
    for bit,n in enumerate((-1,1)):
        x=n*33*sin(pi*5/32)
        y=-33*cos(pi*5/32)
        if (cut^cyl(.2,-1,3,x,y,n=8)).volume()>.11:state|=1<<bit
    return state
seq=[beams(deg) for deg in np.arange(0,361,2)]
jumps=[(u,v) for u,v in zip(seq,seq[1:]) if u!=v]
assert len(jumps)==32 and all(u^v in (1,2) for u,v in jumps)
assert len(set(jumps))==4
ok('Disco e raggi a 33 mm. Un giro campionato ogni 2 gradi produce 32 transizioni di Gray.')
# Controllo degli adattatori sull'esploratrice preesistente.
sonda=tr.load_mesh(src/'04-Sonda-tre-pezzi-x1.stl')
spool,flange=sorted(sonda.split(),key=lambda t:t.extents[2],reverse=True)[1:]
def center(t):
    return trans(model(t),*list(-t.bounds.mean(0)[:2]))
spool=center(spool)
flange=trans(center(flange),z=10.4)
for w in (spool,flange):
    clear(w,solids['Bussola-sonda'],'bussola')
    clear(w,trans(solids['Rondella-sonda'],z=12.801),'rondella')
ok('Bussola e rondelle della sonda verificate sul modello originale.')
(root/'controlli.txt').write_text('\n'.join(report)+'\n',encoding='utf-8')
