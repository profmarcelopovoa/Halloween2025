
import sys, time, random
import serial, serial.tools.list_ports

def escolher_porta_default():
    ports = list(serial.tools.list_ports.comports())
    for p in ports:
        if ("USB" in p.description) or ("uart" in p.description.lower()) or ("CP210" in p.description) or ("CH340" in p.description):
            return p.device
    # fallback
    if sys.platform.startswith("win"):
        return "COM3"
    elif sys.platform == "darwin":
        return "/dev/tty.usbserial-0001"
    else:
        return "/dev/ttyUSB0"

PORTA = escolher_porta_default()
BAUD = 115200

print(f"Conectando em {PORTA} @ {BAUD} ...")
with serial.Serial(PORTA, BAUD, timeout=2) as ser:
    time.sleep(1.0)
    ser.reset_input_buffer()
    ser.reset_output_buffer()

    alvo = random.randint(0, 5)
    cmd = f"ALVO:{alvo}\n".encode()
    print(">>", cmd.decode().strip())
    ser.write(cmd)
    ser.flush()
    resp = ser.readline().decode(errors="ignore").strip()
    print("<<", resp or "<vazio>")

    # Simula envio do gesto (mesmo numero para testar OK)
    cmd = f"GESTO:{alvo}\n".encode()
    print(">>", cmd.decode().strip())
    ser.write(cmd)
    ser.flush()
    resp = ser.readline().decode(errors="ignore").strip()
    print("<<", resp or "<vazio>")

    # Testa ERRO
    errado = (alvo + 1) % 6
    cmd = f"GESTO:{errado}\n".encode()
    print(">>", cmd.decode().strip())
    ser.write(cmd)
    ser.flush()
    resp = ser.readline().decode(errors="ignore").strip()
    print("<<", resp or "<vazio>")

    # Liga/Desliga LED para feedback físico (opcional)
    for v in (1, 0):
        cmd = f"LED:{v}\n".encode()
        print(">>", cmd.decode().strip())
        ser.write(cmd)
        ser.flush()
        resp = ser.readline().decode(errors="ignore").strip()
        print("<<", resp or "<vazio>")
