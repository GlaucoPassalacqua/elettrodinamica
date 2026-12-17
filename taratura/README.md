# Taratura del PeakTech a zero centrale

Apri lo [schema elettrico](Schema-taratura-PeakTech.pdf) e la [lista con i collegamenti](Taratura-Pohl-lista-e-schema.pdf). Il primo controllo serve a valutare se il primo slancio è leggibile sullo strumento disponibile. L’amperometro a tre portate appartiene al circuito separato della bobina di campo.

## Due programmi alternativi per Arduino Uno R3

1. **ProvaPlotter**, soltanto per collaudo con sonda e galvanometro scollegati. Monta al loro posto il resistore da 1 kΩ dello schema. Verifica prima polarità e cablaggio, usa soltanto il partitore alimentato da una singola AA. Lascia libero AREF. Usa un cavetto per A0 al positivo del carico di prova e collega il ritorno alla massa comune. Non collegare A0 alla bobina di campo o a segnali indotti bipolari.
2. **ImpulsoPohl**, per la sola temporizzazione dopo il collaudo. A circuito spento togli il collegamento A0 e l’eventuale ponticello D4. Verifica che il programma caricato sia quello corretto e che la tensione sia nulla a riposo prima di sostituire il carico con sonda e galvanometro. Il pin D9 comanda il solo ingresso 11 del CD4053BE.

### Controllo sul PC

Apri ProvaPlotter/ProvaPlotter.ino. Per regolare i livelli a vuoto, con galvanometro e sonda scollegati, rimuovi il carico da 1 kΩ lasciando i 180 Ω al loro posto. Con D4 a massa, il pulsante applica il livello continuo finché lo tieni premuto, per un massimo di 5 secondi. Controlla con un multimetro in millivolt DC e regola i due trimmer a 10 e 20 mV. Non usare l’amperometro come voltmetro.

Rimetti il carico di prova e togli il ponticello D4. Cambia i collegamenti sempre a circuito spento. Apri il [Plotter seriale](https://docs.arduino.cc/software/ide-v2/tutorials/ide-v2-serial-plotter/) a 115200 baud. D3 aperto dà 4 ms, D3 a massa 8 ms. Premi e rilascia D2. La scheda invia 100 letture di A0 a fine prova. L'intervallo nominale fra campioni è 160 µs. Sono attesi circa 25 o 50 campioni alti. I dati sono conteggi grezzi. Con il [riferimento interno](https://docs.arduino.cc/language-reference/en/functions/analog-io/analogReference) nominale da 1,1 V la risoluzione è circa 1,07 mV per conteggio. Sul carico i due livelli stimati sono 8,5 e 17 mV.

Questa verifica preliminare condivide la base dei tempi di Arduino e non vede picchi molto brevi. Un oscilloscopio indipendente in prestito è preferibile per verificare fronti, durata e area effettiva. Non applicare transitori non verificati al PeakTech. Il programma e il timer sono stati verificati con compilazione AVR e simulazione digitale. Circuito analogico reale, protezioni e risposta meccanica restano da collaudare.

### Lettura del primo slancio

Fissa il telefono davanti al quadrante, evita la parallasse con lo specchio e riprendi da prima del comando fino al ritorno dell’ago. Sottrai la lettura iniziale al primo estremo raggiunto, con segno. Ripeti entrambi i versi e registra le singole letture. Non toccare la lancetta.

- **Tensione integrata.** Mantieni invariate le resistenze, la sonda e il cablaggio. Confronta gli impulsi 10 mV per 8 ms e 20 mV per 4 ms. L’area ideale della sorgente equivalente a vuoto è 80 µV·s. A 10 mV per 4 ms si dimezza. Usa i valori misurati. Se gli slanci sono leggibili e proporzionali entro l’incertezza, dividi l’area per il numero di tacche. [Pohl, fig. 148](https://ikfia.ysn.ru/wp-content/uploads/2018/01/Pohl1962ru-1.pdf#page=106).
- **Carica.** Prova separata con scarica completa di un condensatore, come nello schema della lista a pagina 2. Usa la capacità misurata e la differenza di tensione effettiva per ottenere Q. Verifica la durata rispetto alla risposta meccanica. Determina una costante in coulomb per tacca, separata da quella per l’induzione. [Pohl, § 10](https://ikfia.ysn.ru/wp-content/uploads/2018/01/Pohl1962ru-1.pdf#page=35) e [metodo del condensatore](https://mail.mcm.edu/~bykov.tikhon/lab13/Calibration.pdf).

Il periodo di circa 34 s riguarda lo strumento illustrato nella [figura 75 di Pohl](https://ikfia.ysn.ru/wp-content/uploads/2018/01/Pohl1962ru-1.pdf#page=54). Quello del PeakTech resta da determinare. La ripresa video non garantisce da sola la validità della misura balistica.
