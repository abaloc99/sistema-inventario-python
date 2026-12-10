from colorama import Fore, Style
from base_datos import crear_tabla
from colores import mostrar_error
from registro_log import registrar_log
from productos import (
    registrar_producto,
    ver_productos,
    buscar_producto,
    actualizar_producto,
    eliminar_producto,
)
from reportes import reporte_stock_bajo, resumen_inventario

def mostrar_menu():
    """Muestra el menú principal del sistema de inventario."""
    print()
    print(Fore.MAGENTA + Style.BRIGHT + "╔════════════════════════════════════╗")
    print(Fore.MAGENTA + Style.BRIGHT + "║       SISTEMA DE INVENTARIO        ║")
    print(Fore.MAGENTA + Style.BRIGHT + "╚════════════════════════════════════╝")
    print("1. Registrar producto")
    print("2. Ver productos")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Reporte de stock bajo")
    print("7. Resumen del inventario")
    print("0. Salir")

def main():
    """Función principal que inicia la base de datos y controla el menú."""
    crear_tabla()
    acciones = {
        "1": registrar_producto,
        "2": ver_productos,
        "3": buscar_producto,
        "4": actualizar_producto,
        "5": eliminar_producto,
        "6": reporte_stock_bajo,
        "7": resumen_inventario,
    }

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()
        if opcion == "0":
            registrar_log("INFO", "Programa finalizado por el usuario.")
            print(Fore.CYAN + "¡Hasta luego!")
            break
        elif opcion in acciones:
            acciones[opcion]()
        else:
            mostrar_error("Opción inválida. Probá de nuevo.")

if __name__ == "__main__":
    main()
