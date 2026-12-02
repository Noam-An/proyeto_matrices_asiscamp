# paginas/pagina_panel.py - Panel principal (mockup: Pantalla 1 · Dashboard).
#
# Todo se calcula desde M, P y el registro de reservas. La ocupación y el ingreso
# cuentan SOLO las confirmadas (M); las pendientes (P) se muestran en una línea aparte.

from datetime import date

import numpy as np
import pandas as pd
import streamlit as st

import configuracion
import datos_simulados
import estado_app
import indicadores
import matrices
import reservas

lista = st.session_state["reservas"]
M = st.session_state["M"]
P = st.session_state["P"]
s = configuracion.CANTIDAD_SITIOS
n = configuracion.CANTIDAD_NOCHES

st.title("Panel principal")
st.caption("Temporada del " + estado_app.texto_fecha(reservas.noche_a_fecha(1)) + " al "
           + estado_app.texto_fecha(reservas.noche_a_fecha(n)) + " · " + str(n) + " noches")

estado_app.mostrar_mensaje()

# Base vacía: se ofrece cargar los datos simulados.
if len(lista) == 0:
    st.info("Todavía no hay reservas registradas.")
    if st.button("Cargar datos simulados", type="primary"):
        datos_simulados.cargar_datos_simulados()
        estado_app.recargar_datos()
        st.rerun()

# ---------------------------------------------------------------------------
# Indicadores de una noche j
# ---------------------------------------------------------------------------
# Opciones del selector: 0 = mes completo; 1, 2, ..., n = una noche.
# El 0 no es una noche del modelo: solo indica "sumar todas las columnas".
MES_COMPLETO = 0


def etiqueta_opcion(opcion):
    """Texto de cada opción del selector: "Mes completo (...)" o "Noche 8 · vie 08-01-2027"."""
    if opcion == MES_COMPLETO:
        return "Mes completo (" + configuracion.NOMBRE_TEMPORADA + ")"
    return estado_app.etiqueta_noche(opcion)


# Por defecto: la noche de hoy si cae dentro de la temporada; si no, la noche 1.
# (La posición 0 de la lista es «Mes completo», por eso la noche k está en la posición k.)
noche_hoy = reservas.fecha_a_noche(date.today())
if noche_hoy >= 1 and noche_hoy <= n:
    posicion_inicial = noche_hoy
else:
    posicion_inicial = 1

# format_func: se pasa el NOMBRE de la función, sin paréntesis; Streamlit la llama con cada
# opción (0, 1, ..., n) para saber qué texto mostrar. Así la opción sigue siendo el número de noche.
noche = st.selectbox("Noche que quiere revisar", options=list(range(0, n + 1)),
                     index=posicion_inicial, format_func=etiqueta_opcion)

columna1, columna2, columna3, columna4 = st.columns(4)
if noche == MES_COMPLETO:
    # Mes completo: se suman TODAS las celdas. Cada celda es una unidad en una noche
    # ("noche-unidad"), por eso el total es s × n y no s.
    ocupadas = int(M.sum())            # Σ_i Σ_j m_ij
    retenidas = int(P.sum())           # Σ_i Σ_j p_ij
    disponibles = s * n - ocupadas - retenidas
    columna1.metric("Noches-unidad totales", s * n, border=True,
                    help="s × n = " + str(s) + " unidades × " + str(n) + " noches.")
    columna2.metric("Noches-unidad ocupadas", ocupadas, border=True,
                    help="Σᵢ Σⱼ m_ij: celdas con 1 en M. Dividido por s × n da la ocupación de la temporada.")
    columna3.metric("Noches-unidad retenidas", retenidas, border=True,
                    help="Σᵢ Σⱼ p_ij: celdas con 1 en P. No cuentan como ocupación ni como ingreso.")
    columna4.metric("Noches-unidad disponibles", disponibles, border=True,
                    help="s × n − Σᵢ Σⱼ m_ij − Σᵢ Σⱼ p_ij")
else:
    j = matrices.numero_a_indice(noche)
    ocupadas = int(M[:, j].sum())          # Σ_i m_ij  (M[:, j] = columna j completa)
    retenidas = int(P[:, j].sum())         # Σ_i p_ij
    disponibles = s - ocupadas - retenidas
    columna1.metric("Unidades totales", s, border=True,
                    help="Sitios y quinchos (s). " + str(configuracion.TIPOS_SITIOS.count("Sitio")) + " sitios y "
                         + str(configuracion.TIPOS_SITIOS.count("Quincho")) + " quinchos.")
    columna2.metric("Ocupadas (confirmadas)", ocupadas, border=True, help="Σᵢ m_ij en la noche elegida.")
    columna3.metric("Retenidas por pendientes", retenidas, border=True,
                    help="Σᵢ p_ij. Bloquean la unidad, pero no cuentan como ocupación ni como ingreso.")
    columna4.metric("Disponibles", disponibles, border=True, help="s − Σᵢ m_ij − Σᵢ p_ij")

# ---------------------------------------------------------------------------
# Indicadores de la temporada (el mes completo): NO cambian con el selector de noche
# ---------------------------------------------------------------------------
st.divider()
st.subheader("Totales del mes · " + configuracion.NOMBRE_TEMPORADA)
st.caption("Estos valores consideran todas las noches del mes y no cambian con la noche elegida arriba.")

confirmadas = 0
pendientes = 0
for reserva in lista:
    if reserva["estado"] == "confirmada":
        confirmadas = confirmadas + 1
    elif reserva["estado"] == "pendiente":
        pendientes = pendientes + 1

t = np.array(configuracion.TARIFAS)
f = np.array(configuracion.FACTORES)
ingreso = indicadores.ingreso_estimado(t, M, f)

columna1, columna2, columna3, columna4 = st.columns(4)
columna1.metric("Reservas confirmadas", confirmadas, border=True)
columna2.metric("Reservas pendientes", pendientes, border=True, help="No suman al ingreso estimado.")
columna3.metric("Ocupación de la temporada", estado_app.formato_porcentaje(indicadores.ocupacion_temporada(M)),
                border=True, help="Promedio de todos los valores de M (igual al promedio de o(j)). Solo confirmadas.")
columna4.metric("Ingreso estimado mensual", estado_app.formato_pesos(ingreso), border=True,
                help="I = tᵀ · M · f: suma de las " + str(n) + " noches del mes. Solo reservas confirmadas, "
                     "con el factor de temporada de cada noche.")

# ---------------------------------------------------------------------------
# Gráficos de ocupación (pandas solo recibe los resultados de NumPy para mostrarlos, O-27)
# ---------------------------------------------------------------------------
o = indicadores.ocupacion_diaria(M)
u = indicadores.ocupacion_por_sitio(M)

etiquetas_noches = []
for noche_j in range(1, n + 1):
    etiquetas_noches.append(estado_app.etiqueta_corta_noche(noche_j))

tabla_o = pd.DataFrame({"Noche": etiquetas_noches, "Ocupación (%)": o * 100})
tabla_u = pd.DataFrame({"Unidad": configuracion.NOMBRES_SITIOS, "Ocupación (%)": u * 100})

izquierda, derecha = st.columns([3, 2])
with izquierda:
    with st.container(border=True):
        st.subheader("Ocupación diaria o(j)")
        st.caption("Porcentaje de unidades con reserva confirmada cada noche.")
        st.bar_chart(tabla_o, x="Noche", y="Ocupación (%)", color=estado_app.COLOR_BARRAS, sort=False, height=280)
with derecha:
    with st.container(border=True):
        st.subheader("Ocupación por unidad u(i)")
        st.caption("Porcentaje de noches de la temporada con reserva confirmada.")
        st.bar_chart(tabla_u, x="Unidad", y="Ocupación (%)", color=estado_app.COLOR_BARRAS, sort=False, height=280)
