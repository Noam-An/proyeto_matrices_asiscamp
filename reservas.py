# reservas.py
# Registro y estados de las reservas (Etapa 2, preguntas 1 y 4).
#
# Flujo al guardar un cambio:   validar  ->  escribir en SQLite  ->  matrices al día
# La tabla reservas es la única fuente de verdad (O-18): M, P y R se reconstruyen desde ella.
#
# Este módulo NO usa Streamlit.

from datetime import datetime, timedelta

import base_datos
import clientes
import configuracion
import matrices


# ---------------------------------------------------------------------------
# Fechas y noches (regla provisoria de O-11: noche 1 = FECHA_INICIO)
# ---------------------------------------------------------------------------
def fecha_a_noche(fecha):
    """Convierte una fecha de llegada en el número de noche a (desde 1).

    Restar dos fechas da los días de diferencia (.days).
    Ejemplo: inicio 1 ene; llegada 1 ene -> 0 días -> noche 1; llegada 5 ene -> noche 5.
    """
    return (fecha - configuracion.FECHA_INICIO).days + 1


def noche_a_fecha(noche):
    """Lo inverso: noche j -> fecha (inicio + j − 1 días)."""
    return configuracion.FECHA_INICIO + timedelta(days=noche - 1)


def formatear_fecha(fecha):
    """Fecha en formato chileno: 05-01-2027."""
    return fecha.strftime("%d-%m-%Y")


def fecha_salida(fecha_llegada, noches):
    """Fecha de salida = llegada + k días (solo informativa; esa noche no se ocupa)."""
    return fecha_llegada + timedelta(days=noches)


def fecha_hora_actual():
    """Fecha y hora de ahora en el formato de la tabla: AAAA-MM-DD HH:MM."""
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def nombre_sitio(sitio):
    """Nombre de la unidad (por ejemplo, "S-02") a partir de su número (desde 1)."""
    return configuracion.NOMBRES_SITIOS[matrices.numero_a_indice(sitio)]


# ---------------------------------------------------------------------------
# Matrices: transiciones de estado y reconstrucción
# ---------------------------------------------------------------------------
def actualizar_matrices(M, P, R, reserva, estado_anterior, estado_nuevo):
    """Aplica en M, P y R la tabla de transiciones de la Etapa 2, pregunta 4.

    estado_anterior puede ser "nueva" (la reserva recién se registra).
    Para pasar a "confirmada", la reserva debe traer su tipo_cliente (c).
    """
    sitio = reserva["sitio"]
    a = reserva["noche_llegada"]
    k = reserva["noches"]
    c = reserva["tipo_cliente"]

    if estado_anterior == "nueva" and estado_nuevo == "confirmada":
        matrices.marcar_noches(M, sitio, a, k, 1)          # m_ij = 1
        matrices.marcar_noches(R, sitio, a, k, c)          # r_ij = c
    elif estado_anterior == "nueva" and estado_nuevo == "pendiente":
        matrices.marcar_noches(P, sitio, a, k, 1)          # p_ij = 1
    elif estado_anterior == "pendiente" and estado_nuevo == "confirmada":
        matrices.marcar_noches(P, sitio, a, k, 0)          # p_ij = 0
        matrices.marcar_noches(M, sitio, a, k, 1)          # m_ij = 1
        matrices.marcar_noches(R, sitio, a, k, c)          # r_ij = c
    elif estado_anterior == "pendiente" and estado_nuevo == "cancelada":
        matrices.marcar_noches(P, sitio, a, k, 0)          # p_ij = 0
    elif estado_anterior == "confirmada" and estado_nuevo == "cancelada":
        matrices.marcar_noches(M, sitio, a, k, 0)          # m_ij = 0
        matrices.marcar_noches(R, sitio, a, k, 0)          # r_ij = 0
    # "nueva" -> "cancelada" no existe en la Etapa 2: reconstruir_matrices salta las canceladas.


def reconstruir_matrices(lista_reservas, s, n):
    """Arma M, P y R desde cero a partir de la lista de reservas de la tabla.

    Cada reserva activa se aplica como si fuera "nueva" pasando a su estado actual:
    las confirmadas van a M y R, y las pendientes a P.
    Devuelve: M, P y R (tres matrices s × n).
    """
    M = matrices.crear_matriz_vacia(s, n)
    P = matrices.crear_matriz_vacia(s, n)
    R = matrices.crear_matriz_vacia(s, n)
    for reserva in lista_reservas:
        # Una cancelada no ocupa celdas: se salta. Si se aplicara como "cancelar" (poner ceros),
        # podría borrar las celdas de otra reserva que después tomó esas mismas noches,
        # y el resultado dependería del orden de la lista.
        if reserva["estado"] != "cancelada":
            actualizar_matrices(M, P, R, reserva, "nueva", reserva["estado"])
    return M, P, R


def matriz_numeros_reserva(lista_reservas, s, n):
    """Matriz s × n con el número (id) de la reserva activa que ocupa cada celda; 0 si está libre.

    No es parte del modelo: solo sirve para escribir "#12" en cada celda del calendario.
    Las canceladas no ocupan celdas, igual que en reconstruir_matrices.
    """
    numeros = matrices.crear_matriz_vacia(s, n)
    for reserva in lista_reservas:
        if reserva["estado"] != "cancelada":
            matrices.marcar_noches(numeros, reserva["sitio"], reserva["noche_llegada"],
                                   reserva["noches"], reserva["id"])
    return numeros


def cargar_matrices(ruta=None):
    """Lee la tabla y reconstruye las matrices. Se usa al abrir la app y antes de validar (O-22).

    Devuelve: la lista de reservas, M, P y R.
    """
    base_datos.crear_tabla(ruta)
    lista = base_datos.listar_reservas(ruta)
    M, P, R = reconstruir_matrices(lista, configuracion.CANTIDAD_SITIOS, configuracion.CANTIDAD_NOCHES)
    return lista, M, P, R


# ---------------------------------------------------------------------------
# Validaciones
# ---------------------------------------------------------------------------
def validar_datos(nombre, telefono, sitio, fecha_llegada, noches, estado):
    """Validaciones básicas del formulario (no cambian el modelo).

    Devuelve: una lista de mensajes de error. Si está vacía, los datos son válidos.
    No valida el número de personas contra la capacidad (O-03).
    """
    errores = []
    s = configuracion.CANTIDAD_SITIOS
    n = configuracion.CANTIDAD_NOCHES

    largo_maximo = configuracion.LARGO_MAXIMO_NOMBRE
    if nombre.strip() == "":
        errores.append("Ingrese el nombre del cliente.")
    elif len(nombre.strip()) > largo_maximo:
        errores.append("El nombre del cliente puede tener como máximo " + str(largo_maximo) + " caracteres.")

    if clientes.normalizar_telefono(telefono) is None:
        errores.append("El teléfono debe tener 9 dígitos, por ejemplo 912345678 o +56 9 1234 5678.")

    if type(sitio) != int or sitio < 1 or sitio > s:
        errores.append("La unidad elegida no existe.")

    if estado != "confirmada" and estado != "pendiente":
        errores.append("El estado debe ser «confirmada» o «pendiente».")

    noches_validas = type(noches) == int and noches >= 1
    if not noches_validas:
        errores.append("La cantidad de noches debe ser un número entero mayor o igual a 1.")

    a = fecha_a_noche(fecha_llegada)
    primera = formatear_fecha(noche_a_fecha(1))
    ultima = formatear_fecha(noche_a_fecha(n))
    if a < 1 or a > n:
        errores.append("La fecha de llegada debe estar dentro de la temporada (" + primera + " al " + ultima + ").")
    elif noches_validas and a + noches - 1 > n:
        # Condición de la Etapa 2: a + k − 1 ≤ n
        errores.append("La estadía termina después de la temporada. La última noche disponible es el " + ultima + ".")

    return errores


def mensaje_conflicto(sitio, noches_conflicto):
    """Texto para el administrador con las noches en conflicto y sus fechas."""
    partes = []
    for j in noches_conflicto:
        partes.append("noche " + str(j) + " (" + formatear_fecha(noche_a_fecha(j)) + ")")
    return ("Conflicto: " + nombre_sitio(sitio) + " ya está reservada o retenida en: "
            + ", ".join(partes) + ".")


# ---------------------------------------------------------------------------
# Operaciones: crear, confirmar y cancelar
# ---------------------------------------------------------------------------
def crear_reserva(nombre, telefono, sitio, fecha_llegada, noches, personas, estado,
                  ruta=None):
    """Registra una reserva nueva (confirmada o pendiente).

    Pasos: validar datos -> releer la tabla (O-22) -> revisar disponibilidad
           -> calcular c si es confirmada -> guardar en SQLite.
    Devuelve: (exito, mensajes, id_reserva). Si falla, id_reserva es None y la tabla no cambia.
    """
    errores = validar_datos(nombre, telefono, sitio, fecha_llegada, noches, estado)
    if len(errores) > 0:
        return False, errores, None

    telefono_normalizado = clientes.normalizar_telefono(telefono)
    a = fecha_a_noche(fecha_llegada)

    # O-22: se vuelve a leer la tabla para validar con M y P al día.
    lista, M, P, R = cargar_matrices(ruta)
    conflicto = matrices.noches_en_conflicto(M, P, sitio, a, noches)
    if len(conflicto) > 0:
        return False, [mensaje_conflicto(sitio, conflicto)], None

    ahora = fecha_hora_actual()
    reserva = {
        "nombre": nombre.strip(),
        "telefono": telefono_normalizado,
        "sitio": sitio,
        "noche_llegada": a,
        "noches": noches,
        "personas": personas,
        "estado": estado,
        "tipo_cliente": None,          # NULL mientras esté pendiente
        "fecha_creacion": ahora,
        "fecha_confirmacion": None,
    }
    if estado == "confirmada":
        reserva["tipo_cliente"] = clientes.calcular_tipo_cliente(telefono_normalizado, lista)
        reserva["fecha_confirmacion"] = ahora

    id_reserva = base_datos.guardar_reserva(reserva, ruta)
    texto = ("Reserva N° " + str(id_reserva) + " registrada como " + estado + ": "
             + nombre_sitio(sitio) + ", del " + formatear_fecha(fecha_llegada)
             + " al " + formatear_fecha(fecha_salida(fecha_llegada, noches)) + ".")
    return True, [texto], id_reserva


def confirmar_reserva(id_reserva, ruta=None):
    """Pendiente -> confirmada.

    Antes de confirmar verifica que (1) siga «pendiente» en la tabla y (2) sus noches no se
    crucen con OTRA reserva confirmada o pendiente del mismo sitio. Si algo falla, no cambia nada.
    Devuelve: (exito, mensajes).
    """
    base_datos.crear_tabla(ruta)
    reserva = base_datos.buscar_reserva(id_reserva, ruta)
    if reserva is None:
        return False, ["No existe la reserva N° " + str(id_reserva) + "."]
    if reserva["estado"] != "pendiente":
        return False, ["La reserva N° " + str(id_reserva) + " no se puede confirmar porque está «"
                       + reserva["estado"] + "»."]

    # Matrices con todas las reservas MENOS esta, para revisar choques con las demás.
    lista = base_datos.listar_reservas(ruta)
    otras = []
    for otra in lista:
        if otra["id"] != id_reserva:
            otras.append(otra)
    M, P, R = reconstruir_matrices(otras, configuracion.CANTIDAD_SITIOS, configuracion.CANTIDAD_NOCHES)
    conflicto = matrices.noches_en_conflicto(M, P, reserva["sitio"], reserva["noche_llegada"], reserva["noches"])
    if len(conflicto) > 0:
        return False, [mensaje_conflicto(reserva["sitio"], conflicto)]

    c = clientes.calcular_tipo_cliente(reserva["telefono"], lista, id_excluir=id_reserva)
    base_datos.registrar_confirmacion(id_reserva, c, fecha_hora_actual(), ruta)

    if c == 1:
        tipo = "recurrente"
    else:
        tipo = "nuevo"
    return True, ["Reserva N° " + str(id_reserva) + " confirmada. Cliente " + tipo + "."]


def cancelar_reserva(id_reserva, ruta=None):
    """Pendiente o confirmada -> cancelada. La reserva queda en la tabla (sin DELETE).

    Una reserva cancelada no cambia de estado otra vez.
    Devuelve: (exito, mensajes).
    """
    base_datos.crear_tabla(ruta)
    reserva = base_datos.buscar_reserva(id_reserva, ruta)
    if reserva is None:
        return False, ["No existe la reserva N° " + str(id_reserva) + "."]
    if reserva["estado"] == "cancelada":
        return False, ["La reserva N° " + str(id_reserva) + " ya está cancelada."]

    base_datos.actualizar_estado(id_reserva, "cancelada", ruta)
    return True, ["Reserva N° " + str(id_reserva) + " cancelada. Las noches quedaron libres."]
