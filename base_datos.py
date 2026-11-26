# base_datos.py
# ÚNICO módulo del proyecto que usa SQL (O-18).
#
# Reglas:
#   - Una sola tabla: reservas.
#   - Solo CREATE TABLE, INSERT, SELECT y UPDATE. Sin DELETE: una reserva cancelada
#     se marca con estado "cancelada" y queda en la tabla (historial).
#   - Siempre consultas con parámetros (?). Nunca se arma el SQL pegando textos:
#     así un apóstrofo (O'Higgins) no rompe la consulta y se evita la inyección SQL.
#
# Cada función abre la conexión, hace su trabajo y la cierra.
# El parámetro "ruta" permite usar otro archivo en las pruebas. Si no se indica (None),
# conectar() usa la ruta de configuracion.py EN ESE MOMENTO. Se lee al llamar a la función
# y no al importar el módulo, para que las pruebas puedan cambiarla de forma segura.

import os
import sqlite3

import configuracion

# Orden de las columnas en los SELECT. Se usa para convertir cada fila en un diccionario.
COLUMNAS = ["id", "nombre", "telefono", "sitio", "noche_llegada", "noches", "personas",
            "estado", "tipo_cliente", "fecha_creacion", "fecha_confirmacion"]


def conectar(ruta):
    """Abre la base de datos (si el archivo no existe, sqlite3 lo crea).

    Si ruta es None, usa la base de configuracion.py.
    Antes crea la carpeta (por ejemplo, datos/) si todavía no existe.
    Devuelve: la conexión.
    """
    if ruta is None:
        ruta = configuracion.RUTA_BASE_DATOS
    carpeta = os.path.dirname(ruta)
    if carpeta != "":
        os.makedirs(carpeta, exist_ok=True)
    return sqlite3.connect(ruta)


def fila_a_diccionario(fila):
    """Convierte una fila (tupla) en un diccionario: (1, 'Ana', ...) -> {'id': 1, 'nombre': 'Ana', ...}."""
    reserva = {}
    for posicion in range(len(COLUMNAS)):
        reserva[COLUMNAS[posicion]] = fila[posicion]
    return reserva


def crear_tabla(ruta=None):
    """Crea la tabla reservas si todavía no existe (IF NOT EXISTS: no borra nada si ya existe)."""
    conexion = conectar(ruta)
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS reservas (
            id                 INTEGER PRIMARY KEY,
            nombre             TEXT,
            telefono           TEXT,
            sitio              INTEGER,
            noche_llegada      INTEGER,
            noches             INTEGER,
            personas           INTEGER,
            estado             TEXT,
            tipo_cliente       INTEGER,
            fecha_creacion     TEXT,
            fecha_confirmacion TEXT
        )
    """)
    conexion.commit()
    conexion.close()


def guardar_reserva(reserva, ruta=None):
    """Inserta una reserva nueva (INSERT).

    Recibe: un diccionario con todas las columnas menos "id" (la base lo asigna sola).
    Devuelve: el id que recibió la reserva.
    """
    conexion = conectar(ruta)
    cursor = conexion.cursor()
    cursor.execute(
        """INSERT INTO reservas (nombre, telefono, sitio, noche_llegada, noches, personas,
                                 estado, tipo_cliente, fecha_creacion, fecha_confirmacion)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (reserva["nombre"], reserva["telefono"], reserva["sitio"], reserva["noche_llegada"],
         reserva["noches"], reserva["personas"], reserva["estado"], reserva["tipo_cliente"],
         reserva["fecha_creacion"], reserva["fecha_confirmacion"]),
    )
    conexion.commit()
    id_nuevo = cursor.lastrowid
    conexion.close()
    return id_nuevo


def listar_reservas(ruta=None):
    """Lee todas las reservas (SELECT), ordenadas por id.

    Devuelve: una lista de diccionarios, una por fila.
    """
    conexion = conectar(ruta)
    cursor = conexion.cursor()
    cursor.execute("""SELECT id, nombre, telefono, sitio, noche_llegada, noches, personas,
                             estado, tipo_cliente, fecha_creacion, fecha_confirmacion
                      FROM reservas ORDER BY id""")
    filas = cursor.fetchall()
    conexion.close()

    lista = []
    for fila in filas:
        lista.append(fila_a_diccionario(fila))
    return lista


def buscar_reserva(id_reserva, ruta=None):
    """Lee una sola reserva por su id.

    Devuelve: un diccionario, o None si no existe.
    """
    conexion = conectar(ruta)
    cursor = conexion.cursor()
    cursor.execute("""SELECT id, nombre, telefono, sitio, noche_llegada, noches, personas,
                             estado, tipo_cliente, fecha_creacion, fecha_confirmacion
                      FROM reservas WHERE id = ?""", (id_reserva,))
    fila = cursor.fetchone()
    conexion.close()

    if fila is None:
        return None
    return fila_a_diccionario(fila)


def actualizar_estado(id_reserva, estado, ruta=None):
    """Cambia solo el estado de una reserva (UPDATE). Se usa para cancelar."""
    conexion = conectar(ruta)
    conexion.execute("UPDATE reservas SET estado = ? WHERE id = ?", (estado, id_reserva))
    conexion.commit()
    conexion.close()


def registrar_confirmacion(id_reserva, tipo_cliente, fecha_confirmacion, ruta=None):
    """Confirma una pendiente (UPDATE): estado, tipo de cliente c y fecha de confirmación (O-01)."""
    conexion = conectar(ruta)
    conexion.execute(
        "UPDATE reservas SET estado = ?, tipo_cliente = ?, fecha_confirmacion = ? WHERE id = ?",
        ("confirmada", tipo_cliente, fecha_confirmacion, id_reserva),
    )
    conexion.commit()
    conexion.close()
