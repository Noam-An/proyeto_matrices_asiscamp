# paginas/pagina_reportes.py - Reportes e indicadores (mockup: Pantalla 5 · Reportes).
#
# Los tres gráficos de la Etapa 1 y el ingreso I, calculados con indicadores.py (NumPy).
# Las noches sin ocupación confirmada no se grafican en p(j): se muestran como «Sin datos».

import numpy as np
import pandas as pd
import streamlit as st

import configuracion
import estado_app
import indicadores
import matrices
import reservas

M = st.session_state["M"]
R = st.session_state["R"]
n = configuracion.CANTIDAD_NOCHES

st.caption("ANÁLISIS")
st.title("Reportes e indicadores")
st.caption("Calculados sobre la matriz de ocupación confirmada M y la matriz de recurrentes R.")

o = indicadores.ocupacion_diaria(M)
u = indicadores.ocupacion_por_sitio(M)
p = indicadores.proporcion_recurrentes(M, R)
nuevos = indicadores.proporcion_nuevos(p)
ingreso = indicadores.ingreso_estimado(np.array(configuracion.TARIFAS), M, np.array(configuracion.FACTORES))

noches_sin_datos = []
for j in range(n):
    if p[j] is None:
        noches_sin_datos.append(matrices.indice_a_numero(j))    # se muestra con numeración desde 1

# ---------------------------------------------------------------------------
# Indicadores numéricos
# ---------------------------------------------------------------------------
columna1, columna2, columna3 = st.columns(3)
columna1.metric("Ocupación de la temporada", estado_app.formato_porcentaje(indicadores.ocupacion_temporada(M)),
                border=True, help="Promedio de o(j). Solo confirmadas.")
columna2.metric("Ingreso estimado I", estado_app.formato_pesos(ingreso), border=True,
                help="I = tᵀ · M · f: tarifa de cada unidad × factor de cada noche, solo en celdas confirmadas.")
columna3.metric("Noches sin ocupación", len(noches_sin_datos), border=True,
                help="Noches con Σᵢ m_ij = 0: p(j) no está definida («Sin datos»).")

etiquetas = []
for noche in range(1, n + 1):
    etiquetas.append(estado_app.etiqueta_corta_noche(noche))

# ---------------------------------------------------------------------------
# Gráfico 1: ocupación diaria o(j)
# ---------------------------------------------------------------------------
with st.container(border=True):
    st.subheader("Ocupación diaria o(j)")
    st.caption("o(j) = (1/s) · Σᵢ m_ij")
    tabla_o = pd.DataFrame({"Noche": etiquetas, "Ocupación (%)": o * 100})
    st.bar_chart(tabla_o, x="Noche", y="Ocupación (%)", color=estado_app.COLOR_BARRAS, sort=False, height=260)

# ---------------------------------------------------------------------------
# Gráfico 2: ocupación por unidad u(i)
# ---------------------------------------------------------------------------
with st.container(border=True):
    st.subheader("Ocupación por unidad u(i)")
    st.caption("u(i) = (1/n) · Σⱼ m_ij")
    tabla_u = pd.DataFrame({"Unidad": configuracion.NOMBRES_SITIOS, "Ocupación (%)": u * 100})
    st.bar_chart(tabla_u, x="Unidad", y="Ocupación (%)", color=estado_app.COLOR_BARRAS, sort=False,
                 horizontal=True, height=320)

# ---------------------------------------------------------------------------
# Gráfico 3: barras apiladas p(j) y 1 − p(j)
# ---------------------------------------------------------------------------
with st.container(border=True):
    st.subheader("Clientes recurrentes y nuevos por noche")
    st.caption("p(j) = Σᵢ r_ij / Σᵢ m_ij (recurrentes) y 1 − p(j) (nuevos, desde M − R).")

    noches_con_datos = []
    recurrentes_porcentaje = []
    nuevos_porcentaje = []
    for j in range(n):
        if p[j] is not None:                     # las noches «Sin datos» se excluyen del gráfico
            noches_con_datos.append(etiquetas[j])
            recurrentes_porcentaje.append(p[j] * 100)
            nuevos_porcentaje.append(nuevos[j] * 100)

    tabla_p = pd.DataFrame({"Noche": noches_con_datos,
                            "Recurrentes (%)": recurrentes_porcentaje,
                            "Nuevos (%)": nuevos_porcentaje})
    st.bar_chart(tabla_p, x="Noche", y=["Recurrentes (%)", "Nuevos (%)"],
                 color=[estado_app.COLOR_RECURRENTES, estado_app.COLOR_BARRAS], stack=True, sort=False, height=280)

    if len(noches_sin_datos) > 0:
        textos = []
        for noche in noches_sin_datos:
            textos.append("noche " + str(noche) + " (" + estado_app.texto_fecha(reservas.noche_a_fecha(noche)) + ")")
        st.info("**Sin datos:** " + ", ".join(textos) + ". No hay ocupación confirmada, así que p(j) no está "
                "definida y esas noches no se grafican.")
