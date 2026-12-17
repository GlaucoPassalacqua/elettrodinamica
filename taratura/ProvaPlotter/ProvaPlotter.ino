// ProvaPlotter | Solo sul carico fittizio da 1 kohm, senza sonda e strumento.
// A0 al positivo del carico, GND al ritorno. AREF libero. D9 comanda il CD4053BE.
// D2 pulsante e D3 selettore verso massa. D4 libero = impulsi.
// D4 a massa = solo prova in continua con multimetro, al massimo 5 secondi.
// Con la sonda reale usare invece ImpulsoPohl e scollegare A0 e il ponticello D4.
#include <Arduino.h>
#if !defined(__AVR_ATmega328P__) || F_CPU != 16000000UL
#error Selezionare Arduino Uno R3 con ATmega328P a 16 MHz
#endif
const byte PULSANTE = 2, TEMPO = 3, CONTINUA = 4, COMANDO = 9;
const byte CAMPIONI = 100;
uint16_t campione[CAMPIONI];
bool pronto = false, ultimo = HIGH;
unsigned long cambiato = 0;

void setup() {
  digitalWrite(COMANDO, LOW);
  pinMode(COMANDO, OUTPUT);
  pinMode(PULSANTE, INPUT_PULLUP);
  pinMode(TEMPO, INPUT_PULLUP);
  pinMode(CONTINUA, INPUT_PULLUP);
  TCCR1B = 0;
  TCCR1A = 0;
  TIMSK1 = 0;
  Serial.begin(115200);
  analogReference(INTERNAL);
  analogRead(A0);
  delay(10);
  for (byte i=0; i<10; i++) analogRead(A0);
  cambiato = millis();
}

void prova(uint16_t durata) {
  // Timer1 normale. 4 us per conteggio. 40 conteggi = 160 us per campione.
  // La registrazione inizia 3,2 ms prima del fronte di salita.
  Serial.flush();
  TCNT1 = 0;
  OCR1A = 800;
  TIFR1 = _BV(OCF1A);
  TCCR1A = _BV(COM1A1) | _BV(COM1A0);
  TCCR1B = _BV(CS11) | _BV(CS10);
  for (byte i = 0; i < CAMPIONI; ++i) {
    const uint16_t istante = i * 40U + 20U;
    while (TCNT1 < istante) {}
    if (i == 20) {
      TCCR1A = _BV(COM1A1);
      OCR1A = 800 + durata;
    }
    campione[i] = analogRead(A0);
  }
  TCCR1B = 0;
  TCCR1A = 0;
  digitalWrite(COMANDO, LOW);
  // Solo dopo la misura. Il grafico mostra i conteggi grezzi, non i millivolt.
  for (byte i = 0; i < CAMPIONI; ++i) {
    Serial.print(F("ADC:"));
    Serial.println(campione[i]);
  }
}

void loop() {
  const bool stato = digitalRead(PULSANTE);
  const unsigned long ora = millis();
  if (stato != ultimo) {
    cambiato = ora;
    ultimo = stato;
  }
  if (ora - cambiato < 25) return;
  if (stato == HIGH) pronto = true;
  else if (pronto) {
    pronto = false;
    if (digitalRead(CONTINUA) == LOW) {
      const unsigned long inizio = millis();
      digitalWrite(COMANDO, HIGH);
      while (digitalRead(PULSANTE) == LOW && digitalRead(CONTINUA) == LOW
             && millis() - inizio < 5000UL) {}
      digitalWrite(COMANDO, LOW);
    } else {
      prova(digitalRead(TEMPO) == LOW ? 2000 : 1000);
    }
  }
}
