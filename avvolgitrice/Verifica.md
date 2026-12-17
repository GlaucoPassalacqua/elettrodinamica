# Registro delle verifiche

## Controlli completati al computer

- **Solidi.** Rilettura degli STL, controllo di chiusura, volume positivo, numero di corpi, quota di appoggio e ingombro. I 10 piani stanno entro 158 × 158 mm senza contare eventuali bordi di adesione. [Misure dei piani](controlli.txt).
- **Incastri.** Per ciascuno dei sette diametri la seconda metà ruota di 180° intorno all’asse. Si controllano 19 scostamenti lungo la direzione di inserimento. Si verifica che spostamenti di distacco di 1 mm in direzione trasversale e 0,8 mm oltre la battuta portino a interferenza. È un controllo geometrico. La resistenza alla trazione e la pressione del filo richiedono i provini reali.
- **Dime e passaggi.** Verificati gli appoggi alle estremità e il passaggio nominale di un filo da 0,90 mm negli intagli delle dime. Verificati gli ingombri dei gusci adiacenti e della bussola dell’esploratrice.
- **Avanzamento.** Tre treni di ruote a evolvente da 25°. Controllati interassi e sovrapposizione delle sezioni per 65 posizioni in un passo dentato. Il gioco introdotto riduce di 0,20 mm lo spessore di ciascun dente al primitivo. La vite è assunta da 1 mm/giro. Controllate sette posizioni assiali del carrello rispetto al telaio e all’inviluppo massimo delle dime. La prova non include flessione, attriti, serraggio dei dadi o precisione delle filettature.
- **Preparazione della stampa.** Bambu Studio 2.4.0.70, A1 mini, ugello 0,4 mm, PLA Basic, strato 0,20 mm, Arachne. Piani centrati, senza cambio di orientamento né supporti aggiunti. I dieci piani e i sei gusci alternativi da 50 a 100 mm hanno prodotto i numeri di strati previsti, senza avvisi residui di parti sospese. La revisione finale ha una parete esterna da 0,70 mm sulle tasche. [Numero di strati e consumi stimati](strati.csv). I dieci piani, compresa la seconda dima, consumano circa 502 g con questo profilo. Esclusi i sei diametri aggiuntivi, il rocchetto dell’esploratrice e gli scarti.
- **Ottica.** I raggi campionati sul disco ogni 2° hanno dato 32 transizioni per giro, ogni volta con un solo bit modificato. La lettura fisica dipende dal contrasto e dall’allineamento.
- **Programma.** Compilato per ATmega328P a 16 MHz, Arduino AVR Core 1.8.8 e avr-gcc 7.3.0. Il simulatore avr8js 0.21.1 ha eseguito il binario con segnali sintetici. Verificati andata, retromarcia, frazione di giro, indicazione LED, commutazione dell’uscita piezo, soglie 30 e 100, pressione breve, azzeramento e transizione non valida. Restano da verificare display fisico, ampiezza dei segnali e suono.
- **Vista 3D.** La tavola è calcolata dalle stesse mesh della pagina HTML. Controllate le coordinate estreme e la sintassi dello script. La vista del contaspire è un dettaglio ravvicinato. Il browser disponibile non ha permesso l’apertura diretta del file locale. L’interazione con la pagina resta da confermare.

## Da annotare durante il collaudo

| Prova | Risultato previsto | Risultato reale |
|---|---|---|
| Provino 01 | Entra a mano, giunzione liscia, trattiene i bordi | |
| Piano 02 su dime | Nessuno slittamento dei tre riferimenti | |
| 10 giri, campo | 8,71 mm | |
| 10 giri, sonda | 2,35 mm, poi 2,35 mm in senso inverso con il rinvio | |
| Gioco al cambio di verso | Misurare e recuperare prima del secondo strato | |
| 10 giri avanti e 2 indietro | +8 e 00/32, zero errori | |
| Diametro su 20 spire | Annotare larghezza divisa per 20 per entrambi i fili | |
| Avvolgimento di prova | Spire affiancate e smalto integro, estremi accessibili | |

## Rigenerazione dal repository

Usare la copia completa del repository. Lo ZIP di stampa contiene i pezzi pronti e il firmware. I sorgenti geometrici riusano anche gli STL della cartella stampa e Three.js con la sua licenza nella cartella sorgenti.

Con Python 3.11 e Node.js, dalla radice del repository eseguire in ordine

```sh
python -m pip install -r avvolgitrice/requirements.txt
python avvolgitrice/vista.py
node avvolgitrice/tavola.cjs
python avvolgitrice/pacchetto.py
```

Il primo script Python importa `genera.py`, esegue le verifiche con le asserzioni attive, riscrive gli STL, il rapporto e la pagina HTML. Node genera la tavola statica. I dati di affettatura sono riferiti alla geometria pubblicata. Ripetere lo slicing se cambiano le quote.

Per ripetere la prova del firmware installare il nucleo Arduino AVR, avr8js e gli strumenti AVR. Il test richiede il binario senza bootloader, ottenuto dal file ELF della compilazione.

```sh
arduino-cli compile --fqbn arduino:avr:uno --output-dir build/uno avvolgitrice/Contaspire
avr-objcopy -O binary -R .eeprom build/uno/Contaspire.ino.elf build/uno/contaspire.bin
npm install --no-save --no-package-lock avr8js@0.21.1
node avvolgitrice/test-contaspire.cjs build/uno/contaspire.bin
```

La prova al simulatore non sostituisce le verifiche delle tacche e della corsa reale.
