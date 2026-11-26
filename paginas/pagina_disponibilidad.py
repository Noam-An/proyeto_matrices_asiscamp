# paginas/pagina_disponibilidad.py - Calendario matricial (mockup: Pantalla 3 · Disponibilidad).
#
# Filas: unidades. Columnas: noches. El color sale de M y P:
#   verde = disponible, rojo = confirmada (m_ij = 1), amarillo = pendiente (p_ij = 1).
# En cada celda ocupada se escribe el número de la reserva.
# Las matrices con 0 y 1 (M, P, R y M − R) están en la página Modelo matemático.
# pandas (DataFrame y Styler) solo se usa para MOSTRAR la matriz con colores (O-27).

import pandas as pd
import streamlit as st

import configuracion
import estado_app
import indicadores
import reservas

lista = st.session_state["reservas"]
M = st.session_state["M"]
P = st.session_state["P"]
s = configuracion.CANTIDAD_SITIOS
n = configuracion.CANTIDAD_NOCHES

st.caption("GESTIÓN")
st.title("Disponibilidad")
st.caption("Matriz de ocupación por unidad y noche · " + reservas.formatear_fecha(reservas.noche_a_fecha(1))
           + " al " + reservas.formatear_fecha(reservas.noche_a_fecha(n)))

# ---------------------------------------------------------------------------
# Filtro: solo cambia QUÉ FILAS se ven (no separa indicadores, ver O-04)
# ---------------------------------------------------------------------------
cantidad_sitios = configuracion.TIPOS_SITIOS.count("Sitio")
cantidad_quinchos = configuracion.TIPOS_SITIOS.count("Quincho")
textos_filtro = {"Todas": "Todas (" + str(s) + ")", "Sitio": "Sitios (" + str(cantidad_sitios) + ")",
                 "Quincho": "Quinchos (" + str(cantidad_quinchos) + ")"}


def texto_filtro(opcion):
    return textos_filtro[opcion]


izquierda, derecha = st.columns([1, 1])
filtro = izquierda.radio("Mostrar", ["Todas", "Sitio", "Quincho"], format_func=texto_filtro,
                         horizontal=True, label_visibility="collapsed")
derecha.markdown("🟩 Disponible &nbsp;&nbsp; 🟥 Confirmada &nbsp;&nbsp; 🟨 Pendiente")

filas_visibles = []          # índices de NumPy (desde 0) de las unidades que se muestran
for i in range(s):
    if filtro == "Todas" or configuracion.TIPOS_SITIOS[i] == filtro:
        filas_visibles.append(i)

# ---------------------------------------------------------------------------
# Tabla: número de reserva en cada celda ocupada
# ---------------------------------------------------------------------------
numeros = reservas.matriz_numeros_reserva(lista, s, n)
u = indicadores.ocupacion_por_sitio(M)

encabezados = []
for noche in range(1, n + 1):
    fecha = reservas.noche_a_fecha(noche)
    encabezados.append(estado_app.DIAS_SEMANA[fecha.weekday()] + " " + str(noche))

valores = []
nombres_filas = []
for i in filas_visibles:
    fila = []
    for j in range(n):
        if numeros[i, j] > 0:
            fila.append(str(numeros[i, j]))                  # N° de la reserva
        else:
            fila.append("")
    fila.append(estado_app.formato_porcentaje(u[i], decimales=0))     # columna u(i)
    valores.append(fila)
    # "‑" es un guion que no se corta: así "S-01" no se parte en dos líneas.
    nombres_filas.append(configuracion.NOMBRES_SITIOS[i].replace("-", "‑"))

tabla = pd.DataFrame(valores, index=nombres_filas, columns=encabezados + ["u(i)"])


def colorear(tabla_a_pintar):
    """Devuelve una tabla del mismo tamaño con el CSS de cada celda, según M y P.

    Styler.apply(..., axis=None) llama a esta función UNA vez con la tabla completa.

    Usa M, P, n y filas_visibles aunque no los recibe como parámetros: se definieron
    afuera, en el nivel superior de este archivo, y una función puede LEER esas variables.
    (Solo las lee; no las modifica.)
    """
    estilos = []
    for i in filas_visibles:
        fila = []
        for j in range(n):
            if M[i, j] == 1:
                fila.append(estado_app.CELDA_CONFIRMADA)
            elif P[i, j] == 1:
                fila.append(estado_app.CELDA_PENDIENTE)
            else:
                fila.append(estado_app.CELDA_DISPONIBLE)
        fila.append("font-weight: 600")                      # columna u(i), sin color de estado
        estilos.append(fila)
    return pd.DataFrame(estilos, index=tabla_a_pintar.index, columns=tabla_a_pintar.columns)


with st.container(border=True):
    st.subheader("Calendario de disponibilidad (M y P)")
    st.caption("Combina dos matrices del modelo: rojo = M (confirmadas), amarillo = P (pendientes). "
               "Las matrices con 0 y 1 están en la página Modelo matemático.")
    st.caption("Cada celda ocupada muestra el N° de la reserva. Si no se ven todas las noches, deslice la tabla hacia el lado.")
    # st.table dibuja una tabla fija (HTML) que respeta los colores de Styler.
    # Styler.apply: se pasa el nombre de la función (colorear), sin paréntesis; pandas la llama
    # con la tabla y usa la tabla de CSS que devuelve para pintar cada celda.
    st.table(tabla.style.apply(colorear, axis=None))

    # Fila o(j): SIEMPRE con todas las unidades (s), aunque el filtro muestre solo una parte.
    o = indicadores.ocupacion_diaria(M)
    textos_o = []
    for j in range(n):
        textos_o.append(estado_app.formato_porcentaje(o[j], decimales=0))
    temporada = estado_app.formato_porcentaje(indicadores.ocupacion_temporada(M), decimales=0)
    tabla_o = pd.DataFrame([textos_o + [temporada]],
                           index=["o(j)"], columns=encabezados + ["u(i)"])
    st.table(tabla_o)
    st.caption("o(j) y u(i) cuentan solo reservas confirmadas. o(j) se calcula siempre con las "
               + str(s) + " unidades, aunque el filtro muestre solo sitios o solo quinchos. "
               "Las pendientes bloquean la unidad igual que las confirmadas. El día de salida no se cuenta como noche ocupada.")

