// Contaspire Pohl - Uno R3, disco a 8 finestre, 2 fasci in quadratura.
// Il valore include la frazione di giro. Non arresta la manovella.
// LCD compatibile HD44780 in modo parallelo a 4 bit, senza librerie esterne.
#include <Arduino.h>
#include <stdio.h>
#include <util/atomic.h>

const uint8_t A_PIN=2, B_PIN=3, RS=4, EN=5, ZERO=10, SEL=11, PIEZO=12;
const int32_t PER_GIRO=32;
const int8_t VERSO=1; // cambiare in -1 se il conteggio procede al contrario
volatile int32_t ticks=0;
volatile uint16_t errori=0;
volatile uint8_t ultimo=0;
uint8_t meta=100;
const int8_t movimento[16]={0,1,-1,0, -1,0,0,1, 1,0,0,-1, 0,-1,1,0};
static uint8_t leggiAB(){return (PIND>>2)&3;}
void fronte(){
  uint8_t nuovo=leggiAB();
  if((nuovo^ultimo)==3) ++errori;
  else ticks+=VERSO*movimento[(ultimo<<2)|nuovo];
  ultimo=nuovo;
}
void nibble(uint8_t nib){
  for(uint8_t i=0;i<4;i++) digitalWrite(6+i,(nib>>i)&1);
  digitalWrite(EN,HIGH);delayMicroseconds(2);digitalWrite(EN,LOW);
  delayMicroseconds(60);
}
void lcdByte(uint8_t valore,bool dato=false){
  digitalWrite(RS,dato);nibble(valore>>4);nibble(valore&15);
}
void riga(uint8_t n,const char *s){
  lcdByte(n?0xc0:0x80);
  for(uint8_t i=0;i<16;++i) lcdByte(*s?*s++:' ',true);
}
void azzera(){
  ATOMIC_BLOCK(ATOMIC_RESTORESTATE){ticks=0;errori=0;ultimo=leggiAB();}
  meta=digitalRead(SEL)?100:30;
  noTone(PIEZO);
  digitalWrite(LED_BUILTIN,LOW);
}
void setup(){
  pinMode(A_PIN,INPUT);pinMode(B_PIN,INPUT); // resistenze esterne
  pinMode(ZERO,INPUT_PULLUP);pinMode(SEL,INPUT_PULLUP);
  for(uint8_t i=4;i<=9;i++)pinMode(i,OUTPUT);
  pinMode(PIEZO,OUTPUT);pinMode(LED_BUILTIN,OUTPUT);
  Serial.begin(115200);
  delay(50);nibble(3);delay(5);nibble(3);delay(1);nibble(3);nibble(2);
  lcdByte(0x28);lcdByte(0x0c);lcdByte(0x06);lcdByte(1);delay(3);
  azzera();
  attachInterrupt(digitalPinToInterrupt(A_PIN),fronte,CHANGE);
  attachInterrupt(digitalPinToInterrupt(B_PIN),fronte,CHANGE);
}
void loop(){
  static uint32_t premuto=0, ultimoDisplay=0;
  static bool gestito=false, raggiunto=false;
  static int32_t precedente=-1000000;
  static uint16_t precedenti=0;
  uint32_t ora=millis();
  if(digitalRead(ZERO)==LOW){
    if(!premuto)premuto=ora;
    if(!gestito && ora-premuto>=800){
      azzera();gestito=true;raggiunto=false;precedente=-1000000;
    }
  }else{premuto=0;gestito=false;}
  int32_t t;
  uint16_t e;
  ATOMIC_BLOCK(ATOMIC_RESTORESTATE){t=ticks;e=errori;}
  bool pieno=t>=meta*PER_GIRO;
  if(pieno && !raggiunto && e==0)tone(PIEZO,2200,250);
  if(pieno!=raggiunto || e!=precedenti)digitalWrite(LED_BUILTIN,pieno && e==0);
  raggiunto=pieno;
  if(ora-ultimoDisplay<80 || (t==precedente && e==precedenti))return;
  ultimoDisplay=ora;precedente=t;precedenti=e;
  char s[28];
  uint32_t mag=t<0?0UL-(uint32_t)t:(uint32_t)t;
  snprintf(s,sizeof s,"%c%lu %02u/32 giri",t<0?'-':'+',(unsigned long)(mag/32),(unsigned)(mag%32));
  riga(0,s);
  if(e)snprintf(s,sizeof s,"Errore AB %u",e);
  else snprintf(s,sizeof s,"%s %u",pieno?"STOP a":"Meta",meta);
  riga(1,s);
  Serial.print(F("tick="));Serial.print(t);
  Serial.print(F(" meta="));Serial.print(meta);
  Serial.print(F(" errori="));Serial.println(e);
}
