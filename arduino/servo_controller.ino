#include <Servo.h>


Servo sPlastic;
Servo sPaper;
Servo sOrganic;


const int PIN_PLASTIC = 9;
const int PIN_PAPER = 10;
const int PIN_ORGANIC = 11;


String inputString = "";


void setup() {
Serial.begin(115200);
sPlastic.attach(PIN_PLASTIC);
sPaper.attach(PIN_PAPER);
sOrganic.attach(PIN_ORGANIC);
// initialize to closed positions
sPlastic.write(0);
sPaper.write(0);
sOrganic.write(0);
}


void loop() {
if (Serial.available()) {
inputString = Serial.readStringUntil('\n');
inputString.trim();
if (inputString.startsWith("BIN:")) {
String bin = inputString.substring(4);
if (bin == "plastic") {
triggerServo(sPlastic);
} else if (bin == "paper") {
triggerServo(sPaper);
} else if (bin == "organic") {
triggerServo(sOrganic);
}
}
}
}


void triggerServo(Servo &s) {
s.write(90); // rotate to drop position
delay(800);
s.write(0); // back to closed
}