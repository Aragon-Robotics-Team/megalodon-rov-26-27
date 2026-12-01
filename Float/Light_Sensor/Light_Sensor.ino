// name the pin, like saving it as a variable
const int tempPin = A0;

void setup() {
  // put your setup code here, to run once:
  pinMode(A0,INPUT);
  Serial.begin(115200);
  delay(1000);
}

void loop() {
  // put your main code here, to run repeatedly:
  int tempValue = analogRead(tempPin);
  int tempCelcius = (tempValue - 0.5) * 100.0;
  int tempFarenheit = ((tempCelcius * 9.0 / 5.0) + 32.0);
  Serial.println(tempCelcius);
}
