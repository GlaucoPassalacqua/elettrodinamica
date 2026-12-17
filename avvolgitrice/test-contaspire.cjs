// Con Node.js e avr8js 0.21, primo argomento = binario raw dell'Uno (senza bootloader).
const a=require('avr8js'),fs=require('fs'),assert=require('node:assert/strict');
const prog=new Uint16Array(16384);
new Uint8Array(prog.buffer).set(fs.readFileSync(process.argv[2]));
const cpu=new a.CPU(prog),b=new a.AVRIOPort(cpu,a.portBConfig),d=new a.AVRIOPort(cpu,a.portDConfig);
new a.AVRTimer(cpu,a.timer0Config);new a.AVRTimer(cpu,a.timer1Config);new a.AVRTimer(cpu,a.timer2Config);
const serial=new a.AVRUSART(cpu,a.usart0Config,16000000);
let lines=[],beeps=0;
serial.onLineTransmit=x=>lines.push(x.trim());
b.addListener((v,old)=>{if((v^old)&16)beeps++;});
const run=ms=>{const end=cpu.cycles+ms*16000;while(cpu.cycles<end){a.avrInstruction(cpu);cpu.tick();}};
let phase=0;
function step(ticks){
  for(let i=0;i<Math.abs(ticks);i++){
    phase=(phase+Math.sign(ticks)+4)%4;
    let s=[0,1,3,2][phase];
    d.setPin(2,Boolean(s&1));d.setPin(3,Boolean(s&2));
    run(0.35);
  }
  run(110);
}
function check(t,goal,err=0){
  console.log(lines.at(-1));
  assert.equal(lines.at(-1),'tick='+t+' meta='+goal+' errori='+err);
  assert.equal(Boolean(cpu.data[0x25]&32),t>=goal*32&&!err);
}
b.setPin(2,true);b.setPin(3,true);d.setPin(2,false);d.setPin(3,false);
run(180);check(0,100);
step(320); check(320,100);
step(-64);check(256,100);
step(1); check(257,100);step(-1);check(256,100);
step(92*32);check(3200,100);assert.ok(beeps>10);
step(-32);check(3168,100);
b.setPin(3,false);b.setPin(2,false);run(20);b.setPin(2,true);run(100);check(3168,100);
b.setPin(2,false);run(970);b.setPin(2,true);check(0,30);
step(-32);check(-32,30);step(31*32);check(960,30);
d.setPin(2,true);d.setPin(3,true);run(120);check(960,30,1);
console.log('OK: avanti, indietro, frazioni, due soglie, LED, piezo, pressione breve, azzeramento e transizione non valida.');
