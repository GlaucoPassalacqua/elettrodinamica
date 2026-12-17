# Contaspire bidirezionale

[Programma per Arduino Uno R3](Contaspire/Contaspire.ino) · [Piano 07](stl/07-Contaspire.stl) · [Prova del programma](test-contaspire.cjs)

Il disco è serrato all’albero dei gusci. Due fasci luminosi leggono il passaggio delle otto finestre. Se cambia prima il segnale A, poi B, il software riconosce un verso. Quando la sequenza si inverte il conteggio diminuisce. Si leggono 32 passi per giro. Un’indicazione di **+29 16/32** significa 29 giri e mezzo.

## Montaggio dell’ottica

- Stampa il disco in materiale opaco e controlla che schermi la luce del LED. Scarta un disco imbarcato. Le finestre sono distanziate di 45°. I fasci sono a 33 mm dall’asse, separati di 56,25°, cioè un periodo ottico più un quarto.
- Su ciascuna delle due viti M3 della spalla lato manovella, procedendo verso l’esterno, metti **distanziale 10 → ponte 7 → distanziale 6 → ponte 7**. I piccoli diaframmi dei ponti guardano il disco. Le sedi larghe dei componenti guardano all’esterno. Il disco da 1,8 mm scorre nel vano da 6 mm con circa 2,1 mm liberi per lato se centrato.
- Monta due LED rossi da 3 mm su un ponte e due fototransistor NPN da 3 mm sensibili a quella luce sull’altro. Scherma i sensori dalla luce dell’aula e porta i fili verso il basso. Verifica prima gli ingombri delle flange dei componenti e la disposizione di anodo, catodo, collettore ed emettitore sui rispettivi fogli tecnici.
- Centra la ruota tra le barrette. Fai un giro a mano e verifica il gioco anche dove passano i cavi e la testa della vite della manovella. Il campo di misura del banco e il galvanometro restano scollegati.

## Collegamenti proposti a 5 V

Arduino Uno R3 alimentato da USB. Circuito dedicato alla macchina, da scollegare prima di riutilizzare la scheda per la taratura di Pohl. I due programmi usano alcuni degli stessi pin. Tutte le masse di questo circuito sono comuni.

| Componente | Cablaggio |
|---|---|
| Due emettitori | Per ciascuno, +5 V → resistenza da 470 Ω → anodo LED. Catodo a GND. Confermare la corrente per i LED scelti |
| Due ricevitori | Emettitore di ciascun fototransistor a GND. Collettore a +5 V attraverso una propria resistenza da 10 kΩ. Il nodo del collettore fornisce il segnale |
| D2 e D3 | Ingressi A e B. Prima di collegarli controllare i livelli a finestra aperta e chiusa. Se la commutazione è lenta o instabile, interporre due porte Schmitt, una per canale |
| D4 e D5 | RS ed E di un LCD parallelo 16 × 2 compatibile HD44780 |
| D6, D7, D8, D9 | D4, D5, D6, D7 del display, in quest’ordine |
| LCD | VSS e R/W a GND, VDD a +5 V. Cursore di un potenziometro da 10 kΩ a VO, estremi a +5 V e GND. Per la retroilluminazione seguire la scheda del display, con resistenza se necessaria |
| D10 | Pulsante normalmente aperto verso GND. Tenere premuto 0,8 s a mandrino fermo per azzerare |
| D11 | Selettore verso GND. Aperto per 100 giri, chiuso per 30. La selezione viene letta all’accensione e all’azzeramento |
| D12 | Piccolo trasduttore piezoelettrico passivo ad alta impedenza con 330 Ω in serie verso GND. Un cicalino che richiede corrente maggiore necessita di uno stadio di pilotaggio |
| D13 | LED della scheda acceso da quando si raggiunge la meta. Con errore di sequenza la segnalazione della meta viene disabilitata |
| USB | Monitor seriale a 115200 baud. Funziona anche senza montare il display. Aprirlo prima di azzerare perché l’apertura può riavviare la scheda |

Aggiungere un condensatore da 100 nF tra alimentazione e massa vicino al display e a ogni eventuale integrato. Per la scheda vedere i riferimenti Arduino su [Uno R3](https://docs.arduino.cc/hardware/uno-rev3/), [interrupt esterni](https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt/) e [LCD parallelo](https://docs.arduino.cc/learn/electronics/lcd-displays/). La piedinatura di questo progetto è riportata nella tabella.

## Primo controllo

1. Apri lo sketch nella cartella Contaspire e seleziona Arduino Uno. Richiede il solo nucleo AVR standard. Dopo il caricamento seleziona la meta e azzera.
2. Metti una tacca sul disco e una fissa sulla spalla. Parti a metà tra due commutazioni. A un giro completo la seriale deve mostrare 32 passi. Se scende invece di salire scambia A con B a circuito spento, oppure modifica il segno della costante VERSO nel programma.
3. Verifica dieci giri avanti e due indietro. Devono restare 8 giri e 0/32, cioè 256 passi. Fai dieci giri avanti e dieci indietro e verifica il ritorno al valore iniziale. Ripeti con illuminazione diversa e con la velocità manuale prevista.
4. Un salto simultaneo dei due segnali produce **Errore AB**. Ferma il lavoro e controlla ottica e cablaggio. Il sistema può perdere un ciclo intero senza registrare un errore, quindi la prova delle tacche rimane importante. Anche il distacco dell’alimentazione cancella il conteggio.
5. Completa prima una prova a secco per ciascuna soglia. Il suono dura circa un quarto di secondo. Quando manca un giro rallenta e fermati al riferimento. Il conteggio resta attivo anche oltre la soglia e in retromarcia.
