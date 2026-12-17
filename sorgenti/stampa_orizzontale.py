"""Stampa principale in tre sessioni, con alternativa per un piatto piccolo."""
from aste_piane import *
from collections import Counter
import zipfile

def build():
    template = model()
    test(*template)
    all_files=[]
    counts={}
    bounds={}
    def layout(path, rows):
        labels,ids,objects=[],[],[]
        for i,(name,x,y,angle) in enumerate(rows):
            shapes=template if name=='Asta' else [original(name)]
            labels.append(name)
            for shape in shapes:
                ids.append(i)
                objects.append(shape.rotate((0,0,angle)).translate((x,y,0)))
        bb=np.array([shape.bounding_box() for shape in objects])
        lo,hi=bb[:,:3].min(0),bb[:,3:].max(0)
        midpoint=(hi+lo)/2
        midpoint[2]=0
        assert np.all(hi-lo<=[176,176,120])
        pieces_back=save(path,[shape.translate(-midpoint) for shape in objects])
        groups={}
        distances=[]
        for i,j in combinations(range(len(objects)),2):
            a,b=pieces_back[i],pieces_back[j]
            gap=a.min_gap(b,6)
            if ids[i]==ids[j]:
                assert gap>.11
            else:
                distances.append(gap)
                assert gap>2.99,(labels[ids[i]],labels[ids[j]],gap)
        for k,idx in enumerate(ids):
            groups.setdefault(idx,[]).append(pieces_back[k])
        for key,objs in groups.items():
            if labels[key]=='Asta':
                assert len(objs)==3 and all(.115<objs[0].min_gap(shoe,1)<.21 for shoe in objs[1:])
        print('Distanza minima tra componenti distinti',min(distances,default=None))
        counts[path]=Counter(labels)
        bounds[path]=hi-lo
        all_files.append(path)
        return path
    disk='Disco-aperto'
    def sh(d):return f'Semiguscio-D{d:03d}'
    large=[(sh(d),124.95,69,0) for d in (100,80,60)]
    small=[(sh(d),69,127,90) for d in (90,70,50)]
    group=layout(dest/'01-Gruppo-meccanico-stampare-2-volte.stl',
        [(disk,69.6,69,0),*large,*small,(sh(40),138,145,0),('Asta',6.12,86,89.5),('Asta',89,5.5,0)])
    plate=dest/'02-Piastra-stampare-1-volta.stl'
    plate.write_bytes((pieces/'Piastra-14-sedi.stl').read_bytes())
    assert len(split(read(plate)))==1 and stats(read(plate))[0]==0
    assert solid(read(plate)).status()==md.Error.NoError
    all_files.append(plate)
    half1=layout(options/'01A-Sette-semigusci.stl',[(sh(d),-5,0,180) for d in (100,80,60,40)]
                 +[(sh(d),5,0,0) for d in (90,70,50)])
    half2=layout(options/'01B-Disco-e-due-aste.stl',[(disk,0,0,0),('Asta',0,68,0),('Asta',0,-68,0)])
    assert counts[half1]+counts[half2]==counts[group]
    totals=counts[group]+counts[group]+Counter({'Piastra':1})
    assert all(totals[sh(d)]==2 for d in range(40,101,10))
    assert totals[disk]==2 and totals['Asta']==4 and sum(totals.values())==21
    print(totals)
    single=layout(options/'Asta-orizzontale.stl',[('Asta',0,0,0)])
    test(*[solid(c) for c in sorted(split(read(single)),key=lambda c:-np.mean(c['pts'][:,:,0]) if len(c)<200 else -200)])
    layout(options/'Quattro-aste.stl',[('Asta',0,y,0) for y in (-27,-9,9,27)])
    clean=options/'Asta-senza-appoggi.stl'
    save(clean,template[:1])
    all_files.append(clean)
    info=dest/'Istruzioni.txt'
    info.write_text("""BOBINA A CENTRO LIBERO   /   ASTE ORIZZONTALI

Apri solo uno dei file STL per volta nello slicer. Usa millimetri, scala
100% e l'orientamento fornito. Mantieni insieme i corpi di ogni STL
senza farli ridisporre automaticamente.

STAMPA COMPLETA   /   21 PEZZI UTILI

1. Stampa il gruppo 01 due volte. Ogni stampa produce 7 semigusci,
   1 disco e 2 aste con 4 piccoli appoggi da togliere.
   Ingombro circa 176 × 173 × 119,6 mm. Distanza tra componenti almeno 3 mm.
2. Stampa la piastra 02 una volta. Ingombro 144 × 44 × 7,6 mm.

Otterrai 14 semigusci, 2 dischi, 4 aste e 1 piastra. I provini di Prova
sono già inclusi nelle quantità. La piastra fornisce le sedi in plastica.

PIATTO PICCOLO O BORDO DI ADESIONE PIÙ LARGO

Nella cartella Alternative ci sono due file per sostituire il gruppo 01.
Usali se lo spazio utile è insufficiente, tenendo conto dei bordi di
adesione e delle zone escluse dallo slicer. Per ciascuna copia di 01
stampa una volta 01A (sette semigusci, circa 107 × 102 mm) e una volta
01B (disco e due aste, circa 139 × 147 mm). La piastra 02 resta singola.

ASTE E PERNI

La parte centrale lunga 120 mm poggia sul lato piatto. I perni da 5 mm
sporgono di 8,8 mm per lato. Lunghezza totale di ogni asta 137,6 mm.
I due appoggi sotto i perni portano l'ingombro a 139,1 mm. Sono separati
dai perni da 0,20 mm in verticale. Per la prima prova imposta strati da
0,20 mm, anche il primo. Controlla in anteprima che lo slicer mantenga
il distacco e che non aggiunga altri supporti in quel punto. Verifica
separatamente i supporti richiesti dagli intagli dei semigusci.

A stampa fredda rimuovi i due appoggi per ogni asta. Prova gli innesti
senza forzare. Le tolleranze reali dipendono da stampante e materiale.

Nel gruppo 01 una delle due aste è ruotata di mezzo grado sul piano XY.
Entrambe poggiano sul lato piatto. Mantieni la disposizione originale.
Per stampare le sole aste in Bambu Studio lasciale lungo l'asse X,
da sinistra a destra, senza ruotarle automaticamente.

Per una prova singola usa Asta-orizzontale. Per sostituire solo le aste
usa Quattro-aste una volta. Se preferisci creare i supporti nello slicer
usa Asta-senza-appoggi. Questi tre file sono alternative facoltative.

Geometrie verificate in digitale. Stampa fisica da collaudare.
""",encoding='utf-8-sig')
    all_files.append(info)
    package=out/'Bobina-stampa-21-pezzi.zip'
    with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED) as z:
        for path in all_files:z.write(path,path.relative_to(dest).as_posix())
    with zipfile.ZipFile(package) as z:
        assert z.testzip() is None and len(z.namelist())==len(all_files)
        for path in all_files:assert z.read(path.relative_to(dest).as_posix())==path.read_bytes()
    print('Verifica finale OK',package)
    individual=out/'Componenti-bobina-STL.zip'
    components=sorted(f for f in pieces.glob('*.stl') if f.name!='Distanziale.stl')+[single]
    assert len(components)==10
    with zipfile.ZipFile(individual,'w',zipfile.ZIP_DEFLATED) as z:
        for path in components:z.write(path,path.name)
    with zipfile.ZipFile(individual) as z:
        assert z.testzip() is None and all(z.read(path.name)==path.read_bytes() for path in components)
if __name__=='__main__':build()
