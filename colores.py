from colorama import Fore, Style, init

init(autoreset=True)

def mostrar_exito(texto):
    """Muestra un mensaje de confirmación en verde."""
    print(Fore.GREEN + f"✔ {texto}")

def mostrar_error(texto):
    """Muestra un mensaje de error en rojo."""
    print(Fore.RED + f"✘ {texto}")

def mostrar_aviso(texto):
    """Muestra una advertencia en amarillo."""
    print(Fore.YELLOW + f"! {texto}")

def mostrar_titulo(texto):
    """Muestra un encabezado destacado en cian."""
    print()
    print(Fore.CYAN + Style.BRIGHT + f"=== {texto} ===")
