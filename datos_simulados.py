# datos_simulados.py
# Carga reservas SIMULADAS en una base vacía, para partir siempre de un estado conocido.
#
# Uso (desde la carpeta del proyecto, con el entorno virtual activado):
#     python datos_simulados.py
#
# Si la base ya tiene reservas, no carga nada. Para empezar de cero,
# borre el archivo datos/asiscamp.db y vuelva a ejecutar el script.
#
# Las reservas se cargan con las mismas funciones que usa la app (crear, confirmar, cancelar),
# así que pasan por las mismas validaciones y el tipo de cliente se calcula igual.
#
# Qué muestran estos datos (temporada: 1 al 31 de enero de 2027; el 1 es viernes):
#   - Ocupación cercana al 45 %, mayor en viernes y sábados (efecto de f en el ingreso).
#   - Noches 19 y 20 sin ocupación confirmada: p(j) = «Sin datos».
#   - Varios clientes recurrentes (el mismo teléfono vuelve a reservar).
#   - Pendientes (amarillo en el calendario) y canceladas (historial).
#   - Reservas en los dos quinchos.

from datetime import date

import base_datos
import configuracion
import reservas

# Cada reserva: nombre, teléfono, sitio (1 = S-01 ... 8 = S-08, 9 = Q-01, 10 = Q-02),
# fecha de llegada, noches, personas, estado inicial y acción posterior:
#   None       -> queda en su estado inicial
#   "cancelar" -> se cancela justo después de crearla (deja libres sus noches)
# El orden importa: es el orden en que se "registran" (influye en quién es recurrente).
RESERVAS_SIMULADAS = [
    # Llegadas el viernes 1 y el sábado 2
    ["Camila Rojas Fuentes",    "912345601", 1,  date(2027, 1, 1),  6,  4,  "confirmada", None],
    ["Matías González Pérez",   "912345602", 2,  date(2027, 1, 1),  4,  3,  "confirmada", None],
    ["Diego Castillo Araya",    "912345604", 4,  date(2027, 1, 1),  7,  5,  "confirmada", None],
    ["Ignacio Pizarro Rivera",  "912345606", 6,  date(2027, 1, 1),  3,  4,  "confirmada", None],
    ["Constanza Vargas Lagos",  "912345609", 7,  date(2027, 1, 1),  10, 6,  "confirmada", None],
    ["Fernanda Herrera Vega",   "912345605", 9,  date(2027, 1, 1),  2,  12, "confirmada", None],
    ["Valentina Muñoz Soto",    "912345603", 3,  date(2027, 1, 2),  5,  2,  "confirmada", None],
    ["Lucas Araya Molina",      "912345612", 8,  date(2027, 1, 2),  2,  4,  "pendiente",  None],  # A: se confirma al final
    ["Martina Soto Bravo",      "912345611", 10, date(2027, 1, 2),  1,  10, "confirmada", None],
    # Segunda semana
    ["Antonia Reyes Campos",    "912345614", 6,  date(2027, 1, 6),  5,  2,  "confirmada", None],
    ["Javiera Torres Alfaro",   "912345607", 2,  date(2027, 1, 8),  4,  3,  "pendiente",  "cancelar"],
    ["Sebastián Díaz Cortés",   "912345608", 2,  date(2027, 1, 8),  5,  4,  "confirmada", None],  # mismas noches que la cancelada
    ["Joaquín Silva Rojas",     "912345615", 1,  date(2027, 1, 8),  5,  3,  "confirmada", None],
    ["Florencia Núñez Ortiz",   "912345616", 5,  date(2027, 1, 8),  7,  4,  "confirmada", None],
    ["Agustín Pérez Leiva",     "912345619", 8,  date(2027, 1, 8),  2,  2,  "confirmada", None],
    ["Renata Vidal Campos",     "912345624", 3,  date(2027, 1, 9),  9,  5,  "confirmada", None],
    ["Lucas Araya Molina",      "912345612", 9,  date(2027, 1, 9),  1,  20, "confirmada", None],  # B: primera confirmada
    ["Josefa Lagos Muñoz",      "912345622", 10, date(2027, 1, 9),  1,  15, "confirmada", None],
    # Tercera semana
    ["Vicente Morales Díaz",    "912345617", 4,  date(2027, 1, 13), 5,  4,  "confirmada", None],
    ["Sofía Espinoza Toro",     "912345620", 6,  date(2027, 1, 13), 5,  3,  "confirmada", None],
    ["Tomás Fuentes Olivares",  "912345610", 5,  date(2027, 1, 15), 3,  2,  "confirmada", "cancelar"],
    ["Isidora Contreras Paz",   "912345618", 7,  date(2027, 1, 15), 4,  2,  "confirmada", None],
    ["Josefa Lagos Muñoz",      "912345622", 10, date(2027, 1, 16), 1,  12, "pendiente",  None],
    # Cuarta semana (las noches 19 y 20 quedan sin confirmadas)
    ["Matías González Pérez",   "912345602", 6,  date(2027, 1, 21), 8,  3,  "confirmada", None],  # recurrente
    ["Agustín Pérez Leiva",     "912345619", 8,  date(2027, 1, 21), 6,  2,  "confirmada", None],  # recurrente
    ["Benjamín Rojas Tapia",    "912345613", 1,  date(2027, 1, 22), 3,  3,  "pendiente",  None],
    ["Constanza Vargas Lagos",  "912345609", 4,  date(2027, 1, 22), 9,  6,  "confirmada", None],  # recurrente
    ["Martín Bravo Fuentes",    "912345625", 2,  date(2027, 1, 22), 6,  4,  "confirmada", None],
    ["Camila Rojas Fuentes",    "912345601", 3,  date(2027, 1, 23), 9,  4,  "confirmada", None],  # recurrente
    ["Diego Castillo Araya",    "912345604", 10, date(2027, 1, 23), 1,  18, "confirmada", None],  # recurrente
    ["Felipe Navarro Soto",     "912345623", 9,  date(2027, 1, 23), 1,  15, "confirmada", None],
    # Última semana
    ["Maximiliano Reyes Vera",  "912345621", 5,  date(2027, 1, 27), 5,  5,  "pendiente",  None],
    ["Felipe Navarro Soto",     "912345623", 1,  date(2027, 1, 28), 4,  2,  "confirmada", None],  # recurrente
    ["Diego Castillo Araya",    "912345604", 7,  date(2027, 1, 29), 3,  5,  "confirmada", None],  # recurrente
    ["Fernanda Herrera Vega",   "912345605", 9,  date(2027, 1, 30), 1,  20, "confirmada", None],  # recurrente
    ["Martina Soto Bravo",      "912345611", 10, date(2027, 1, 30), 1,  10, "confirmada", None],  # se cancela al final
]


def cargar_datos_simulados(ruta=None):
    """Carga RESERVAS_SIMULADAS si la tabla está vacía.

    Al final aplica dos cambios de estado más:
      - Lucas Araya (A): pendiente -> confirmada. Como su otra reserva (B) ya estaba
        confirmada, queda como recurrente (ejemplo de la O-01).
      - Martina Soto (su segunda reserva): confirmada -> cancelada.
    Devuelve: la cantidad de reservas cargadas (0 si la base no estaba vacía
              o si la temporada configurada no es enero de 2027).
    """
    base_datos.crear_tabla(ruta)
    if len(base_datos.listar_reservas(ruta)) > 0:
        return 0
    # Las fechas de abajo son de enero de 2027. Con otro mes en configuracion.py no se cargan
    # (fallarían por estar fuera de la temporada) y la app parte con la base vacía.
    if configuracion.FECHA_INICIO != date(2027, 1, 1):
        return 0

    ids_por_nombre = {}      # para encontrar después las reservas que cambian de estado
    for datos in RESERVAS_SIMULADAS:
        nombre, telefono, sitio, llegada, noches, personas, estado, accion = datos
        exito, mensajes, id_reserva = reservas.crear_reserva(
            nombre, telefono, sitio, llegada, noches, personas, estado, ruta)
        if not exito:
            raise ValueError("Error en los datos simulados (" + nombre + "): " + mensajes[0])
        if accion == "cancelar":
            reservas.cancelar_reserva(id_reserva, ruta)
        if nombre not in ids_por_nombre:
            ids_por_nombre[nombre] = []
        ids_por_nombre[nombre].append(id_reserva)

    reservas.confirmar_reserva(ids_por_nombre["Lucas Araya Molina"][0], ruta)
    reservas.cancelar_reserva(ids_por_nombre["Martina Soto Bravo"][1], ruta)

    return len(RESERVAS_SIMULADAS)


# Este bloque solo se ejecuta con "python datos_simulados.py",
# no cuando otro archivo hace "import datos_simulados".
if __name__ == "__main__":
    cantidad = cargar_datos_simulados()
    if cantidad == 0:
        print("La base " + configuracion.RUTA_BASE_DATOS + " ya tiene reservas: no se cargó nada.")
        print("Para empezar de cero, borre ese archivo y vuelva a ejecutar este script.")
    else:
        print("Se cargaron " + str(cantidad) + " reservas simuladas en " + configuracion.RUTA_BASE_DATOS + ".")
