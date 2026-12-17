# Esperimento di Pohl

## Obiettivo didattico

Seguire a vista due circuiti separati. La bobina di campo riceve corrente continua regolabile. L’esploratrice rimane collegata al galvanometro mentre il carrello si sposta. A campo costante e con la sonda ferma il segnale indotto si annulla. A parità di salto di corrente, apertura e chiusura producono impulsi di segno opposto.

La [relazione](Due-bobine-Pohl.pdf) raccoglie le quote meccaniche, il dimensionamento preliminare, il bilancio termico, la taratura e una scheda da compilare. Il progetto si ispira ai [§§ 50–53 di Pohl](https://ikfia.ysn.ru/wp-content/uploads/2018/01/Pohl1962ru-1.pdf#page=106) e alla [formula 73 per il campo al centro](https://ikfia.ysn.ru/wp-content/uploads/2018/01/Pohl1962ru-1.pdf#page=123).

## Avvolgimenti indipendenti

Avvolgere e controllare un guscio per volta sulla coppia di dime. Ogni strato ha un inizio e una fine marcati rispetto alla stessa faccia del disco. Lasciare circa 30 cm di filo per capo. Far passare i capi nei dischi prima di montare i connettori. Collegando la fine di una sezione all’inizio della successiva, i campi si sommano. Verificare sempre la polarità.

### Due modi di collegare il campo

La piastra già modellata porta 14 sedi e consente di costruire manualmente una catena con sei ponticelli per tutte le sezioni. Per ripetere rapidamente le misure si prevede una seconda soluzione con un selettore a due posizioni per ciascuna sezione. Il disegno seguente rappresenta un singolo stadio da replicare sette volte.

```text
                         contatto A ─── avvolgimento Gᵢ ───┐
ingresso ── comune C ──<                                   ├── uscita
                         contatto B ─── passaggio diretto ──┘
```

Il comune si collega a un solo contatto alla volta. In A la corrente attraversa l’avvolgimento. In B lo aggira e il capo A rimane aperto. Un ponte direttamente sui due capi della bobina formerebbe una spira chiusa e altererebbe il transitorio per induzione. Non utilizzare la configurazione con tutti gli stadi esclusi, che collegherebbe direttamente i terminali della sorgente. Prevedere un blocco di questa configurazione. Commutare a corrente nulla con sorgente disabilitata.

### Confrontare le diverse configurazioni

La [tabella delle 127 combinazioni](127-configurazioni.csv) esclude il caso vuoto. Ci sono 7, 21, 35, 35, 21, 7 e 1 configurazioni rispettivamente con uno, due, tre, quattro, cinque, sei e sette avvolgimenti. Le combinazioni non garantiscono altrettante letture distinguibili dallo strumento.

I dati sono previsioni con 0,50 A iniziali, corrente finale nulla, 60 spire di misura e sonda centrata. Regolare o misurare la corrente per ciascuna prova perché la resistenza cambia. Il modello usa spire circolari in aria e trascura l’influenza dei cavetti e del carico della sonda. I diametri finiti assunti sono 0,870 e 0,235 mm. Registrare i valori effettivi. Il fattore di correzione della relazione vale per la serie completa e cambia con la selezione.

## Sonda e lettura balistica

![Vista esterna laterale](../disegni/Di-lato.png)

Si propongono due boccole fisse sulla base. Prevedere un fermacavo sul carrello e un’ansa libera di due fili flessibili intrecciati che segua l'intera corsa di 100 mm, tenuta lontana dai cavi di campo. Scegliere i connettori dopo aver misurato quelli dello strumento. Verificare il passaggio a secco e spostare la sonda a campo spento per non indurre impulsi indesiderati.

Un unico galvanometro a bobina mobile può bastare se si dimostra adatto alla misura balistica. Verificare periodo, sensibilità, resistenza, smorzamento e fondo scala. Dimensionare la protezione prima del collegamento. Il primo slancio rispetto allo zero, moltiplicato per la costante di taratura, misura l’area dell’impulso in volt-secondi. Un indice manuale sul bordo della scala può aiutare la lettura senza toccare l’ago. Tarare con le stesse resistenze e gli stessi cavi della misura. Controllare che impulsi di uguale area ma diversa durata diano lo stesso primo slancio.

## Ripresa del progetto

Compilare la [scheda strumenti](Strumenti.md). Restano da definire il generatore reale, il controllo e la misura della corrente, le resistenze, la protezione del circuito induttivo, il dispositivo di taratura e le portate del galvanometro. La scelta dei componenti dovrà precedere il progetto esecutivo e il collaudo del banco. Non alimentare il prototipo basandosi soltanto sul disegno di ingombro.
