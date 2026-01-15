import serial
import ctypes

try:
    ser = serial.Serial("COM5")  # Cambia por el puerto real

    msg = f"Puerto: {ser.port}\nBaudRate: {ser.baudrate}\nParity: {ser.parity}\nDataBits: {ser.bytesize}\nStopBits: {ser.stopbits}\nTimeout: {ser.timeout}"
    ctypes.windll.user32.MessageBoxW(0, msg, "Configuración Serial", 1)

    ser.close()

except serial.SerialException:
    ctypes.windll.user32.MessageBoxW(0, "No se pudo abrir el puerto.\nVerifica que esté conectado.", "Error", 0)
