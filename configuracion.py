# configuracion.py
# Parámetros del camping (Etapa 2: s, n, t y f). Son datos SIMULADOS aprobados por el equipo.
# Se guardan aquí y NO en la base de datos (O-18).
#
# IMPORTANTE (O-19): no cambiar FECHA_INICIO cuando ya hay reservas cargadas,
# porque la tabla guarda la noche de llegada como número (1, 2, 3...) contado desde esta fecha.

from datetime import date, timedelta

NOMBRE_CAMPING = "Camping de Coquimbo (datos simulados)"

# Noche 1 = fecha de inicio de la temporada (regla provisoria de O-11).
FECHA_INICIO = date(2027, 1, 1)

# n: cantidad de noches de la temporada (1 al 31 de enero de 2027).
CANTIDAD_NOCHES = 31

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
