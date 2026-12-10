from colores import mostrar_error

def pedir_texto(mensaje, obligatorio=True, actual=None):
    """Solicita un texto por consola; si hay valor actual, Enter lo conserva."""
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            return actual if texto == "" else texto
        texto = input(f"{mensaje}: ").strip()
        if texto == "" and obligatorio:
            mostrar_error("Este campo no puede estar vacío.")
            continue
        return texto

def pedir_entero(mensaje, actual=None, minimo=0):
    """Solicita un número entero válido mayor o igual al mínimo indicado."""
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: ").strip()
        try:
            numero = int(texto)
            if numero < minimo:
                mostrar_error(f"El número no puede ser menor a {minimo}.")
                continue
            return numero
        except ValueError:
            mostrar_error("Ingresá un número entero válido (ej: 10).")

def pedir_decimal(mensaje, actual=None, minimo=0.0):
    """Solicita un número decimal válido aceptando punto o coma."""
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: ").strip()
        try:
            numero = float(texto.replace(",", "."))
            if numero < minimo:
                mostrar_error(f"El número no puede ser menor a {minimo}.")
                continue
            return numero
        except ValueError:
            mostrar_error("Ingresá un precio válido (ej: 1500.50).")

def confirmar(mensaje):
    """Solicita confirmación por 's' o 'n' y devuelve True o False."""
    while True:
        respuesta = input(f"{mensaje} (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        mostrar_error("Respondé con 's' para sí o 'n' para no.")
