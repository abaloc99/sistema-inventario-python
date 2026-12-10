from colorama import Fore, Style
from base_datos import ejecutar_consulta
from colores import mostrar_exito, mostrar_error, mostrar_aviso, mostrar_titulo
from validaciones import pedir_texto, pedir_entero, pedir_decimal, confirmar
from registro_log import registrar_log

def mostrar_tabla(productos):
    """Muestra una lista de productos formateada en tabla con colores por stock."""
    if not productos:
        mostrar_aviso("No hay productos para mostrar.")
        return

    encabezado = f"{'ID':<5}{'NOMBRE':<22}{'CANT.':<8}{'PRECIO':<12}{'CATEGORÍA':<16}DESCRIPCIÓN"
    print(Fore.CYAN + Style.BRIGHT + encabezado)
    print(Fore.CYAN + "-" * 85)

    for producto in productos:
        id_, nombre, descripcion, cantidad, precio, categoria = producto
        if cantidad == 0:
            color_fila = Fore.RED
        elif cantidad <= 5:
            color_fila = Fore.YELLOW
        else:
            color_fila = Fore.WHITE

        print(
            color_fila
            + f"{id_:<5}{nombre[:20]:<22}{cantidad:<8}"
            + f"${precio:<11.2f}{(categoria or '')[:14]:<16}{descripcion or ''}"
        )

    print(Fore.CYAN + "-" * 85)
    print(f"Total: {len(productos)} producto(s)")

def obtener_producto_por_id(id_producto):
    """Busca un producto por su ID y devuelve la tupla o None si no existe."""
    resultado = ejecutar_consulta(
        "SELECT * FROM productos WHERE id = ?", (id_producto,), traer_datos=True
    )
    return resultado[0] if resultado else None

def registrar_producto():
    """Solicita los datos de un nuevo producto y lo guarda en la base."""
    mostrar_titulo("REGISTRAR PRODUCTO")
    nombre = pedir_texto("Nombre")
    descripcion = pedir_texto("Descripción (opcional)", obligatorio=False)
    cantidad = pedir_entero("Cantidad", minimo=0)
    precio = pedir_decimal("Precio", minimo=0.0)
    categoria = pedir_texto("Categoría (opcional)", obligatorio=False)

    sql = """
    INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
    VALUES (?, ?, ?, ?, ?)
    """
    filas = ejecutar_consulta(sql, (nombre, descripcion, cantidad, precio, categoria))
    if filas > 0:
        mostrar_exito(f"Producto '{nombre}' registrado correctamente.")
        registrar_log("INFO", f"Producto registrado: {nombre} (cant: {cantidad}, precio: {precio})")

def ver_productos():
    """Lista todos los productos ordenados por ID."""
    mostrar_titulo("LISTADO DE PRODUCTOS")
    productos = ejecutar_consulta("SELECT * FROM productos ORDER BY id", traer_datos=True)
    mostrar_tabla(productos)
    registrar_log("INFO", "Se consultó el listado de productos.")

def buscar_producto():
    """Permite buscar productos por ID, nombre o categoría."""
    mostrar_titulo("BUSCAR PRODUCTO")
    print("1. Buscar por ID")
    print("2. Buscar por nombre")
    print("3. Buscar por categoría")
    criterio = input("Elegí una opción (1-3): ").strip()

    if criterio == "1":
        id_producto = pedir_entero("ID del producto", minimo=1)
        producto = obtener_producto_por_id(id_producto)
        mostrar_tabla([producto] if producto else [])
        registrar_log("INFO", f"Búsqueda por ID: {id_producto}")
    elif criterio == "2":
        termino = pedir_texto("Nombre o parte del nombre").lower()
        productos = ejecutar_consulta(
            "SELECT * FROM productos WHERE LOWER(nombre) LIKE ? ORDER BY id",
            (f"%{termino}%",),
            traer_datos=True,
        )
        mostrar_tabla(productos)
        registrar_log("INFO", f"Búsqueda por nombre: '{termino}'")
    elif criterio == "3":
        termino = pedir_texto("Categoría").lower()
        productos = ejecutar_consulta(
            "SELECT * FROM productos WHERE LOWER(categoria) LIKE ? ORDER BY id",
            (f"%{termino}%",),
            traer_datos=True,
        )
        mostrar_tabla(productos)
        registrar_log("INFO", f"Búsqueda por categoría: '{termino}'")
    else:
        mostrar_error("Opción de búsqueda inválida.")

def actualizar_producto():
    """Modifica los datos de un producto existente identificado por su ID."""
    mostrar_titulo("ACTUALIZAR PRODUCTO")
    id_producto = pedir_entero("ID del producto a actualizar", minimo=1)
    producto = obtener_producto_por_id(id_producto)
    if producto is None:
        mostrar_error(f"No existe un producto con ID {id_producto}.")
        return

    _, nombre, descripcion, cantidad, precio, categoria = producto
    mostrar_aviso("Presioná Enter para mantener el valor actual.")

    nuevo_nombre = pedir_texto("Nombre", actual=nombre)
    nueva_descripcion = pedir_texto("Descripción", obligatorio=False, actual=descripcion or "")
    nueva_cantidad = pedir_entero("Cantidad", actual=cantidad, minimo=0)
    nuevo_precio = pedir_decimal("Precio", actual=precio, minimo=0.0)
    nueva_categoria = pedir_texto("Categoría", obligatorio=False, actual=categoria or "")

    sql = """
    UPDATE productos
    SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
    WHERE id = ?
    """
    filas = ejecutar_consulta(
        sql,
        (nuevo_nombre, nueva_descripcion, nueva_cantidad, nuevo_precio, nueva_categoria, id_producto),
    )
    if filas > 0:
        mostrar_exito("Producto actualizado correctamente.")
        registrar_log("INFO", f"Producto actualizado: ID {id_producto} ({nuevo_nombre})")

def eliminar_producto():
    """Elimina un producto de la base previa confirmación del usuario."""
    mostrar_titulo("ELIMINAR PRODUCTO")
    id_producto = pedir_entero("ID del producto a eliminar", minimo=1)
    producto = obtener_producto_por_id(id_producto)
    if producto is None:
        mostrar_error(f"No existe un producto con ID {id_producto}.")
        return

    mostrar_tabla([producto])
    if not confirmar("¿Seguro que querés eliminarlo?"):
        mostrar_aviso("Eliminación cancelada.")
        return

    filas = ejecutar_consulta("DELETE FROM productos WHERE id = ?", (id_producto,))
    if filas > 0:
        mostrar_exito("Producto eliminado correctamente.")
        registrar_log("WARNING", f"Producto eliminado: ID {id_producto} ({producto[1]})")

