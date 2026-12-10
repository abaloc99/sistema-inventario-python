# Sistema de Gestión de Inventario - Python & SQLite

Aplicación de consola desarrollada en Python para el **Trabajo Final Integrador** del curso **Python Inicial (Talento Tech)**. Permite administrar un inventario de productos con persistencia en base de datos SQLite, validaciones de entrada, registro de eventos y reportes.

## Funcionalidades

1. **Registrar producto:** Alta de productos con nombre, descripción (opcional), cantidad, precio y categoría (opcional).
2. **Ver productos:** Listado completo en tabla con código de colores según nivel de stock (rojo sin stock, amarillo stock bajo, blanco normal).
3. **Buscar producto:** Búsqueda por ID, nombre o categoría.
4. **Actualizar producto:** Edición de cualquier campo conservando los valores actuales al presionar Enter.
5. **Eliminar producto:** Baja de productos por ID con confirmación previa (s/n).
6. **Reporte de stock bajo:** Listado de productos con cantidad menor o igual a un límite definido por el usuario.
7. **Resumen del inventario:** Estadísticas generales (productos distintos, unidades totales y valor total del inventario).

## Estructura del proyecto

- main.py: Menú principal y punto de entrada de la aplicación.
- base_datos.py: Conexión a SQLite, creación de la tabla productos y consultas parametrizadas con manejo de errores (try-except y rollback).
- productos.py: Lógica del CRUD y buscador.
- reportes.py: Reporte de bajo stock y resumen general.
- validaciones.py: Validación de textos, enteros, decimales y confirmaciones.
- colores.py: Mensajes en consola con colorama.
- registro_log.py: Registro de eventos y errores en logs/inventario.log.
- config.py: Configuración de rutas.
- requirements.txt: Dependencias del proyecto.
- .gitignore: Exclusión de base de datos local, logs y archivos temporales.

## Requisitos e instalación

1. Tener instalado Python 3.10 o superior.
2. Instalar la dependencia requerida: pip install -r requirements.txt
3. Ejecutar la aplicación: python main.py
