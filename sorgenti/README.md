# Ricostruzione e verifiche

Eseguire dalla radice del repository in un ambiente Python dedicato. La ricostruzione è stata provata con Python 3.11. I risultati vanno nella cartella locale build, esclusa da Git.

```sh
python -m pip install -r sorgenti/requirements.txt
python sorgenti/genera.py
```

Il generatore usa Mezza-bobina-pulita.stl come geometria di origine. Ricostruisce i componenti in millimetri, controlla gli incastri e le geometrie chiuse, genera il banco HTML e la tabella delle configurazioni. Per includere relazione e archivio di stampa eseguire `python sorgenti/genera.py --pdf`. La relazione richiede i font Calibri normali, grassetto e light. Fuori da Windows indicare con la variabile POHL_FONTS la directory contenente calibri.ttf, calibrib.ttf e calibril.ttf.

- [Calcolo delle due bobine](calcolo_pohl.py) e [confronto delle selezioni](combinazioni.py). I parametri nominali sono espliciti nello script. Prima di variare le quote aggiornare anche formule, didascalie e valori fissi nella scheda.
- [Supporto della sonda](sonda.py), [dima](dima.py), [aste](aste_piane.py), [gusci](variante.py) e [banco dimostrativo](banco.py).
- [Modello interattivo](banco.html). Il generatore integra i dati dei solidi e la libreria Three.js r160, distribuita con la [licenza MIT originale](three-license.txt).

I controlli geometrici non sostituiscono le verifiche di stampa, la taratura elettrica e il collaudo fisico. I G-code dipendono dalla stampante e dal materiale e non sono distribuiti.
