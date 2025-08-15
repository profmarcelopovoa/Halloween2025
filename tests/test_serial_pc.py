
import sys, time
import serial, serial.tools.list_ports

# Descobrir portas
ports = list(serial.tools.list_ports.comports())
print("Portas seriais detectadas:")
for p in ports:
    print(f" - {p.device} ({p.description})")

# >>> Ajuste manualmente a PORTA abaixo antes de rodar! <<<
PORTA = None
if sys.platform.startswith("win"):
    PORTA = "COM3"     # ajuste para COM correto
elif sys.platform == "darwin":
    PORTA = "/dev/tty.usbserial-0001"  # ajuste
else:
    PORTA = "/dev/ttyUSB0"  # ou /dev/ttyACM0 dependendo do conversor

BAUD = 115200

print(f"Conectando em {PORTA} @ {BAUD} ...")
with serial.Serial(PORTA, BAUD, timeout=2) as ser:
    time.sleep(1.0)  # tempo para resetar a porta
    ser.reset_input_buffer()
    ser.reset_output_buffer()

    ser.write(b"PING\n")
    ser.flush()

    resp = ser.readline().decode(errors="ignore").strip()
    print("Resposta:", resp or "<vazio>")
