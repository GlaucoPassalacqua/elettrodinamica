from modello import *
from aste_piane import original,save
from zipfile import ZipFile,ZIP_DEFLATED
import re
kit=out/'Pohl'
printroot=out/'Stampa-21-pezzi'
alts=printroot/'Alternative'
files={'01-Sette-semigusci-x2.stl':(alts/'01A-Sette-semigusci.stl',7),
       '02-Disco-e-due-aste-x2.stl':(alts/'01B-Disco-e-due-aste.stl',7),
       '03-Piastra-x1.stl':(printroot/'02-Piastra-stampare-1-volta.stl',1),
       '04-Sonda-tre-pezzi-x1.stl':(kit/'Sonda-Pohl-3-pezzi.stl',3),
       '05-Dima-a-gradini-x2.stl':(kit/'Dima-universale-stampare-2-volte.stl',1)}
def cyl(r,z0,z1):
    return M.cylinder(z1-z0,r,r,256).translate((0,0,z0))
disc=original('Disco-aperto')
discs=[disc,disc.rotate((180,0,0)).translate((0,0,140))]
shells=[]
for d in range(40,101,10):
    m=original(f'Semiguscio-D{d:03d}').translate((0,0,10.2))
    shells.append(m+m.rotate((0,0,180)))
for k,r in enumerate(range(20,51,5)):
    # Inviluppo massimo di 100 spire centrate, ciascuna di diametro 0,884.
    pack=cyl(r+.884,25.8,114.2)-cyl(r,25,115)
    if k<6:assert pack.min_gap(shells[k+1],2)>.60
    for sign,lo,hi in [(1,-2,22.7),(-1,117.3,142)]:
        x=r+2
        path=M.cylinder(hi-lo,.442,.442,48).translate((x,0,lo))
        # Raccordo tra il foro e il filo vicino al bordo dell'avvolgimento.
        z=22.7 if sign==1 else 117.3
        start=r+.65
        cross=box((min(x,start)-.442,-.442,z-.442),(max(x,start)+.442,.442,z+.442))
        path+=cross
        path+=M.cylinder(3.1,.442,.442,48).translate((start,0,22.7 if sign==1 else 114.2))
        gaps=[path.min_gap(p,2) for p in discs+shells]
        assert all((path^p).volume()<.00001 for p in discs+shells)
        # Raccordo graduale al posto degli spigoli della prova di ingombro.
        # Una linea centrale estrusa di 0,01 mm controlla la distanza libera.
        # Il filo è da 0,884 mm. L'ultimo tratto si appoggia sul supporto.
        pts=[(x,0,-1)]
        for u in np.linspace(0,1,25):
            pts.append((x-1.36*(1-math.cos(math.pi*u))/2,0,17+6.5*u))
        for t in np.linspace(0,math.pi/2,25)[1:]:
            rho=r+.64-.13*math.sin(t)**2
            phi=sign*2.742*(1-math.cos(t))/rho
            pts.append((rho*math.cos(phi),rho*math.sin(phi),23.5+2.742*math.sin(t)))
        pts=np.array(pts)
        if sign==-1:pts[:,2]=140-pts[:,2]
        delta=np.array([[a,b,c] for a in [-.01,.01] for b in [-.01,.01] for c in [-.01,.01]])
        neighbours=[discs[(1-sign)//2],*shells[k:k+2]]
        gap=1
        for start,end in zip(pts,pts[1:]):
            piece=M.hull_points(np.vstack([start+delta,end+delta]))
            gap=min(gap,*[piece.min_gap(neighbour,1) for neighbour in neighbours])
        print('Curva',x,sign,round(gap-.442,4))
        assert gap>.45
for name,(p,n) in files.items():
    data=read(p)
    assert len(split(data))==n
    extent=np.ptp(data['pts'].reshape(-1,3),axis=0)
    assert np.all(extent<=[145,148,121])
    print(name,extent)
notes='''Due bobine per l’esperimento di Pohl

Prima di stampare, leggere la scheda. Usare filamento PETG non caricato,
scala 100%, millimetri e facce di appoggio come nei file. Il suffisso x2
indica due stampe dello stesso file, il suffisso x1 una sola stampa.
I gruppi 01, 02 e 03 sostituiscono il precedente pacchetto da 21 pezzi.
Chi ha già stampato quei componenti deve aggiungere solo 04 e 05.

01  Due stampe per ottenere sette coppie di semigusci.
02  Due stampe per ottenere i due dischi e le quattro aste. Conservare
    gli appoggi sotto i perni durante la stampa. Toglierli a freddo.
    Per le aste, strati da 0,20 mm incluso il primo. Non separare i corpi
    e non usare la disposizione automatica dello slicer.
03  Una sola piastra. Per collegare il rame servono contatti metallici.
04  Un portasonda, un rocchetto e una rondella. Una stampa.
05  Due dime universali da usare insieme, solo durante l’avvolgimento.

Controllare brim, ponti, scassi e ingombro nel proprio slicer. I modelli
sono stati controllati in digitale. Verificare su un solo diametro gli
accoppiamenti e l’uscita del filo prima di completare i sette avvolgimenti.
Servono una taratura e una protezione adeguate al galvanometro effettivo.
'''
archive=kit/'Pohl-stampa-e-montaggio.zip'
with ZipFile(archive,'w',ZIP_DEFLATED) as z:
    for name,(p,n) in files.items():z.write(p,name)
    z.writestr('LEGGIMI.txt',notes.encode('utf-8-sig'))
    z.write(kit/'Due-bobine-Pohl.pdf','Due-bobine-Pohl.pdf')
with ZipFile(archive) as z:
    assert z.testzip() is None and len(z.namelist())==7
    assert all(z.read(name)==p.read_bytes() for name,(p,n) in files.items())
print('OK',archive)
