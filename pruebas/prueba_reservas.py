# pruebas/prueba_reservas.py
# Pruebas de la Fase 4: base de datos, reservas, estados, clientes y persistencia.
# Ejecutar desde la carpeta del proyecto:   python -m pruebas.prueba_reservas
#
# Usan una base de datos APARTE (datos/prueba_asiscamp.db), que se borra y se crea de nuevo
# en cada prueba. La base real (datos/asiscamp.db) no se toca.

import os
from datetime import date

import numpy as np

import base_datos
import clientes
import configuracion
import datos_simulados
import indicadores
import reservas

RUTA_PRUEBA = "datos/prueba_asiscamp.db"


def base_nueva():
    """Deja una base de prueba vacía: borra el ARCHIVO (no se usa DELETE de SQL) y crea la tabla."""
    if os.path.exists(RUTA_PRUEBA):
        os.remove(RUTA_PRUEBA)
    base_datos.crear_tabla(RUTA_PRUEBA)


def crear(nombre, telefono, sitio, llegada, noches, estado):
    """Atajo para las pruebas: crea una reserva de 2 personas en la base de prueba."""
    return reservas.crear_reserva(nombre, telefono, sitio, llegada, noches, 2, estado, RUTA_PRUEBA)


def verificar_propiedades(M, P, R):
    assert np.all(R <= M), "Hay una celda con r_ij = 1 y m_ij = 0"
    assert np.all(M + P <= 1), "Hay una celda confirmada y pendiente a la vez"


# ---------------------------------------------------------------------------
# Fechas, teléfono y validaciones
# ---------------------------------------------------------------------------
def prueba_fecha_a_noche():
    assert reservas.fecha_a_noche(date(2027, 1, 1)) == 1            # noche 1 = fecha de inicio
    assert reservas.fecha_a_noche(date(2027, 1, 5)) == 5
    assert reservas.noche_a_fecha(31) == date(2027, 1, 31)
    assert reservas.fecha_salida(date(2027, 1, 2), 3) == date(2027, 1, 5)
    print("OK  fecha <-> número de noche y fecha de salida")


def prueba_configuracion():
    assert configuracion.CANTIDAD_SITIOS == 10
    assert len(configuracion.TARIFAS) == configuracion.CANTIDAD_SITIOS        # t tiene s valores
    assert len(configuracion.FACTORES) == configuracion.CANTIDAD_NOCHES       # f tiene n valores
    assert configuracion.FACTORES[0] == 1.5      # 1 ene 2027 es viernes
    assert configuracion.FACTORES[2] == 1        # 3 ene 2027 es domingo
    print("OK  configuración: t con s valores, f con n valores")


def prueba_telefono():
    assert clientes.normalizar_telefono("912345678") == "+56912345678"
    assert clientes.normalizar_telefono("9 1234 5678") == "+56912345678"
    assert clientes.normalizar_telefono("9-1234-5678") == "+56912345678"
    assert clientes.normalizar_telefono("9123") is None
    assert clientes.normalizar_telefono("") is None
    print("OK  teléfono: obligatorio, 9 dígitos, guardado como +56XXXXXXXXX (O-21)")


def prueba_validaciones():
    base_nueva()
    casos = [
        ("",    "912345678", 1,  date(2027, 1, 5),   2, "confirmada", "nombre"),
        ("Ana", "123",       1,  date(2027, 1, 5),   2, "confirmada", "teléfono"),
        ("Ana", "912345678", 11, date(2027, 1, 5),   2, "confirmada", "unidad"),
        ("Ana", "912345678", 1,  date(2027, 1, 5),   0, "confirmada", "noches"),
        ("Ana", "912345678", 1,  date(2026, 12, 31), 2, "confirmada", "dentro de la temporada"),
        ("Ana", "912345678", 1,  date(2027, 2, 1),   2, "confirmada", "dentro de la temporada"),
        ("Ana", "912345678", 1,  date(2027, 1, 30),  3, "confirmada", "termina después"),   # a+k−1 = 32 > 31
        ("Ana", "912345678", 1,  date(2027, 1, 5),   2, "cancelada",  "estado"),
    ]
    for nombre, telefono, sitio, llegada, noches, estado, texto_esperado in casos:
        exito, mensajes, id_reserva = crear(nombre, telefono, sitio, llegada, noches, estado)
        assert exito == False and id_reserva is None
        assert texto_esperado in mensajes[0], mensajes
    assert len(base_datos.listar_reservas(RUTA_PRUEBA)) == 0        # no se guardó nada

    # Caso límite válido: termina justo la última noche (a + k − 1 = 31).
    exito, mensajes, id_reserva = crear("Ana", "912345678", 1, date(2027, 1, 30), 2, "confirmada")
    assert exito
    print("OK  validaciones: datos inválidos y fuera de temporada se rechazan sin guardar")


# ---------------------------------------------------------------------------
# Registro y disponibilidad
# ---------------------------------------------------------------------------
def prueba_reserva_valida_y_conflicto():
    base_nueva()
    exito, mensajes, id_1 = crear("Ana Pérez", "912345678", 2, date(2027, 1, 10), 3, "confirmada")
    assert exito and id_1 == 1

    guardada = base_datos.buscar_reserva(id_1, RUTA_PRUEBA)
    assert guardada["noche_llegada"] == 10 and guardada["noches"] == 3
    assert guardada["telefono"] == "+56912345678"
    assert guardada["tipo_cliente"] == 0 and guardada["fecha_confirmacion"] is not None

    # Mismo sitio, noches {12, 13}: choca en la noche 12.
    exito, mensajes, id_2 = crear("Luis Soto", "987654321", 2, date(2027, 1, 12), 2, "pendiente")
    assert exito == False and id_2 is None
    assert "noche 12" in mensajes[0] and "S-02" in mensajes[0]

    # Noches {13, 14}: no hay conflicto.
    exito, mensajes, id_2 = crear("Luis Soto", "987654321", 2, date(2027, 1, 13), 2, "pendiente")
    assert exito
    print("OK  reserva válida se guarda; conflicto informa la noche y no se guarda")


def prueba_pendiente_bloquea_y_tipo_null():
    base_nueva()
    exito, mensajes, id_1 = crear("Ana", "912345678", 1, date(2027, 1, 5), 2, "pendiente")
    assert base_datos.buscar_reserva(id_1, RUTA_PRUEBA)["tipo_cliente"] is None   # NULL mientras está pendiente
    exito, mensajes, id_2 = crear("Luis", "987654321", 1, date(2027, 1, 6), 1, "confirmada")
    assert exito == False and "noche 6" in mensajes[0]
    print("OK  una pendiente bloquea el sitio y su tipo_cliente queda NULL")


def prueba_apostrofo_en_nombre():
    # Con consultas con parámetros (?), un apóstrofo no rompe el SQL.
    base_nueva()
    exito, mensajes, id_1 = crear("Bernardo O'Higgins", "912345678", 1, date(2027, 1, 5), 1, "confirmada")
    assert exito
    assert base_datos.buscar_reserva(id_1, RUTA_PRUEBA)["nombre"] == "Bernardo O'Higgins"
    print("OK  nombre con apóstrofo se guarda bien (consultas con ?)")


# ---------------------------------------------------------------------------
# Estados: confirmar y cancelar
# ---------------------------------------------------------------------------
def prueba_confirmar_y_cancelar():
    base_nueva()
    exito, mensajes, id_1 = crear("Ana", "912345678", 1, date(2027, 1, 5), 2, "pendiente")

    exito, mensajes = reservas.confirmar_reserva(id_1, RUTA_PRUEBA)
    assert exito
    reserva = base_datos.buscar_reserva(id_1, RUTA_PRUEBA)
    assert reserva["estado"] == "confirmada" and reserva["tipo_cliente"] == 0
    assert reserva["fecha_confirmacion"] is not None

    # Confirmar otra vez: ya no está pendiente -> se rechaza.
    exito, mensajes = reservas.confirmar_reserva(id_1, RUTA_PRUEBA)
    assert exito == False and "confirmada" in mensajes[0]

    exito, mensajes = reservas.cancelar_reserva(id_1, RUTA_PRUEBA)
    assert exito
    assert base_datos.buscar_reserva(id_1, RUTA_PRUEBA)["estado"] == "cancelada"
    assert len(base_datos.listar_reservas(RUTA_PRUEBA)) == 1        # sigue en la tabla (sin DELETE)

    # Una cancelada no cambia de estado otra vez.
    exito, mensajes = reservas.cancelar_reserva(id_1, RUTA_PRUEBA)
    assert exito == False
    exito, mensajes = reservas.confirmar_reserva(id_1, RUTA_PRUEBA)
    assert exito == False

    # Las noches quedaron libres.
    exito, mensajes, id_2 = crear("Luis", "987654321", 1, date(2027, 1, 5), 2, "confirmada")
    assert exito
    exito, mensajes = reservas.confirmar_reserva(999, RUTA_PRUEBA)
    assert exito == False and "No existe" in mensajes[0]
    print("OK  pendiente -> confirmada -> cancelada; una cancelada no cambia más")


def prueba_confirmar_pendiente_que_ya_no_es_valida():
    # Simula un choque que la app no permitiría (por ejemplo, un dato cargado a mano):
    # se guarda DIRECTO en la tabla una confirmada en las mismas noches de una pendiente.
    base_nueva()
    exito, mensajes, id_pendiente = crear("Ana", "912345678", 3, date(2027, 1, 5), 3, "pendiente")
    base_datos.guardar_reserva({
        "nombre": "Luis", "telefono": "+56987654321", "sitio": 3, "noche_llegada": 6, "noches": 1,
        "personas": 2, "estado": "confirmada", "tipo_cliente": 0,
        "fecha_creacion": "2027-01-01 10:00", "fecha_confirmacion": "2027-01-01 10:00",
    }, RUTA_PRUEBA)
    antes = base_datos.listar_reservas(RUTA_PRUEBA)

    exito, mensajes = reservas.confirmar_reserva(id_pendiente, RUTA_PRUEBA)
    assert exito == False and "noche 6" in mensajes[0]
    assert base_datos.listar_reservas(RUTA_PRUEBA) == antes          # la tabla no cambió
    print("OK  confirmar una pendiente que choca se rechaza sin modificar nada")


# ---------------------------------------------------------------------------
# Clientes nuevos y recurrentes (O-01)
# ---------------------------------------------------------------------------
def prueba_clasificacion_recurrente():
    base_nueva()
    exito, mensajes, id_1 = crear("Ana", "912345678", 1, date(2027, 1, 2), 2, "confirmada")
    exito, mensajes, id_2 = crear("Ana", "9 1234 5678", 2, date(2027, 1, 10), 2, "confirmada")
    assert base_datos.buscar_reserva(id_1, RUTA_PRUEBA)["tipo_cliente"] == 0     # primera: nueva
    assert base_datos.buscar_reserva(id_2, RUTA_PRUEBA)["tipo_cliente"] == 1     # mismo teléfono: recurrente

    # Una pendiente o cancelada NO cuenta como historial.
    exito, mensajes, id_3 = crear("Luis", "987654321", 3, date(2027, 1, 2), 2, "pendiente")
    exito, mensajes, id_4 = crear("Luis", "987654321", 4, date(2027, 1, 2), 2, "confirmada")
    assert base_datos.buscar_reserva(id_4, RUTA_PRUEBA)["tipo_cliente"] == 0
    print("OK  recurrente = ya existe otra confirmada con el mismo teléfono")


def prueba_pendiente_antigua_confirmada_despues():
    # Ejemplo de la O-01: A (pendiente) se crea antes que B (confirmada); al confirmar A, es recurrente.
    base_nueva()
    exito, mensajes, id_A = crear("Ana", "912345678", 1, date(2027, 1, 2), 2, "pendiente")
    exito, mensajes, id_B = crear("Ana", "912345678", 2, date(2027, 1, 10), 2, "confirmada")
    assert base_datos.buscar_reserva(id_B, RUTA_PRUEBA)["tipo_cliente"] == 0     # B: nuevo

    exito, mensajes = reservas.confirmar_reserva(id_A, RUTA_PRUEBA)
    assert exito and "recurrente" in mensajes[0]
    assert base_datos.buscar_reserva(id_A, RUTA_PRUEBA)["tipo_cliente"] == 1     # A: recurrente
    print("OK  caso O-01: pendiente creada antes, confirmada después de otra -> recurrente")


def prueba_lista_de_clientes():
    base_nueva()
    crear("Ana", "912345678", 1, date(2027, 1, 2), 2, "confirmada")
    crear("Ana Pérez", "912345678", 2, date(2027, 1, 10), 2, "confirmada")
    crear("Luis", "987654321", 3, date(2027, 1, 2), 2, "pendiente")
    lista = base_datos.listar_reservas(RUTA_PRUEBA)

    lista_clientes = clientes.listar_clientes(lista)
    assert len(lista_clientes) == 2
    ana = lista_clientes[0]
    assert ana["telefono"] == "+56912345678" and ana["reservas"] == 2
    assert ana["nombre"] == "Ana Pérez" and ana["clasificacion"] == "Recurrente"
    assert lista_clientes[1]["clasificacion"] == "Sin reservas confirmadas"
    assert len(clientes.historial_cliente("+56912345678", lista)) == 2
    print("OK  lista de clientes agrupada por teléfono con su historial y clasificación")


# ---------------------------------------------------------------------------
# Matrices desde la tabla y persistencia
# ---------------------------------------------------------------------------
def prueba_reconstruccion_coincide_con_la_tabla():
    base_nueva()
    exito, mensajes, id_1 = crear("Ana", "912345678", 1, date(2027, 1, 1), 2, "confirmada")
    exito, mensajes, id_2 = crear("Ana", "912345678", 2, date(2027, 1, 3), 1, "confirmada")
    exito, mensajes, id_3 = crear("Luis", "987654321", 3, date(2027, 1, 2), 3, "pendiente")
    exito, mensajes, id_4 = crear("Eva", "955555555", 4, date(2027, 1, 1), 1, "confirmada")
    reservas.cancelar_reserva(id_4, RUTA_PRUEBA)

    # "Cerrar y abrir la app": se vuelve a leer todo desde el archivo.
    lista, M, P, R = reservas.cargar_matrices(RUTA_PRUEBA)
    assert len(lista) == 4

    assert M[0, 0] == 1 and M[0, 1] == 1      # S-01, noches 1 y 2
    assert M[1, 2] == 1 and R[1, 2] == 1      # S-02, noche 3, cliente recurrente
    assert R[0, 0] == 0                       # primera reserva de Ana: nueva
    assert P[2, 1] == 1 and P[2, 3] == 1 and M[2].sum() == 0   # S-03 pendiente, no en M
    assert M[3].sum() == 0 and P[3].sum() == 0                 # S-04 cancelada: nada marcado
    assert M.sum() == 3 and P.sum() == 3 and R.sum() == 1
    verificar_propiedades(M, P, R)
    print("OK  M, P y R reconstruidas desde SQLite coinciden con la tabla")


def prueba_transiciones_igual_a_reconstruir():
    # Aplicar las transiciones paso a paso debe dar lo mismo que reconstruir desde la tabla.
    base_nueva()
    s = configuracion.CANTIDAD_SITIOS
    n = configuracion.CANTIDAD_NOCHES
    M, P, R = reservas.reconstruir_matrices([], s, n)

    exito, mensajes, id_1 = crear("Ana", "912345678", 1, date(2027, 1, 1), 3, "pendiente")
    reservas.actualizar_matrices(M, P, R, base_datos.buscar_reserva(id_1, RUTA_PRUEBA), "nueva", "pendiente")
    reservas.confirmar_reserva(id_1, RUTA_PRUEBA)
    reservas.actualizar_matrices(M, P, R, base_datos.buscar_reserva(id_1, RUTA_PRUEBA), "pendiente", "confirmada")
    exito, mensajes, id_2 = crear("Ana", "912345678", 2, date(2027, 1, 5), 2, "confirmada")
    reservas.actualizar_matrices(M, P, R, base_datos.buscar_reserva(id_2, RUTA_PRUEBA), "nueva", "confirmada")
    reservas.cancelar_reserva(id_1, RUTA_PRUEBA)
    reservas.actualizar_matrices(M, P, R, base_datos.buscar_reserva(id_1, RUTA_PRUEBA), "confirmada", "cancelada")

    lista, M2, P2, R2 = reservas.cargar_matrices(RUTA_PRUEBA)
    assert np.array_equal(M, M2) and np.array_equal(P, P2) and np.array_equal(R, R2)
    print("OK  transiciones paso a paso = matrices reconstruidas desde la tabla")


def prueba_datos_simulados():
    if os.path.exists(RUTA_PRUEBA):
        os.remove(RUTA_PRUEBA)
    assert datos_simulados.cargar_datos_simulados(RUTA_PRUEBA) == 17
    assert datos_simulados.cargar_datos_simulados(RUTA_PRUEBA) == 0     # base no vacía: no carga de nuevo

    lista, M, P, R = reservas.cargar_matrices(RUTA_PRUEBA)
    conteo = {"confirmada": 0, "pendiente": 0, "cancelada": 0}
    for reserva in lista:
        conteo[reserva["estado"]] = conteo[reserva["estado"]] + 1
    # Al cargar: 12 confirmadas y 5 pendientes. Luego: 1 pendiente y 1 confirmada se cancelan,
    # y 1 pendiente se confirma -> 12 confirmadas, 3 pendientes y 2 canceladas.
    assert conteo == {"confirmada": 12, "pendiente": 3, "cancelada": 2}
    verificar_propiedades(M, P, R)

    # Lucas Araya: A (pendiente, creada antes) quedó recurrente al confirmarse después de B.
    lucas = clientes.historial_cliente("+56912345612", lista)
    assert lucas[0]["estado"] == "confirmada" and lucas[0]["tipo_cliente"] == 1
    assert lucas[1]["tipo_cliente"] == 0

    # Hay noches sin ocupación (por ejemplo, la 20): p(j) = «Sin datos».
    p = indicadores.proporcion_recurrentes(M, R)
    assert p[19] is None

    # El ingreso se puede calcular con t y f de la configuración.
    I = indicadores.ingreso_estimado(np.array(configuracion.TARIFAS), M, np.array(configuracion.FACTORES))
    assert I > 0
    print("OK  datos simulados: 17 reservas, todos los estados, caso O-01 y noche «Sin datos»")


prueba_fecha_a_noche()
prueba_configuracion()
prueba_telefono()
prueba_validaciones()
prueba_reserva_valida_y_conflicto()
prueba_pendiente_bloquea_y_tipo_null()
prueba_apostrofo_en_nombre()
prueba_confirmar_y_cancelar()
prueba_confirmar_pendiente_que_ya_no_es_valida()
prueba_clasificacion_recurrente()
prueba_pendiente_antigua_confirmada_despues()
prueba_lista_de_clientes()
prueba_reconstruccion_coincide_con_la_tabla()
prueba_transiciones_igual_a_reconstruir()
prueba_datos_simulados()

os.remove(RUTA_PRUEBA)      # se borra la base de prueba al terminar
print("Todas las pruebas pasaron.")
