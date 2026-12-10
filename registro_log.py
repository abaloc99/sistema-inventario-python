import os
from datetime import datetime
from config import CARPETA_LOGS, RUTA_LOG

os.makedirs(CARPETA_LOGS, exist_ok=True)

def registrar_log(nivel, mensaje):
    """Registra un evento con fecha y hora en el archivo .log."""
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"{fecha_hora} | {nivel} | {mensaje}\n"
    with open(RUTA_LOG, "a", encoding="utf-8") as archivo:
        archivo.write(linea)
