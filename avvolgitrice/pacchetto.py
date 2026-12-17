"""Crea uno ZIP di stampa autonomo e verifica ogni contenuto."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
root=Path(__file__).resolve().parent
repo=root.parent
zipfile=root/'Kit-avvolgitrice.zip'
paths=sorted((root/'stl').rglob('*.stl'))
assert len(paths)==38,len(paths)
paths += [root/name for name in ['Avvolgitrice-3D.html','Montaggio.png','Contaspire/Contaspire.ino','Montaggio.md','Contaspire.md','Verifica.md','controlli.txt','strati.csv','test-contaspire.cjs']]
paths+=[repo/'stampa'/'04-Sonda-tre-pezzi-x1.stl']
read=(root/'README.md').read_text(encoding='utf-8-sig')
read=read[0:read.index('[Scarica il kit')]+'[Vista 3D locale](Avvolgitrice-3D.html) · '+read[read.index('[Montaggio e materiali]'):]
read=read.replace('[banco di misura](../README.md)','[banco di misura](https://github.com/GlaucoPassalacqua/elettrodinamica)')
with ZipFile(zipfile,'w',compression=ZIP_DEFLATED,compresslevel=8) as z:
    for p in paths:z.write(p,p.relative_to(repo).as_posix())
    z.writestr('avvolgitrice/README.md',read.encode('utf-8'))
    z.writestr('INIZIO.txt',('Apri avvolgitrice/README.md e avvolgitrice/Avvolgitrice-3D.html.\n'
      'Prova prima avvolgitrice/stl/01-Prova-breve.stl. Stampa il piano 03 due volte solo se mancano le dime.\n'
      'Le parti singole sono alternative. Montaggio e taratura della macchina richiedono una prova reale.\n'
      'Sorgenti e aggiornamenti su https://github.com/GlaucoPassalacqua/elettrodinamica/tree/main/avvolgitrice\n').encode('utf-8'))
with ZipFile(zipfile) as z:
    assert z.testzip() is None
    assert len(z.namelist())==len(set(z.namelist()))==len(paths)+2
    for p in paths:assert p.read_bytes()==z.read(p.relative_to(repo).as_posix())
    print(zipfile.name,len(z.namelist()),'file verificati')
