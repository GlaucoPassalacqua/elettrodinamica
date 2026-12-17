# Montaggio e prova a banco

![Vista dell’avvolgitrice con la manovella a sinistra](Montaggio.png)

La macchina serve per **un cilindro per volta**. Il filo parte da un rocchetto libero su un supporto esterno, passa nel tubetto del carrello e arriva al cilindro. La mano guida la manovella. Una lieve resistenza sul rocchetto di scorta tiene teso il filo. Predisporre questo appoggio a parte. Non stringere il rame tra superfici ruvide.

## Prima di procurarsi la ferramenta

1. Stampa il piano 01. Appoggia le due metà come nel file, con le concavità rivolte l’una verso l’altra. Mantieni i due bordi verticali paralleli. La metà di sinistra deve essere sfalsata di circa 4 mm **nel verso del dente della metà destra**, lungo la linea di giunzione vista dall’alto.
2. Avvicina le facce piane fino alla distanza di progetto, circa 0,2 mm. Fai scorrere lateralmente la sinistra fino ad allineare gli archi. Il dente entra dalla faccia interna della parete. L’esterno resta continuo sopra ciascuna tasca. Per aprire, ripeti il movimento al contrario. Se serve forza verifica sbavature ed espansione del primo strato.
3. Prova a separare le due metà perpendicolarmente alla giunzione, senza piegarle. I denti devono trattenere i bordi. Lungo il verso di montaggio la coppia è ancora sfilabile. **Le due dime sono necessarie** durante l’avvolgimento. Il provino ha una linguetta per lato, il pezzo lungo ne ha tre a quote diverse.
4. Appoggia un ritaglio di filo sulla giunzione e fallo scorrere. Verifica che lo smalto resti intatto. Se la giunzione sporge, correggi la stampa prima di proseguire. Il gioco nominale è 0,23 mm sul profilo e 0,25 mm in direzione radiale. Nella parete Ø40 il dente è spesso circa 1 mm e richiede particolare cautela.

## Materiali indicativi per una macchina

Misure in mm. Prima del taglio presenta a secco le rondelle, i dadi e i cuscinetti effettivamente disponibili. I due gruppi per l’esploratrice si usano in successione.

| Quantità | Cosa serve | Impiego |
|---:|---|---|
| 1 | Tavola piana da circa 325 × 219 × 15 o più grande, 4 viti da legno Ø4,5–5 con rondelle | Base. Scegli la lunghezza in modo che le punte restino nel legno dopo i 14 mm del piede |
| 1 | Barra filettata M8 diritta da 360, dadi bassi o normali, controdadi, rondelle sottili | Mandrino. Controllare eccentricità e gioco nei cuscinetti |
| 1 | Barra M6 **passo destro 1,00** da 320, dadi, controdadi e rondelle | Vite di avanzamento. Serve anche un dado esagonale M6 da 10 tra le facce e alto circa 5 per il carrello |
| 2 + 2 | Cuscinetti 608 da 8 × 22 × 7 e 626 da 6 × 19 × 6 | Uno per tipo in ciascuna spalla. Spessori di centraggio secondo prova |
| 2 | Tondi lisci rettificati Ø8 lunghi 250 | Guide fisse. Ritenuta a fine montaggio con fermi o adesivo puntuale sui soli estremi |
| 1 | Vite M5 lunga circa 70, rondelle, dado autobloccante | Impugnatura libera, spessa 46, su braccio da 11 |
| 1 | Perno o vite M6 da circa 45 con tratto liscio, rondelle e dadi per regolare la quota | Ruota folle R24, solo durante il ritorno |
| 2 + 2 | Viti M3 da 30 e da 50, rondelle, dadi | Coperchio del carrello e ponti ottici |
| 1 | Tubetto liscio in PTFE Ø4 esterno, foro circa 2, lunghezza circa 41 | Guidafilo con estremità arrotondate |
| 1 | Appoggio per il filo di scorta, con freno leggero regolabile | Tenere il filo in asse senza strappi |
| A parte | [Arduino, ottica e cablaggio](Contaspire.md) | Rilevamento dei giri, arresto manuale |

## Riferimenti di montaggio

Nel modello l’asse **Z** corre dalla manovella alle ruote. **X** va dal mandrino al carrello, **Y** verso l’alto. L’origine è al centro dell’avvolgimento. Il piano della tavola è 92 mm sotto l’asse.

1. **Spalle.** Piedi rivolti all’interno, sedi dei cuscinetti all’esterno. Le facce esterne distano 252 mm, quelle interne 228 mm. Gli assi M8 e M6 sono alla stessa altezza, distanti 84 mm. Rispetto all’origine i quattro fori di fissaggio sono a X = −12 e +96, Z = ±101. Inserire le guide e controllare il parallelismo prima di segnare e forare il legno. Lasciare una spalla smontabile.
2. **Carrello.** Inserire il dado M6 nella tasca esagonale. Se il dado ha gioco assiale, aggiungere uno spessore sottile sotto il coperchio. Serrare con due M3. Montare il tubo nel foro superiore, con circa 9 mm di sporgenza verso il cilindro. Fare attraversare al carrello i due tondi Ø8, posti 23 mm sopra e sotto la vite. Avvitare la M6 nella chiocciola. Il carrello deve poter attraversare tutta la corsa senza sforzo prima di accoppiare le ruote.
3. **Alberi.** Inserire i quattro cuscinetti nelle sedi. I fori di stampa prevedono 0,30 mm di gioco diametrale sul diametro esterno dei cuscinetti. Verificare che siano ben centrati, spessorare e trattenere l’anello esterno se necessario. Bloccare assialmente le barre con dadi e rondelle che appoggino sul solo anello interno, senza frenarlo. Non forzare l’accoppiamento di una barra filettata storta.
4. **Mandrino.** Montare la coppia 02 fra le due dime con i gradini piccoli rivolti verso il centro e gli scassi allineati alle uscite dei fili. Per Ø40 l’ingombro assiale con le dime è 179,6 mm. Bloccare con rondelle e dadi a pressione moderata. Fare un segno di riscontro per rilevare slittamenti. Per estrarre il cilindro si sfila la barra dopo aver allentato i blocchi e, se necessario, una spalla.
5. **Lato manovella.** Dalla faccia esterna verso la mano si incontrano il gruppo ottico, poi la manovella, infine l’impugnatura. Il disco è centrato 20 mm fuori dalla spalla. Il braccio occupa la fascia fra 43 e 54 mm dalla spalla. Fermarlo sull’M8. L’impugnatura deve girare libera e le teste delle viti devono passare lontano dai sensori e dai fili. Seguire le [quote dei distanziali](Contaspire.md).
6. **Lato ruote.** Gli ingranaggi sono spessi 8 e occupano la stessa fascia, da 14 a 22 mm oltre la spalla. Il pignone con foro maggiore si serra all’M8, la ruota condotta all’M6. Usare dadi contrapposti e rondelle, evitando di schiacciare la plastica. Solo R24 gira libera sul suo perno. Il suo centro è 19,02 mm verso la vite e 23,20 mm sopra l’M8. Rimuovere il perno quando si installano i gruppi 08 e 09.

## Come avvolgere e contare

| Lavoro | Dal mandrino verso la vite | Avanzamento per giro | Corsa completa | Verifica dopo 10 giri |
|---|---|---:|---:|---:|
| Campo, uno strato | G27 → G31 | 0,87097 mm | 87,10 mm in 100 giri | 8,71 mm |
| Esploratrice, andata | A16 → A68 | 0,23529 mm | 7,06 mm in 30 giri | 2,35 mm |
| Esploratrice, ritorno | R16 → R24 → R68 | 0,23529 mm inversa | 7,06 mm in 30 giri | 2,35 mm inversi |

Le due coppie da 16 e 68 denti hanno moduli diversi. Tieni i pezzi del piano 09 in una busta e quelli del 10 in un’altra. Il diametro esterno di A68 è 140 mm, quello di R68 è 105 mm.

- **A vuoto.** Allenta una ruota, porta il carrello all’inizio della corsa, recupera il gioco nel verso di lavoro e blocca la ruota. Verifica a mano il senso dell’avanzamento. Segna il punto di partenza. In dieci giri conta dieci rivoluzioni complete e misura la corsa con un calibro. Ripeti avanti e indietro. Annota il gioco perso all’inversione. Non iniziare l’avvolgimento se il carrello impunta o i riferimenti si spostano.
- **Con filo di scarto.** Per stimare il diametro finito avvolgi venti spire serrate e affiancate su una superficie liscia, misura la larghezza totale e dividi per venti. Se supera il passo, le spire rischiano di sovrapporsi. Se è molto inferiore resteranno spazi. La larghezza da verificare è quella del filo con lo smalto, non il diametro del rame nudo.
- **Campo.** Centra gli 87,10 mm di corsa sulla zona tra i bordini. Assicura il capo iniziale senza farlo sporgere nella zona di avvolgimento. Imposta 100 e azzera. Controlla dopo i primi dieci giri, poi rallenta prima del centesimo. Lascia i due capi per il collegamento, identifica inizio e fine guardando sempre dallo stesso lato. Ripeti separatamente per gli altri diametri. Usa le dime fino a quando il filo è fermato e la coppia può essere trasferita sui dischi senza sfilarsi.
- **Esploratrice.** Sostituisci le dime con la bussola e le due rondelle del piano 06. Il rocchetto con flangia è largo 12,8 mm. Lascia accessibili i due fori per il filo. Centra la corsa di 7,06 mm sugli 8 mm disponibili. Avvolgi 30 giri e ferma il mandrino al riferimento. Tieni il filo sotto lieve tensione. Se necessario, interponi un velo isolante sottile e liscio e misura il nuovo raggio. Sostituisci l’intero gruppo 09 con il 10, recupera il gioco sulla vite e ricontrolla la posizione. Azzera per il secondo strato. Altri 30 giri nello stesso verso del mandrino riportano il guidafilo all’inizio. Il risultato è un unico avvolgimento continuo di 60 spire.
- **Arresto.** Il suono avverte soltanto. Verifica la tacca iniziale e la frazione di giro sul display. Non avvolgere con la bobina collegata al circuito di campo. Effettua regolazioni e cambi a manovella ferma. Prima dell’uso in classe proteggi le zone di presa degli ingranaggi e fissa il banco. La protezione e il freno della bobina di scorta restano da realizzare secondo l’allestimento reale.
