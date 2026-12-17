# Stampa del prototipo

## Quattro piani compatti

[Scarica i piani e i 14 pezzi singoli](Bobine-4-piani-e-singoli.zip?raw=1). Stampa due copie del piano 01, due del 02, una del [03](Piastra-e-sonda-x1.stl) e due del 04. Il piano 03 riunisce i vecchi gruppi 03 e 04, il nuovo 04 contiene la dima. I file singoli sono alternative per ristampe. Per rigenerare il pacchetto con Python, NumPy e trimesh esegui `python sorgenti/separa_piani.py`.

## Prima disposizione in cinque gruppi

[Scarica il pacchetto con i cinque gruppi e la relazione](Pohl-stampa-e-montaggio.zip?raw=1). Le quantità si riferiscono a sessioni di stampa dell’intero file.

| File | Copie | Risultato |
|---|---:|---|
| [01](01-Sette-semigusci-x2.stl) | 2 | Sette coppie di semigusci |
| [02](02-Disco-e-due-aste-x2.stl) | 2 | Due dischi, quattro aste orizzontali e appoggi rimovibili |
| [03](03-Piastra-x1.stl) | 1 | Piastra a 14 sedi per il collegamento manuale |
| [04](04-Sonda-tre-pezzi-x1.stl) | 1 | Portasonda, rocchetto e rondella |
| [05](05-Dima-a-gradini-x2.stl) | 2 | Dime temporanee per tenere insieme i semigusci |

Usare millimetri, scala 100% e l’orientamento fornito. Evitare la disposizione automatica dei singoli corpi. Per le aste, strati da 0,20 mm incluso il primo. Staccare gli appoggi dei perni a freddo. Il gruppo maggiore richiede circa 140 × 147 mm utili e la piastra è larga 144 mm. Verificare anche margini e bordi di adesione.

I [componenti separati](componenti/) e i [provini](prove/) sono facoltativi. Prova.stl contiene i due diametri estremi. Per provare l’uscita del filo e l’incastro fra gusci vicini usare Ø 40 e Ø 50 mm. Non stampare gli assiemi di anteprima in blocco.

Chi ha già stampato il kit a 21 pezzi con aste orizzontali deve aggiungere solo 04 e 05. Il pannello a sette selettori e il telaio mostrati nel banco 3D sono ancora in fase di studio.
