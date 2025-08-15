# HALLOWEEN 2025 - Prof Marcelo
# 🧙‍♀️ Jogo da Bruxa + Integração com ESP32

Este projeto cria um jogo simples no **Pygame** (Python) e integra com um **ESP32** via comunicação serial.  
A ideia é que o **PC** rode o jogo, receba dados (por exemplo, de uma câmera ou sensores), envie para o **ESP32**, e o ESP32 responda com comandos que afetam o jogo.

---

## 📌 1. Stack de Tecnologias

- **Python 3.10+** → Linguagem principal para rodar o jogo no PC.  
- **Pygame** → Biblioteca para criar jogos e gráficos em Python.  
- **pySerial** → Biblioteca para comunicação serial com o ESP32.  
- **Arduino IDE** → Para programar o ESP32.  
- **ESP32** → Microcontrolador que receberá dados e enviará respostas ao jogo.

---

## 📦 2. Instalação do Ambiente

### **2.1 Instalar Python**
Baixe e instale o Python pelo site oficial:  
🔗 https://www.python.org/downloads/

⚠️ Durante a instalação, marque a opção **"Add Python to PATH"**.

---

### **2.2 Instalar Bibliotecas Python**
Abra o terminal (ou CMD) e execute:
```bash
pip install pygame pyserial
