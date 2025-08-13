#define BUZZER 2
#define MOTOR 3
#define LIGHT1 4
#define LIGHT2 5
#define LIGHT3 6
#define LIGHT4 7

bool alertActive = false;
unsigned long previousMillis = 0;
const long blinkInterval = 200; // 200ms

void setup() {
  pinMode(BUZZER, OUTPUT);
  pinMode(MOTOR, OUTPUT);
  pinMode(LIGHT1, OUTPUT);
  pinMode(LIGHT2, OUTPUT);
  pinMode(LIGHT3, OUTPUT);
  pinMode(LIGHT4, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  // Check for serial input
  if (Serial.available() > 0) {
    char signal = Serial.read();
    if (signal == '1') {
      alertActive = true;
    } else if (signal == '0') {
      alertActive = false;
    }
  }

  // If alert is active, turn on buzzer/motor and blink lights
  if (alertActive) {
    digitalWrite(BUZZER, HIGH);
    digitalWrite(MOTOR, HIGH);

    unsigned long currentMillis = millis();
    if (currentMillis - previousMillis >= blinkInterval) {
      previousMillis = currentMillis;
      static bool lightsOn = false;
      lightsOn = !lightsOn;
      digitalWrite(LIGHT1, lightsOn);
      digitalWrite(LIGHT2, lightsOn);
      digitalWrite(LIGHT3, lightsOn);
      digitalWrite(LIGHT4, lightsOn);
    }
  } else {
    // Turn everything off
    digitalWrite(BUZZER, LOW);
    digitalWrite(MOTOR, LOW);
    digitalWrite(LIGHT1, LOW);
    digitalWrite(LIGHT2, LOW);
    digitalWrite(LIGHT3, LOW);
    digitalWrite(LIGHT4, LOW);
  }
}
