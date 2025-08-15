
/*
  ESP32 - Protocolo mínimo para o projeto "Derrote a Bruxa"
  Comandos (linha terminada com \n):
    PING          -> PONG
    LED:1 / LED:0 -> Liga/Desliga LED embutido
    ALVO:<n>      -> define gesto esperado (0..5) -> responde ALVO_OK
    GESTO:<n>     -> compara com ALVO          -> responde OK ou ERRO
*/

#include <Arduino.h>

#ifndef LED_BUILTIN
#define LED_BUILTIN 2
#endif

int gestoAlvo = -1;
String buffer = "";

void setup() {
  Serial.begin(115200);
  pinMode(LED_BUILTIN, OUTPUT);
  digitalWrite(LED_BUILTIN, LOW);
  delay(200);
  Serial.println("READY");
}

void processLine(String line) {
  line.trim();
  if (line.length() == 0) return;

  if (line.equalsIgnoreCase("PING")) {
    Serial.println("PONG");
    return;
  }

  if (line.startsWith("LED:")) {
    int v = line.substring(4).toInt();
    digitalWrite(LED_BUILTIN, v ? HIGH : LOW);
    Serial.println("LED_OK");
    return;
  }

  if (line.startsWith("ALVO:")) {
    gestoAlvo = line.substring(5).toInt();
    Serial.println("ALVO_OK");
    return;
  }

  if (line.startsWith("GESTO:")) {
    int g = line.substring(6).toInt();
    if (gestoAlvo >= 0 && g == gestoAlvo) {
      Serial.println("OK");
    } else {
      Serial.println("ERRO");
    }
    return;
  }

  // Comando não reconhecido
  Serial.println("CMD_DESCONHECIDO");
}

void loop() {
  while (Serial.available() > 0) {
    char c = (char)Serial.read();
    if (c == '\n') {
      processLine(buffer);
      buffer = "";
    } else if (c != '\r') {
      buffer += c;
    }
  }
}
