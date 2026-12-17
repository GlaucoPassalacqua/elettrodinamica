# Elettrodinamica

## Le due bobine di Pohl

Banco didattico per confrontare il campo **H**, calcolato a partire dalla corrente, con la variazione di **B** ricavata dal primo slancio di un galvanometro a bobina mobile. Il progetto è in fase di prototipo. Le dimensioni sono state controllate nel modello digitale. Stampa, montaggio e misure restano da collaudare.

![Sonda verde estratta, bobina di campo, carrello e selettori](disegni/Vista-esterna.png)

**[Relazione illustrata e scheda di laboratorio](documenti/Due-bobine-Pohl.pdf)** · **[Pacchetto di stampa](stampa/Pohl-stampa-e-montaggio.zip?raw=1)** · **[Scarica il banco 3D interattivo](disegni/Banco-3D.html?raw=1)**

Aprire il file HTML scaricato in un browser con WebGL. Trascinare per ruotare il banco e usare il cursore per sfilare la sonda. Il modello funziona anche offline.

| Sonda al centro | Supporti con bobina di campo nascosta |
|---|---|
| [![Sonda in misura](disegni/In-misura.png)](disegni/In-misura.png) | [![Selle e carrello](disegni/Supporti.png)](disegni/Supporti.png) |

### Avvolgitrice manuale e contaspire

[Guida e componenti](avvolgitrice/README.md) · [Kit da stampare e programma Arduino](avvolgitrice/Kit-avvolgitrice.zip?raw=1) · [Modello interattivo](avvolgitrice/Avvolgitrice-3D.html?raw=1)

[![Avvolgitrice manuale con guidafilo e contaspire](avvolgitrice/Montaggio.png)](avvolgitrice/README.md)

Per i gusci con incastri stampa prima il [provino breve](avvolgitrice/stl/01-Prova-breve.stl). Le nuove metà si usano in coppia. I vecchi piani senza denti rimangono disponibili. [Prove eseguite e collaudo da completare](avvolgitrice/Verifica.md).

### Per iniziare in laboratorio

- [Quattro piani di stampa e 14 file singoli](stampa/Bobine-4-piani-e-singoli.zip?raw=1). La piastra e l’esploratrice stanno sullo stesso piano da stampare una volta. Vedi le [quantità e le alternative](stampa/README.md).
- [Taratura balistica](taratura/README.md) con [schema elettrico](taratura/Schema-taratura-PeakTech.pdf), [lista della spesa](taratura/Taratura-Pohl-lista-e-schema.pdf), prova su carico fittizio e [programmi Arduino in ZIP](taratura/Kit-taratura-Pohl.zip?raw=1).
- [Strumenti disponibili](documenti/Strumenti.md). L’amperometro della bobina di campo e il galvanometro dell’esploratrice appartengono a due circuiti separati.

### Punto di partenza

- **Campo** — Sette gusci da 40 a 100 mm, 100 spire per guscio di rame smaltato da 0,80 mm. In serie concorde, a 0,50 A, il modello prevede circa 3,93 mT al centro e 1,37 W nel rame.
- **Esploratrice** — Rocchetto da 20 mm con 60 spire iniziali di rame da 0,20 mm. La battuta porta il centro della sonda a 70 mm dalla faccia esterna del disco. Il salto di corrente da 0,50 A a zero produce in teoria circa 78 µV·s a circuito aperto.
- **Misura** — La corrente è continua. Si osserva separatamente il transitorio di accensione o spegnimento. Le scelte di alimentazione, protezione e taratura dipendono dagli strumenti disponibili.

### Materiali del progetto

1. [Montaggio, selettori, collegamento della sonda e decisioni aperte](documenti/Progetto.md)
2. [Previsioni per tutte le 127 selezioni](documenti/127-configurazioni.csv) e [registro degli strumenti da banco](documenti/Strumenti.md)
3. [Vista laterale](disegni/Di-lato.png), [sezione interattiva dei gusci](disegni/Anteprima-35.html?raw=1) e [assieme STL di riferimento](disegni/Assieme-35-solo-anteprima.stl)
4. [Componenti e quantità di stampa](stampa/README.md), [sorgenti dei modelli e dei calcoli](sorgenti/README.md), [versioni precedenti](archivio/README.md)

La piastra a 14 sedi del kit permette di collegare i capi dei sette avvolgimenti. Il banco 3D illustra una proposta successiva con sette selettori indipendenti. **Carrello, base, selle, sistema di blocco e selettori sono studi di ingombro.** Il loro disegno costruttivo e il cablaggio definitivo restano aperti.

## Testo di riferimento

Robert Wichard Pohl, *Elektrizitätslehre* (Elettrologia), 17ª edizione, Springer, 1960.

[Traduzione russa del 1962 (PDF)](https://ikfia.ysn.ru/wp-content/uploads/2018/01/Pohl1962ru-1.pdf)
