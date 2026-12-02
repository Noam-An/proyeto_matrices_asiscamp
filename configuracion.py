# configuracion.py
# Parámetros del camping (Etapa 2: s, n, t y f). Son datos SIMULADOS aprobados por el equipo.
# Se guardan aquí y NO en la base de datos (O-18).
#
# IMPORTANTE (O-19): no cambiar el mes de la temporada cuando ya hay reservas cargadas,
# porque la tabla guarda la noche de llegada como número (1, 2, 3...) contado desde esta fecha.

from datetime import date, timedelta

NOMBRE_CAMPING = "Camping de Coquimbo (datos simulados)"

# --- Temporada: se elige UN MES (O-11) -------------------------------------------
# Para cambiar de mes, edite solo estas dos líneas. La noche 1 es el día 1 del mes y
# n (cantidad de noches) se calcula sola según los días del mes: 31, 30, 29 o 28.
# Recuerde O-19: cambie el mes solo con la base vacía (borre datos/asiscamp.db).
# Los datos simulados son de enero de 2027: con otro mes la app parte sin reservas.
MES_TEMPORADA = 1          # 1 = enero, 2 = febrero, ..., 12 = diciembre
ANIO_TEMPORADA = 2027

NOMBRES_MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
                 "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def dias_del_mes(anio, mes):
    """Cantidad de días de un mes (28, 29, 30 o 31).

    Idea: (día 1 del mes siguiente) − (día 1 de este mes) = días del mes.
    Así no hay que recordar cuáles meses tienen 30 o 31, ni los años bisiestos.
    Recibe: el año y el mes (1 a 12). Devuelve: un número entero.
    """
    if mes == 12:
        primero_siguiente = date(anio + 1, 1, 1)      # después de diciembre viene enero del otro año
    else:
        primero_siguiente = date(anio, mes + 1, 1)
    return (primero_siguiente - date(anio, mes, 1)).days


# Noche 1 = día 1 del mes elegido (regla provisoria de O-11).
FECHA_INICIO = date(ANIO_TEMPORADA, MES_TEMPORADA, 1)

# n: cantidad de noches de la temporada = días del mes elegido.
CANTIDAD_NOCHES = dias_del_mes(ANIO_TEMPORADA, MES_TEMPORADA)

# Nombre para mostrar, por ejemplo "enero de 2027".
NOMBRE_TEMPORADA = NOMBRES_MESES[MES_TEMPORADA - 1] + " de " + str(ANIO_TEMPORADA)

# Unidades arrendables (O-04): cada una es una fila de las matrices, en este orden.
# La posición 0 de la lista es el sitio 1 de las fórmulas.
NOMBRES_SITIOS = ["S-01", "S-02", "S-03", "S-04", "S-05", "S-06", "S-07", "S-08", "Q-01", "Q-02"]
TIPOS_SITIOS = ["Sitio", "Sitio", "Sitio", "Sitio", "Sitio", "Sitio", "Sitio", "Sitio", "Quincho", "Quincho"]

# s: cantidad de unidades (sitios y quinchos).
CANTIDAD_SITIOS = len(NOMBRES_SITIOS)

# t: tarifa base por noche (o jornada) de cada unidad, en pesos. Simulada (O-07, O-24).
TARIFAS = [15000, 15000, 15000, 15000, 15000, 15000, 15000, 15000, 25000, 25000]

# f: factor de temporada de cada noche. Simulado (O-24): 1,5 viernes y sábados; 1 el resto.
# weekday() devuelve 0 = lunes, ..., 4 = viernes, 5 = sábado, 6 = domingo.
FACTORES = []
for numero_noche in range(1, CANTIDAD_NOCHES + 1):
    fecha = FECHA_INICIO + timedelta(days=numero_noche - 1)
    if fecha.weekday() == 4 or fecha.weekday() == 5:
        FACTORES.append(1.5)
    else:
        FACTORES.append(1)

# Largo máximo del nombre del cliente (en caracteres). Evita nombres exagerados
# que rompen las tablas y el resumen. Se valida en reservas.validar_datos.
LARGO_MAXIMO_NOMBRE = 60

# Archivo de la base de datos (no se sube a GitHub).
RUTA_BASE_DATOS = "datos/asiscamp.db"
