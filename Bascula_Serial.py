import serial
import time
import random

# ===== CONFIGURACIÓN SERIAL =====
PUERTO = 'COM2'       # Lado balanza
BAUD_RATE = 9600
PARITY = serial.PARITY_NONE
DATA_BITS = 8
STOP_BITS = serial.STOPBITS_ONE
READ_TIMEOUT = 0.5

# ===== COMPORTAMIENTO TI-500E =====
VARIACION = 0.15
TIEMPO_ESTABLE = 3

def generar_peso():
    return round(random.uniform(5, 50), 2)

def main():
    try:
        ser = serial.Serial(
            port=PUERTO,
            baudrate=BAUD_RATE,
            parity=PARITY,
            bytesize=DATA_BITS,
            stopbits=STOP_BITS,
            timeout=READ_TIMEOUT
        )

        print("🟢 TI-500E SIMULADA (PRINT MANUAL)")
        print(f"Puerto: {PUERTO}")

        peso = generar_peso()

        while True:
            # Espera comando desde PC
            comando = ser.readline().decode("ascii", errors="ignore").strip()

            if comando.upper() == "P":
                # Simula peso estable
                respuesta = f"ST,GS,   {peso:6.2f} kg\r\n"
                ser.write(respuesta.encode("ascii"))
                print(f"📤 PRINT enviado: {respuesta.strip()}")

                # Cambia peso después de imprimir
                time.sleep(TIEMPO_ESTABLE)
                peso = max(0, peso + random.uniform(-VARIACION, VARIACION))
                peso = round(peso, 2)

    except serial.SerialException as e:
        print(f"❌ Error serial: {e}")

if __name__ == "__main__":
    main()