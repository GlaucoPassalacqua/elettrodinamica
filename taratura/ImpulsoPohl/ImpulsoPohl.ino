// ImpulsoPohl | Arduino Uno R3, ATmega328P a 16 MHz
// D9 (OC1A) pilota solo il pin 11 del CD4053BE. Mai il galvanometro.
// D2: pulsante verso GND. D3: aperto 4 ms, verso GND 8 ms.
// Timer1 riservato. L'ampiezza si seleziona sul partitore esterno.
#include <Arduino.h>
#if !defined(__AVR_ATmega328P__) || F_CPU != 16000000UL
#error Selezionare Arduino Uno R3 con ATmega328P a 16 MHz
#endif

const byte PULSANTE = 2, TEMPO = 3, COMANDO = 9;
bool pronto = false, ultimo = HIGH;
unsigned long cambiato = 0;

void setup() {
  digitalWrite(COMANDO, LOW);
  pinMode(COMANDO, OUTPUT);
  pinMode(PULSANTE, INPUT_PULLUP);
  pinMode(TEMPO, INPUT_PULLUP);
  TCCR1B = 0;
  TCCR1A = 0;
  TIMSK1 = 0;
  cambiato = millis();
}

// In modo normale due confronti hardware producono i due fronti.
// Un conteggio dura 64 / 16 MHz = 4 microsecondi nominali.
void impulso(uint16_t passi) {
  TCNT1 = 0;
  OCR1A = 16;
  TIFR1 = _BV(OCF1A);
  TCCR1A = _BV(COM1A1) | _BV(COM1A0); // alto al primo confronto
  TCCR1B = _BV(CS11) | _BV(CS10);     // divisore 64
  while (!(TIFR1 & _BV(OCF1A))) {}
  TCCR1A = _BV(COM1A1);               // basso al secondo confronto
  OCR1A = 16 + passi;
  TIFR1 = _BV(OCF1A);
  while (!(TIFR1 & _BV(OCF1A))) {}
  TCCR1B = 0;
  TCCR1A = 0;
}

void loop() {
  const bool stato = digitalRead(PULSANTE);
  const unsigned long ora = millis();
  if (stato != ultimo) {
    cambiato = ora;
    ultimo = stato;
  }
  if (ora - cambiato < 25) return;     // antirimbalzo
  if (stato == HIGH) pronto = true;    // riarmo al rilascio
  else if (pronto) {
    pronto = false;
    impulso(digitalRead(TEMPO) == LOW ? 2000 : 1000);
  }
}
