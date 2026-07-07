import serial
import time
import random

# ===== CONFIGURACIÓN SERIAL =====
PUERTO = 'COM2'
BAUD_RATE = 9600
PARITY = serial.PARITY_NONE
DATA_BITS = 8
STOP_BITS = serial.STOPBITS_ONE

# ===== CONFIGURACIÓN SIMULACIÓN =====
VARIACION = 0.10
INTERVALO = 0.3
PROB_INESTABLE = 0.2

def generar_peso():
    return round(random.uniform(5, 50), 2)

def main():

    # Preguntar si desea un peso fijo
    entrada = input("Peso fijo (Enter = modo aleatorio): ").strip()

    if entrada == "":
        peso_fijo = None
    else:
        try:
            peso_fijo = float(entrada)
        except ValueError:
            print("Peso inválido, se usará modo aleatorio.")
            peso_fijo = None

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

            # Solo variar el peso si NO es fijo
            if peso_fijo is None:
                peso += random.uniform(-VARIACION, VARIACION)
                peso = round(max(0, peso), 2)
                peso_actual = peso
            else:
                peso_actual = peso_fijo

            # El estado sigue siendo aleatorio
            estado = "US" if random.random() < PROB_INESTABLE else "ST"

            respuesta = f"{estado},GS,   {peso_actual:6.2f} kg\r\n"

            ser.write(respuesta.encode("ascii"))
            print(f"📤 Enviado: {respuesta.strip()}")

            time.sleep(INTERVALO)

    except serial.SerialException as e:
        print(f"❌ Error serial: {e}")

if __name__ == "__main__":
    main()