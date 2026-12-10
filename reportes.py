from colorama import Fore, Style
from base_datos import ejecutar_consulta
from colores import mostrar_titulo, mostrar_aviso
from validaciones import pedir_entero
from productos import mostrar_tabla
from registro_log import registrar_log

def reporte_stock_bajo():
    """Muestra los productos cuya cantidad sea menor o igual al límite indicado."""
    mostrar_titulo("REPORTE DE STOCK BAJO")
    limite = pedir_entero("Mostrar productos con stock menor o igual a", minimo=0)
    productos = ejecutar_consulta(
        "SELECT * FROM productos WHERE cantidad <= ? ORDER BY cantidad ASC, id ASC",
        (limite,),
        traer_datos=True,
    )
    if not productos:
        mostrar_aviso(f"No hay productos con stock menor o igual a {limite}.")
    else:
        mostrar_tabla(productos)
    registrar_log("INFO", f"Reporte de stock bajo ejecutado (límite <= {limite}).")

def resumen_inventario():
    """Muestra estadísticas generales: productos distintos, unidades y valor total."""
    mostrar_titulo("RESUMEN DEL INVENTARIO")
    datos = ejecutar_consulta(
        """
        SELECT COUNT(*), COALESCE(SUM(cantidad), 0), COALESCE(SUM(cantidad * precio), 0)
        FROM productos
        """,
        traer_datos=True,
    )
    total_productos, total_unidades, valor_total = datos[0]
    print(Fore.WHITE + Style.BRIGHT + f"• Productos distintos registrados: {total_productos}")
    print(Fore.WHITE + Style.BRIGHT + f"• Unidades totales en stock: {total_unidades}")
    print(Fore.GREEN + Style.BRIGHT + f"• Valor total del inventario: ${valor_total:,.2f}")
    registrar_log("INFO", "Se consultó el resumen general del inventario.")
