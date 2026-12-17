from calcolo_pohl import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import pymupdf as pdf
import os
fontdir=Path(os.environ.get('POHL_FONTS','C:/Windows/Fonts'))
for f,n in [('R','calibri'),('B','calibrib'),('L','calibril')]:
    pdfmetrics.registerFont(TTFont(f,str(fontdir/(n+'.ttf'))))
filename=kit/'Due-bobine-Pohl.pdf'
c=Canvas(str(filename),pagesize=A4)
c.setTitle('Due bobine per l’esperimento di Pohl')
c.setAuthor('Laboratorio di elettrodinamica')
W,H=A4
ink='#142F43'; teal='#006962'; rust='#A34317'; muted='#445C6D'; rule='#CBD8DC'; paper='#F0F6F6';cream='#FFF1E4';white='#FFFFFF'
def txt(x,y,s,fs=11,f='R',col=ink,align='l'):
    size=pdfmetrics.stringWidth(s,f,fs)
    if align=='r':x-=size
    elif align=='c':x-=size/2
    assert x>15 and x+size<W-15, (s,x,size)
    c.setFillColor(HexColor(col));c.setFont(f,fs);c.drawString(x,H-y,s)
def rect(x,y,w,h,fill=paper):
    c.setFillColor(HexColor(fill));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def line(x,y,x2,y2,col=rule,th=.7):
    c.setStrokeColor(HexColor(col));c.setLineWidth(th);c.line(x,H-y,x2,H-y2)
def para(y,s,x=40,w=515,fs=11.4,lh=14.1,f='R',col=ink):
    b=''
    for word in s.split():
        if pdfmetrics.stringWidth(b+' '+word,f,fs)>w:
            txt(x,y,b,fs,f,col);y+=lh;b=''
        b=(b+' '+word).strip()
    if b:txt(x,y,b,fs,f,col)
    return y
def sec(y,t):txt(40,y,t,15,'B',teal)
def start(n,topic,title):
    rect(40,31,20,4,teal);txt(68,37,'ELETTRODINAMICA    /    LABORATORIO DI POHL',9.4,'B',teal)
    txt(555,37,topic,9.4,'B',muted,'r')
    txt(40,76,title,27,'B')
    line(40,797,555,797);txt(40,815,'DUE BOBINE    /    Progetto preliminare    •    Verifica sperimentale necessaria',9.4,'R',muted)
    txt(555,815,f'{n}   /   6',10,'B',teal,'r')
def fmt(v,n=2):return f'{v:.{n}f}'.replace('.',',')
def table(y,cols,rows,hh=23,fs=10.4):
    for i,row in enumerate(rows):
        ty=y+i*hh
        if not i or i%2:rect(40,ty,515,hh,ink if not i else paper)
        for j,(xx,s) in enumerate(zip(cols,row)):
            txt(xx,ty+hh/2+fs*.32,s,fs,'B' if not i or j==0 else 'R',white if not i else ink,'r' if j else 'l')
    line(40,y+hh*len(rows),555,y+hh*len(rows))
def callout(y,hh,title,desc):
    rect(40,y,515,hh,cream);rect(40,y,3,hh,rust)
    txt(52,y+19,title,12.2,'B',rust)
    assert para(y+36,desc,x=52,w=490,fs=10.9,lh=13)<y+hh-2
def link(x,y,label,url):
    txt(x,y,label,9.3,'B',teal)
    tw=pdfmetrics.stringWidth(label,'B',9.3)
    c.linkURL(url,(x,H-y-3,x+tw,H-y+10),relative=0,thickness=0)
    line(x,y+2,x+tw,y+2,teal,.38)
def summary(y,values):
    for j,(lab,val) in enumerate(values):
        x=40+j*173
        rect(x,y,169,50,paper)
        txt(x+10,y+16,lab,9.2,'B',muted);txt(x+10,y+39,val,17.5,'B',teal)
def draw_section():
    cx=231;cy=323;s=2.18
    def r(a,b,length,diam,col):
        rect(cx+a*s,cy+b*s,length*s,diam*s,col)
    for side in (-1,1):
        for k in range(7):
            rad=20+5*k;wall=2 if k==0 else 3.5
            def rr(z1,z2,r1,r2,color):r(z1,min(r1*side,r2*side),z2-z1,r2-r1,color)
            rr(-59.8,59.8,rad-wall,rad,'#C6D4D9')
            rr(-43.5,43.5,rad,rad+.87,rust)
            for m in (-1,1):
                rr(m*50.6-1.1,m*50.6+1.1,rad,rad+1,'#93A8B1')
        rr(-70,-60,18,55,ink);rr(60,70,18,55,ink)
        rr(-73,-70,0,20.5,teal);rr(-70,-64,0,17.3,teal)
        rr(-64,-6.4,3.9,8,teal);rr(-6.4,-4,6.2,17.3,teal)
        rr(4,6.4,6.2,17.3,teal);rr(-4,4,6.2,10,teal)
        rr(-3.52,3.52,10,10.47,'#EF9E3D')
    c.setDash(2.5,2);line(45,cy,408,cy,muted,.65);line(cx,cy-129,cx,cy+129,muted,.5);c.setDash()
    line(cx-43.5*s,184,cx+43.5*s,184,rust,1)
    for z in (-43.5,43.5):line(cx+z*s,181,cx+z*s,189,rust)
    txt(cx,176,'87 mm avvolti',10,'B',rust,'c')
    line(cx-70*s,461,cx,461,teal,1)
    for x in (cx-70*s,cx):line(x,457,x,464,teal,1)
    txt(cx-35*s,477,'70 mm fino al centro',10,'B',teal,'c')
    for yy,col,label,lines in [(202,rust,'CAMPO',['7 gusci concentrici','100 spire per guscio','Ø da 40 a 100 mm']), (288,teal,'SONDA',['60 spire su Ø 20 mm','Flange Ø 34,6 mm','Foro nominale Ø 36 mm']), (378,ink,'BATTUTA',['Inserire dalla sinistra','fino al contatto con','la faccia del disco.'])]:
        rect(416,yy-7,8,8,col);txt(431,yy,label,10,'B',col)
        for j,st in enumerate(lines):txt(416,yy+18+14*j,st,10.4,'R',muted)
start(1,'01    /    ASSETTO','Una bobina genera il campo, l’altra lo misura')
para(101,'Sette avvolgimenti concentrici formano la bobina di campo in aria. Una bobina esploratrice estraibile rileva la variazione di flusso. Il galvanometro misura l’impulso di tensione tramite la prima deviazione, dopo la taratura.')
txt(40,149,'SEZIONE ASSIALE    /    Quote in millimetri, senza aste esterne e cablaggi',9.8,'B',muted)
draw_section()
summary(494,[('CORRENTE DI LAVORO','0,50 A'),('CAMPO AL CENTRO','3,93 mT'),('POTENZA NEL RAME','1,37 W')])
sec(576,'Una sola fila ordinata su ogni supporto')
para(596,'Sceglierei 100 spire di filo da 0,80 mm su ciascun guscio. Le sette file si sovrappongono radialmente quando si montano i gusci. Con questa sezione il rame dissipa poco calore e ogni fila si può controllare da sola prima di inserirla nella successiva.')
para(651,'Con tutte le sezioni in serie concorde si hanno 700 spire e 350 ampere-spire a 0,50 A. Per gli avvolgimenti di lunghezza finita, al centro si prevedono 3.127 A/m. Il modello di solenoide infinito darebbe 4.023 A/m, circa il 29% in più.')
callout(705,70,'Prima di collegare il galvanometro','Servono il modello dello strumento, la resistenza interna, la sensibilità, i limiti di ingresso e il periodo di oscillazione o il tempo di risposta. La taratura determina se 60 spire sono adatte e quale resistenza di protezione usare.')
c.showPage()
start(2,'02    /    CAMPO','Sette avvolgimenti in serie')
sec(109,'Rame smaltato di grado 2, sezione nominale 0,503 mm²')
para(130,'Il diametro del rame è 0,80 mm. Con lo smalto assumo 0,870 mm. Cento spire accostate occupano 87 mm dei 97,2 mm disponibili, con 5,1 mm liberi per lato. Anche al diametro finito di 0,884 mm restano 4,4 mm per lato. Misurare il filo acquistato prima di tracciare i margini.')
rows=[('Guscio','Ø supporto','R medio','Filo attivo','R a 20 °C','H a 0,50 A')]
for i,(l,r,k) in enumerate(zip(D['lens'],D['field'],D['sections'])):
    rows.append((f'G{i+1}',f'{40+10*i} mm',fmt(1000*r,3)+' mm',fmt(l)+' m',fmt((l+.6)*D['R']/D['wire'])+' Ω',fmt(k*.5,1)+' A/m'))
table(185,[49,181,265,350,438,544],rows,21.5,10.6)
para(375,'Con 30 cm di filo libero a ciascun capo, la lunghezza totale è circa 160 m e la massa di solo rame è 719 g. Prevedere 180 m con margine. Resistenza nominale 5,49 Ω a 20 °C, esclusi ponticelli e contatti. La colonna del filo attivo esclude i capi liberi.',fs=10.7,lh=13)
sec(438,'Collegare le sette sezioni nello stesso verso')
for i in range(7):
    x=68+i*72
    txt(x+11,463,'G'+str(i+1),10,'B',muted,'c')
    rect(x-6,474,34,14,paper)
    line(x,481,x+22,481,teal,2.1)
    for dx,t in [(0,'I'),(22,'F')]:
        c.setFillColor(HexColor(ink));c.circle(x+dx,H-481,3.8,stroke=0,fill=1)
        txt(x+dx,502,t,9,'B',teal,'c')
    if i<6:line(x+26,481,x+68,481,rust,1.8)
txt(45,485,'+',14,'B',ink);txt(537,485,'−',14,'B',ink)
para(526,'I = inizio, F = fine. I sei ponticelli arancioni collegano la fine di ogni sezione all’inizio della successiva. Collegare la sorgente ai due capi estremi. Cambiare configurazione solo a corrente nulla. Usare contatti metallici, con smalto rimosso alle sole estremità.',fs=11)
sec(591,'Ingombri per la stampa a pezzi')
table(606,[50,390,540],[('File STL nel pacchetto','Ingombro sul piano','Copie'),('01  •  Sette semigusci','107 × 102 mm','2'),('02  •  Disco con due aste orizzontali','140 × 147 mm','2'),('03  •  Piastra a 14 sedi','144 × 44 mm','1'),('04  •  Sonda in tre pezzi','82 × 75 mm','1'),('05  •  Dima a gradini','103 × 103 mm','2')],21.5,10.6)
para(755,'Scala 100 %, millimetri. Verificare anche la zona esclusa e gli eventuali bordi di adesione. I due gruppi 01 e 02, ripetuti due volte, comprendono i quattordici semigusci, i due dischi e le quattro aste.',fs=10.4,lh=12.4,col=muted)
c.showPage()
start(3,'03    /    OFFICINA','Avvolgere un guscio alla volta')
sec(107,'Dima universale   /   due copie identiche')
def jig():
    x,y=172,192
    for side in (-1,1):
        for i in range(8):
            rr=[51.5,46.15,41.15,36.15,31.15,26.15,21.15,17.65][i]
            q=x+side*(97-5*i)
            rect(q-2.55,y-rr*1.1,5.1,rr*2.2,teal)
        rect(x-79.5,y+side*35*1.1-2,159,4,ink)
        rect(x-61,y+side*38*1.1-1.6,122,3.2,rust)
    rect(x-120,y-4.1,240,8.2,'#9BABAE')
    txt(x,268,'Barra M8 temporanea, rotazione a mano',10,'B',muted,'c')
jig()
para(138,'Le due dime entrano alle estremità del cilindro. Ogni diametro ha il suo gradino, con circa 0,35 mm di gioco radiale. Le due aperture laterali lasciano uscire il filo.',x=321,w=228,fs=10.9,lh=13.2)
para(219,'Usare una barra M8 lunga circa 230 mm, due rondelle e due dadi. Il foro stampato è Ø 8,6 mm. Stringere appena quanto basta per tenere uniti i due semigusci.',x=321,w=228,fs=10.9,lh=13.2)
for i,s in enumerate([
    'Provare a secco i semigusci. Allineare gli intagli e le finestre dei bordini con le aperture delle dime. Verificare le uscite come a pagina 6 e smussare le bave che potrebbero graffiare lo smalto.',
    'Segnare la mezzeria e le due estremità della fascia da avvolgere. Lasciare 30 cm di capo iniziale. Girare lentamente a mano con tensione moderata e guidare il filo contro la spira precedente. Contare a gruppi di dieci.',
    'Alla centesima spira bloccare i capi fuori dalla pista, senza sovrapporli alle spire. Etichettare inizio e fine. Sfilare le dime e togliere la barra. Provare gli incastri e misurare la resistenza. Ripetere per gli altri sei diametri.']):
    yy=303+i*54
    txt(40,yy,'0'+str(i+1),12,'B',rust);para(yy,s,x=66,w=489,fs=10.9,lh=13)
sec(477,'Esploratrice   /   cominciare con due strati da 30 spire')
para(497,'Usare filo smaltato Ø 0,20 mm di rame e circa 0,235 mm finito. Nella gola da 8 mm sul tamburo Ø 20 mm, trenta spire accostate occupano 7,05 mm. Con 60 spire servono circa 4,9 m di filo, compreso 1 m totale di capi liberi. Tenere disponibili 20 m se si prevede di aumentare gli strati.',fs=11,lh=13.6)
for k,(lab,body) in enumerate([
    ('Rocchetto','Provare a secco la rondella Ø 34,6 mm sul risalto Ø 16 mm. Fissarla a filo con adesivo isolante compatibile col materiale, senza invadere la gola. Smussare i bordi dei passafili.'),
    ('Avvolgimento','Far entrare il capo iniziale dal foro più vicino all’asse. Al ritorno invertire solo l’avanzamento assiale, mantenendo il verso della corrente attorno all’asse. Portare il capo finale nel secondo foro.'),
    ('Portasonda','Passare i capi nella finestra della battuta. Inserire il perno Ø 11,9 mm nel foro Ø 12,4 mm fino alla spalla e bloccarlo. Intrecciare i capi verso lo strumento. Non forzare l’inserimento della sonda.')]):
    yy=571+k*71
    txt(40,yy,'0'+str(k+1),14,'B',teal);txt(68,yy,lab,11.8,'B')
    para(yy+15,body,x=68,w=485,fs=10.6,lh=12.4)
c.showPage()
start(4,'04    /    TEMPERATURA','Mezzo ampere come punto di lavoro')
para(102,'Un alimentatore da banco isolato, regolabile in tensione e in corrente, da 0–12 V e almeno 1 A offre margine. Per la prova si imposta il limite di corrente, partendo da 50 mA con un limite di tensione di circa 4 V. Aumentare solo dopo i controlli, fino al valore di progetto di 0,50 A.')
sec(169,'Effetto della corrente con le sette sezioni in serie')
rows=[('Corrente','Tensione¹','Potenza¹','B al centro','ΔT in 10 s','ΔT in 10 min')]
for i in (.1,.25,.5,.75,1.):
    rows.append((fmt(i)+' A',fmt(i*D['R'])+' V',fmt(i*i*D['R'])+' W',fmt(1000*i*D['B'])+' mT',fmt(adiabatic(i,10),3)+' °C',fmt(adiabatic(i,600),1)+' °C'))
table(184,[50,186,259,350,443,545],rows,21.5,10.6)
para(331,'¹ Tensione sulla bobina e potenza a regime elettrico con rame a 20 °C. ΔT è l’aumento medio del rame da 25 °C a corrente costante, senza dispersioni e con resistenza variabile. Le ultime due righe servono al confronto. Il modello non predice la temperatura locale di un contatto, né quella a regime della plastica.',fs=10.5,lh=12.8,col=muted)
sec(392,'Supporti e fili')
para(412,'Sceglierei PETG comune senza cariche metalliche. Per il Prusament PETG la scheda riporta 68 °C nella prova di flessione sotto carico (HDT). Il PLA comune può deformarsi sopra circa 60 °C. Questi dati di laboratorio non garantiscono la stabilità di un guscio stampato sotto tensione.',fs=11.2)
para(470,'Per il prototipo propongo di fermarsi già a 40 °C sulla parte più calda accessibile o prima, se si notano cedimenti o riscaldamenti localizzati. È una soglia di prova prudenziale. Posizionare un sensore a contatto isolato vicino all’avvolgimento interno senza incastrarlo nel gioco di 0,5 mm fra i bordini e il guscio vicino.',fs=11.2)
sec(548,'Prova preliminare della sola bobina di campo')
for k,s in enumerate([
    'A circuito disalimentato, controllare ogni resistenza, i collegamenti e l’isolamento fra campo e sonda. Tenere il galvanometro scollegato e separare i capi dell’esploratrice.',
    'Prevedere una protezione contro la sovratensione induttiva. Per il solo comando in continua si può usare un diodo di ricircolo in parallelo alla serie, catodo al positivo, con portata e tensione inversa adeguate. Verificare che il comando usato sia compatibile con carichi induttivi.',
    'Alimentare per 10 s, poi riportare la corrente a zero lasciando collegata la protezione. Misurare la temperatura dei gusci, del rame e dei morsetti. Tornare vicino alla temperatura ambiente prima di ripetere. Procedere per gradi da 0,05 a 0,10, 0,25 e infine 0,50 A.']):
    yy=572+[0,55,127][k]
    txt(40,yy,str(k+1),13,'B',rust);para(yy,s,x=62,w=492,fs=10.9,lh=13.2)
c.showPage()
start(5,'05    /    GALVANOMETRO','Tarare il primo slancio')
para(102,'La sonda è indipendente dall’alimentazione. L’impulso deve esaurirsi prima che la bobina mobile del galvanometro si sposti apprezzabilmente. Prima di usare questo metodo verificare il comportamento balistico e i limiti dello strumento. Non collegarlo direttamente alla sorgente o alla sonda senza protezione.')
sec(174,'Scegliere le spire in base alla taratura')
rows=[('Strati','Spire','R sonda¹','Area totale A','Fattore k','Impulso²')]
for n in (2,4,6,8):
    q=solve(ns=n)
    rows.append((str(n),str(n*30),fmt(q['Rs'])+' Ω',fmt(q['A'],5)+' m²',fmt(q['corr'],4),fmt(q['M']*5e5,1)+' µV·s'))
table(188,[51,148,238,350,434,544],rows,21,10.4)
para(310,'¹ A 20 °C, capi compresi.   ² Valore assoluto per una singola variazione di 0,50 A. Con 60 spire e una variazione di soli 50 mA si prevedono 7,79 µV·s. Anche questo impulso va confrontato con i limiti dello strumento.',fs=10.4,lh=12.4,col=muted)
for k,s in enumerate([
    'Determinare la protezione in serie dai dati del galvanometro e dal picco di tensione previsto o misurato. Tarare con impulsi noti e limitati, mantenendo la sonda, i cavi e la medesima resistenza totale nel circuito. Usare impulsi di area nota compatibili con le specifiche dello strumento.',
    'Per un impulso rettangolare noto calcolare K = |U| Δt / |α|, in V·s per divisione. Misurare la prima deviazione α e verificare la linearità. Ripetere a parità di area con due durate diverse. Se le deviazioni differiscono sensibilmente, il metodo balistico va riesaminato.',
    'Collocare la sonda in battuta. Misurare la variazione di corrente e la prima deviazione per un solo fronte. Attendere il ritorno allo zero prima del fronte opposto. Ritarare dopo ogni modifica al circuito di misura.']):
    yy=359+[0,62,124][k]
    txt(40,yy,str(k+1),13,'B',rust);para(yy,s,x=62,w=492,fs=10.7,lh=12.7)
rect(40,530,515,60,paper)
txt(53,551,'|ΔH| = 6.253 m⁻¹ × |ΔI|             |ΔB al centro| ≈ K |α| / (k A)',12,'B',teal)
txt(53,575,'μ stimata = |ΔB al centro| / |ΔH|             Valore atteso in aria ≈ 1,257 µH/m',11.7,'B',ink)
para(609,'Usare ampere, metri e volt-secondi. Il fattore k corregge la media spaziale sulla sonda centrata. Per ogni guscio H = N I / √(l² + 4r²), con l lunghezza avvolta e r raggio medio. Il coefficiente di 6.253 m⁻¹ vale per la somma dei sette gusci concordi nelle dimensioni nominali.',fs=10.7,lh=12.8)
line(40,661,555,661)
txt(40,678,'METODO E FONTI    /    Collegamenti alle fonti tecniche',9.6,'B',muted)
url='https://ikfia.ysn.ru/wp-content/uploads/2018/01/Pohl1962ru-1.pdf#page='
link(40,696,'Pohl, §§ 50–53',url+'106')
link(132,696,'Pohl, § 59, eq. 73',url+'123')
link(231,696,'NIST, spire coassiali','https://dlmf.nist.gov/19.34')
link(343,696,'Elektrisola, sonda','https://www.elektrisola.com/Attachments/TechnicalDataBySize/ELEKTRISOLA_EnCuWire_IECJIS_Datasheet_eng.pdf')
link(448,696,'NIST, rame','https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular31e3.pdf#page=33')
link(40,713,'Prusament PETG','https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf#page=2')
link(132,713,'Prusa, PLA','https://help.prusa3d.com/article/pla_2062')
link(231,713,'CDA, dati termici','https://www.copper.org/publications/pub_list/pdf/7014.pdf#page=44')
link(343,713,'TI, carichi induttivi','https://www.ti.com/document-viewer/lit/html/snvaa45')
link(448,713,'NBS, galvanometro','https://www.govinfo.gov/content/pkg/GOVPUB-C13-517565e3eb344775a01206a6e108cf24/pdf/GOVPUB-C13-517565e3eb344775a01206a6e108cf24.pdf#page=13')
link(40,730,'Supreme Cable, filo di campo Ø 0,80 mm','https://www.sucaco.com/assets/img/pdf/Catalog%20Enamelled%20Wire%20Cable.pdf#page=14')
para(752,'Calcolo su spire circolari coassiali. Rame a 20 °C con resistività 0,017241 Ω·mm²/m, densità 8.940 kg/m³, calore specifico 385 J/(kg·K) e coefficiente 0,00393 K⁻¹. Modello termico m c dT/dt = R(T) I². Nessun dato è una misura del prototipo.',fs=9.6,lh=11.5,col=muted)
c.showPage()
start(6,'06    /    PROVA PRATICA','Il percorso del filo e la prima misura')
sec(109,'Provare prima due gusci adiacenti, Ø 40 e Ø 50 mm')
para(131,'Ogni capo passa per il suo disco. Lasciare che il filo rientri verso il guscio su cui è avvolto prima della fine dello scasso del guscio successivo. Lo schema ingrandisce la zona del bordino. L’altra estremità è simmetrica.')
txt(40,188,'DETTAGLIO LOCALE    /    Vista lungo il passaggio, distanze assiali dalla faccia esterna del disco',9.7,'B',muted)
def xx(z):return 65+(z-14)*26
def yy(r):return 323-r*20
rect(xx(15.6),yy(5),xx(32)-xx(15.6),40,'#91AAB5')
rect(xx(24),yy(3),xx(32)-xx(24),30,'#91AAB5')
rect(xx(15.6),yy(-.055),xx(32)-xx(15.6),37,'#436579')
rect(xx(21.4),yy(0),xx(32)-xx(21.4),3,'#436579')
txt(xx(16),yy(3.75),'Guscio successivo',11,'B',ink)
txt(xx(16),yy(-1.15),'Guscio da avvolgere',11,'B',white)
line(xx(24),yy(1.5),xx(24),yy(.08),ink,.6)
txt(xx(24.4),yy(2.15),'Fine dello scasso',10.7,'B',ink)
path=c.beginPath()
path.moveTo(xx(14),H-yy(2));path.lineTo(xx(17),H-yy(2))
path.curveTo(xx(19.3),H-yy(2),xx(21.3),H-yy(.64),xx(23.5),H-yy(.64))
path.lineTo(xx(25.8),H-yy(.5))
c.setStrokeColor(HexColor(rust));c.setLineWidth(16.7);c.drawPath(path,stroke=1,fill=0)
for i in range(7):
    c.setFillColor(HexColor(rust));c.ellipse(xx(25.8+i*.884),H-yy(.02),xx(25.8+(i+1)*.884),H-yy(.884),stroke=0,fill=1)
for pos,label in [(17,'17 mm'),(23.5,'23,5 mm'),(26.24,'26,2 mm')]:
    line(xx(pos),364,xx(pos),372,muted);txt(xx(pos),385,label,10,'B',muted,'c')
txt(65,274,'Dal foro',10,'B',rust)
para(408,'Esempio limite con filo finito da 0,884 mm. Dal foro, a raggio R + 2 mm, accompagnare la curva fra 17 e 23,5 mm. A 24 mm lo scasso finisce. Il filo può poi girare verso la prima spira. Verificare a mano che scorra senza schiacciarsi. Le quote sono indicative e dipendono dal filo reale.',fs=10.9)
sec(480,'Registro di laboratorio')
txt(40,504,'Galvanometro e portata',10.7,'B');line(157,505,348,505)
txt(361,504,'Protezione in serie',10.7,'B');line(454,505,555,505)
txt(40,532,'K (µV·s / divisione)',10.7,'B');line(134,533,256,533)
txt(268,532,'Spire sonda',10.7,'B');line(327,533,390,533)
txt(403,532,'T iniziale (°C)',10.7,'B');line(471,533,555,533)
table(553,[48,149,245,342,409,483,544],[('Prova','|ΔI| (mA)','|α| (div.)','K |α| (µV·s)','ΔB (mT)','μ (µH/m)','T (°C)')]+[(str(i),'','','','','','') for i in range(1,6)],26.4,10.2)
para(738,'Registrare un solo fronte per volta e annotare il segno a parte. A parità di salto di corrente, confrontare le deviazioni di apertura e chiusura. Se l’indice arriva a fondo scala, interrompere le prove e rivedere la protezione.',fs=10.7,lh=13,col=muted)
c.showPage()
c.save()
doc=pdf.open(filename)
assert len(doc)==6 and len(doc[4].get_links())==11
for i,page in enumerate(doc):
    pg=page.get_text()
    assert '�' not in pg
    page.get_pixmap(matrix=pdf.Matrix(1,1)).save(str(kit/f'pohl-{i}.png'))
print(filename)
