# Avvolgitrice manuale per le due bobine di Pohl

**Per iniziare stampa solo il [provino 01](stl/01-Prova-breve.stl).** Sono due archi alti 20 mm. Prova a far scorrere i denti nelle sedi e controlla la giunzione con l’unghia. Se si impunta, fermati qui. La vecchia *Prova* con due diametri diversi rimane utile per verificare la stampa delle pareti.

[Scarica il kit di stampa e il programma](Kit-avvolgitrice.zip?raw=1) · [Scarica la vista 3D](Avvolgitrice-3D.html?raw=1) · [Montaggio e materiali](Montaggio.md) · [Contaspire e collegamenti](Contaspire.md) · [Esito delle prove](Verifica.md)

![Avvolgitrice con guscio da 40 mm montato fra le dime, disco nero a sinistra e ruote di avanzamento a destra](Montaggio.png)

La manovella trascina il guscio e il disco ottico. A destra, due ruote fanno girare una vite M6 che sposta il guidafilo verde. Il contatore segnala quando fermarsi. La tensione del filo e l’arresto restano manuali.

**Prototipo da provare al banco.** Il contatore misura i giri dell’albero. Se il guscio scivola o il filo si accavalla, non può accorgersene. Prima di avvolgere il rame, traccia un segno allineato su albero, dima e guscio.

## Piani di stampa

Ogni piano contiene corpi già separati e appoggiati sul piano di stampa. Usa millimetri, scala 100%, orientamento originale. Tinkercad importa ciascun piano come un unico oggetto con più corpi. Per ristampare una parte sola usa i [singoli STL](stl/singoli/).

| Piano | Copie del piano | Cosa si ottiene |
|---|---:|---|
| [01 · Prova breve](stl/01-Prova-breve.stl) | 1 | Due campioni con un incastro per giunzione |
| [02 · Coppia Ø40](stl/02-Coppia-40.stl) | 1 | Due metà identiche alte 119,6 mm. Insieme formano un cilindro |
| [03 · Dima](stl/03-Dima-x2.stl) | **2** | Due appoggi a gradini. Sono le dime del banco originale, riutilizzabili |
| [04 · Spalla manovella](stl/04-Spalla-manovella.stl) | 1 | Supporto con i due fori per i ponti ottici |
| [05 · Spalla ruote](stl/05-Spalla-ruote.stl) | 1 | Supporto con il foro per il rinvio |
| [06 · Manovella e carrello](stl/06-Manovella-carrello.stl) | 1 | Manovella, impugnatura, guidafilo, coperchio, bussola e due rondelle per la sonda |
| [07 · Contaspire](stl/07-Contaspire.stl) | 1 | Disco, due ponti e quattro distanziali. Usare filamento opaco alla luce dei sensori |
| [08 · Campo](stl/08-Campo.stl) | 1 | 27 e 31 denti per il filo grande |
| [09 · Sonda, primo strato](stl/09-Sonda-andata.stl) | 1 | 16 e 68 denti, modulo 2 |
| [10 · Sonda, secondo strato](stl/10-Sonda-ritorno.stl) | 1 | 16, 24 e 68 denti, modulo 1,5 |

Nella galleria personale di Tinkercad cerca **Avvolgitrice 01, 02, 04–10**. Per il piano 03 usa **Dima di avvolgimento - stampare 2 volte**. Chi ha già le due dime può saltarlo.

## Sequenza di lavoro

1. Prova 01. Se la giunzione è liscia, passa al 02 con le due dime. Per verificare l’aggancio a piena altezza servono le due metà con dentini dello stesso diametro.
2. Monta 04–08 e fai le prove a vuoto. Per i sette gusci usa sempre la coppia 27/31. Il passo nominale è 0,871 mm per giro. Conferma il diametro **finito**, smalto incluso, prima di scegliere il filo.
3. Solo dopo il collaudo passa agli altri diametri. Stampa due copie per diametro dei singoli `Guscio-50` fino a `Guscio-100`. Per Ø40 hai già la coppia 02. Non abbinare una metà nuova a una vecchia.
4. Per la bobina esploratrice usa il [rocchetto e la sua flangia](../stampa/04-Sonda-tre-pezzi-x1.stl), l’adattatore del piano 06 e i gruppi 09–10. Il filo resta intero. Il cambio di ruote avviene a mano dopo 30 giri.

Apri il file HTML scaricato in un browser con WebGL per cambiare vista, avanzare di un giro o provare l’incastro. Contiene le geometrie e la libreria grafica. Il disegno dei fili rappresenta l’occupazione degli strati e omette il tratto in arrivo dalla bobina di scorta.

I sorgenti e la procedura di rigenerazione sono descritti in [Verifica](Verifica.md). Questo kit riguarda l’avvolgitrice. I supporti del [banco di misura](../README.md) sono un progetto distinto.
