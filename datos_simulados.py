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

from datetime import date

import base_datos
import configuracion
import reservas

# Cada reserva: nombre, teléfono, sitio (1 = S-01 ... 9 = Q-01, 10 = Q-02),
# fecha de llegada, noches, personas y estado inicial.
# El orden importa: es el orden en que se "registran".
RESERVAS_SIMULADAS = [
    ["Camila Rojas Fuentes",   "912345601", 1,  date(2027, 1, 2),  3, 4,  "confirmada"],
    ["Matías González Pérez",  "912345602", 2,  date(2027, 1, 1),  4, 3,  "confirmada"],
    ["Valentina Muñoz Soto",   "912345603", 3,  date(2027, 1, 3),  2, 2,  "pendiente"],
    ["Diego Castillo Araya",   "912345604", 5,  date(2027, 1, 1),  2, 5,  "confirmada"],
    ["Fernanda Herrera Vega",  "912345605", 9,  date(2027, 1, 2),  1, 12, "confirmada"],
    ["Ignacio Pizarro Rivera", "912345606", 6,  date(2027, 1, 5),  4, 4,  "pendiente"],
    ["Javiera Torres Alfaro",  "912345607", 10, date(2027, 1, 3),  1, 15, "pendiente"],   # luego se cancela
    ["Sebastián Díaz Cortés",  "912345608", 4,  date(2027, 1, 8),  5, 4,  "confirmada"],
    ["Constanza Vargas Lagos", "912345609", 7,  date(2027, 1, 1),  7, 6,  "confirmada"],
    ["Camila Rojas Fuentes",   "912345601", 3,  date(2027, 1, 10), 4, 4,  "confirmada"],  # recurrente
    ["Tomás Fuentes Olivares", "912345611", 8,  date(2027, 1, 15), 3, 2,  "confirmada"],  # luego se cancela
    ["Lucas Araya Molina",     "912345612", 5,  date(2027, 1, 24), 3, 4,  "pendiente"],   # A: se confirma al final
    ["Lucas Araya Molina",     "912345612", 9,  date(2027, 1, 9),  1, 20, "confirmada"],  # B: primera confirmada
    ["Martina Soto Bravo",     "912345613", 10, date(2027, 1, 16), 1, 10, "confirmada"],
    ["Benjamín Rojas Tapia",   "912345614", 1,  date(2027, 1, 26), 4, 3,  "pendiente"],
    ["Antonia Reyes Campos",   "912345615", 6,  date(2027, 1, 28), 3, 2,  "confirmada"],
    ["Diego Castillo Araya",   "912345604", 7,  date(2027, 1, 27), 2, 6,  "confirmada"],  # recurrente
]


def cargar_datos_simulados(ruta=configuracion.RUTA_BASE_DATOS):
    """Carga RESERVAS_SIMULADAS si la tabla está vacía.

    Después aplica tres cambios de estado para tener ejemplos de cada transición:
      - Javiera Torres: pendiente -> cancelada.
      - Tomás Fuentes: confirmada -> cancelada.
      - Lucas Araya (A): pendiente -> confirmada. Como su otra reserva (B) ya estaba
        confirmada, queda como recurrente (ejemplo de la O-01).
    Devuelve: la cantidad de reservas cargadas (0 si la base no estaba vacía).
    """
    base_datos.crear_tabla(ruta)
    if len(base_datos.listar_reservas(ruta)) > 0:
        return 0

    ids_por_nombre = {}      # para encontrar después las reservas que cambian de estado
    for datos in RESERVAS_SIMULADAS:
        nombre, telefono, sitio, llegada, noches, personas, estado = datos
        exito, mensajes, id_reserva = reservas.crear_reserva(
            nombre, telefono, sitio, llegada, noches, personas, estado, ruta)
        if not exito:
            raise ValueError("Error en los datos simulados: " + mensajes[0])
        if nombre not in ids_por_nombre:
            ids_por_nombre[nombre] = []
        ids_por_nombre[nombre].append(id_reserva)

    reservas.cancelar_reserva(ids_por_nombre["Javiera Torres Alfaro"][0], ruta)
    reservas.cancelar_reserva(ids_por_nombre["Tomás Fuentes Olivares"][0], ruta)
    reservas.confirmar_reserva(ids_por_nombre["Lucas Araya Molina"][0], ruta)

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
