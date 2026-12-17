# Inventario per il prossimo dimensionamento

| Elemento | Dati da raccogliere | Dati disponibili |
|---|---|---|
| Sorgente continua | Marca, modello, tensione, corrente, modalità di limitazione, compatibilità con carichi induttivi | Da rilevare |
| Amperometro della bobina di campo | Verificare sigla, morsetti, classe e tacche sullo strumento | PeakTech disponibile, tre portate dichiarate di **50 mA, 500 mA e 5 A**. Corrispondono al [P 205-04 in continua](https://www.peaktech.de/uk/PeakTech-P-205-04-Analog-amperemeter-0-...-50-500mA-5A-DC/P-205-04). Sigla esatta da confermare |
| Galvanometro dell’esploratrice | Misurare sensibilità al primo slancio, periodo se oscillante, smorzamento e ripetibilità. Verificare le protezioni | PeakTech 205 disponibile, scala a zero centrale ±35 µA, classe 2,0. Il [manuale, p. 7](https://media.pt-cdn.de/production/public/media/ee/ed/59/1677235235/PeakTech_205_02-2023_IT.pdf?ts=1677235235#page=7) indica 1 kΩ e ±35 mV per questa scala |
| Taratura balistica | Verificare l’area degli impulsi e la risposta della lancetta | Proposta con Arduino Uno R3 per i tempi, pila AA, partitore e CD4053BE. Prova di carica separata con condensatore |
| Osservazione | Controllare disponibilità di multimetro, smartphone su supporto e oscilloscopio in prestito | Il video serve per il primo massimo dell’ago. Arduino e Plotter seriale consentono un controllo preliminare dell’impulso di prova |
| Resistenze e protezioni | Valori, potenze, tolleranze, protezione all’apertura del circuito | Da dimensionare |
| Cablaggio | Prese, spine, ponticelli, corsa dell’ansa, contatti e scarico di trazione | Ipotesi di due boccole fisse per la sonda |
| Meccanica | Area di stampa utile, PETG, diametri reali dei fili smaltati, prova di scorrimento e stabilità del banco | Da misurare |

Il punto di lavoro di mezzo ampere è una proposta di calcolo. Definire i limiti di prova a partire dai dati reali degli strumenti e verificare separatamente il circuito di campo e quello di misura.

## Scelta della portata

L’amperometro si inserisce **in serie** alla bobina di campo. A 0,50 A la scala da 500 mA arriva esattamente al fondo scala, quella da 5 A indica appena il 10% della corsa. Per il controllo iniziale partire dalla portata da 5 A con corrente limitata. Per letture più precise si può lavorare sotto il fondo scala, per esempio a 0,40 A sulla portata da 500 mA, dopo aver verificato il limite della sorgente e i transitori. Per cambiare collegamenti o portata spegnere la sorgente e attendere che la corrente si annulli. Mai collegare un amperometro direttamente in parallelo alla sorgente.
