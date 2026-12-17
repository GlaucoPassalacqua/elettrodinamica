from pathlib import Path
import numpy as np, trimesh as tr, zipfile, shutil
root=Path(__file__).resolve().parents[1]/'stampa'
out=root.parent/'build'/'Stampa-separata'
singoli=out/'Singoli'
singoli.mkdir(exist_ok=True,parents=True)
def load(p): return tr.load_mesh(p)
def inp(n):return next(root.glob(f'0{n}-*.stl'))
def save(m,path,n=1):
 m.export(path)
 k=load(path)
 assert len(k.split(only_watertight=False))==n and k.is_volume and k.is_watertight and abs(k.bounds[0,2])<0.00005 and abs(k.volume-m.volume)<.1
 assert max(k.extents[:2])<=148
 print(path.name,n,np.round(k.extents,2))
def center(m,x=0,y=0):
 u=m.copy()
 u.apply_translation([x-u.bounds[:,0].mean(),y-u.bounds[:,1].mean(),-u.bounds[0,2]])
 return u
for n,dest in [(1,'01-Gusci-x2.stl'),(2,'02-Disco-e-aste-x2.stl'),(5,'04-Dima-x2.stl')]:
 shutil.copyfile(inp(n),out/dest)
 k=load(out/dest)
 assert k.is_volume and k.is_watertight and max(k.extents[:2])<148
parts=sorted(load(inp(4)).split(),key=lambda m:-m.extents[2])
group=[center(load(inp(3)),0,-25)]+[center(m,x,25) for x,m in zip([-48,0,48],parts)]
for i,m in enumerate(group):
 for j in group[:i]:
  gap=np.max(np.maximum(m.bounds[0,:2]-j.bounds[1,:2],j.bounds[0,:2]-m.bounds[1,:2]))
  assert gap>7
g=tr.util.concatenate(group);save(center(g),out/'03-Piastra-e-sonda-x1.stl',4)
for m,label in zip(group,['Piastra-14-sedi','Portasonda','Rocchetto','Rondella']):save(center(m),singoli/(label+'-x1.stl'))
for m in sorted(load(inp(1)).split(),key=lambda m:m.extents[1]):save(center(m),singoli/f'Semiguscio-D{round(m.extents[1]-2):03d}-x2.stl')
save(load(root/'componenti/Disco-aperto.stl'),singoli/'Disco-x2.stl')
save(load(root/'componenti/Asta-orizzontale.stl'),singoli/'Asta-orizzontale-con-appoggi-x4.stl',3)
save(load(inp(5)),singoli/'Dima-x2.stl')
assert len(list(singoli.glob('*.stl')))==14
(out/'LEGGIMI.txt').write_text("""BOBINE DI POHL  |  PEZZI SEPARATI  |  DIMENSIONI IN MILLIMETRI

Usa i quattro piani numerati oppure i singoli pezzi, senza sommarli.
Le copie indicate nel nome valgono per tutto il file. Scala 100%.

01   2 copie    Sette semigusci per copia. Accoppia quelli di uguale diametro.
02   2 copie    Un disco e due aste distese per copia. In totale due dischi e quattro aste.
03   1 copia    Piastra a 14 sedi, portasonda, rocchetto e rondella. Quattro solidi staccati.
04   2 copie    Dima provvisoria per l’avvolgimento dei gusci.

Sono sette stampe se ogni copia occupa un piano. Il piano 02 richiede 139,1 × 147 mm utili,
il piano 03 è largo 144 mm. Verifica gli spazi per l'adesione nel programma della stampante.
Non applicare la disposizione automatica ai corpi. Le aste hanno appoggi rimovibili sotto i
perni. Usa strati da 0,20 mm incluso il primo e stacca gli appoggi a freddo.
I file nella cartella Singoli consentono di ristampare una parte o di adattare la disposizione.

Sono incluse le parti delle bobine, le dime e la piastra di collegamento manuale.
La base da banco, le selle, il carrello con guide e blocco e il pannello a selettori restano
da progettare. Nessun assieme completo fa parte degli STL. Verifiche geometriche digitali,
incastri e stampa da collaudare sulla macchina reale.
""",encoding='utf-8-sig')
with zipfile.ZipFile(out.parent/'Bobine-4-piani-e-singoli.zip','w',zipfile.ZIP_DEFLATED) as z:
 for k in sorted(out.rglob('*')):
  if k.is_file():z.write(k,k.relative_to(out))
with zipfile.ZipFile(out.parent/'Bobine-4-piani-e-singoli.zip') as z:assert len(z.namelist())==19 and z.testzip()==None
