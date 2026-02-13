import serial
import time
import random

# ===== CONFIGURACIÓN SERIAL =====
PUERTO = 'COM2'       # Puerto virtual
BAUD_RATE = 9600
PARITY = serial.PARITY_NONE
DATA_BITS = 8
STOP_BITS = serial.STOPBITS_ONE

# ===== CONFIGURACIÓN SIMULACIÓN =====
VARIACION = 0.10        # Variación del peso
INTERVALO = 0.3         # Envío cada 300 ms
PROB_INESTABLE = 0.2    # 20% del tiempo peso inestable

def generar_peso():
    return round(random.uniform(5, 50), 2)

def main():
    try:
        ser = serial.Serial(
            port=PUERTO,
            baudrate=BAUD_RATE,
            parity=PARITY,
            bytesize=DATA_BITS,
            stopbits=STOP_BITS
        )

        print("🟢 ZM405-SD3 SIMULADA (ENVÍO CONTINUO)")
        print(f"Puerto: {PUERTO}")

        peso = generar_peso()

        while True:
            # Simular variación ligera
            peso += random.uniform(-VARIACION, VARIACION)
            peso = round(max(0, peso), 2)

            # Simular estado estable / inestable
            estado = "US" if random.random() < PROB_INESTABLE else "ST"

            # Formato típico de báscula
            respuesta = f"{estado},GS,   {peso:6.2f} kg\r\n"

            ser.write(respuesta.encode("ascii"))
            print(f"📤 Enviado: {respuesta.strip()}")

            time.sleep(INTERVALO)

    except serial.SerialException as e:
        print(f"❌ Error serial: {e}")

if __name__ == "__main__":
    main()