# paginas/pagina_modelo.py - Modelo matemático (sin mockup).
#
# Muestra las matrices de la Etapa 2 tal como son, con 0 y 1: M, P, R y M − R.
# Se reconstruyen desde la tabla de reservas; al registrar, confirmar o cancelar, cambian aquí.
# pandas solo se usa para MOSTRAR las matrices (O-27): los cálculos son de NumPy.

import pandas as pd
import streamlit as st

import configuracion
import estado_app
import indicadores
import matrices

M = st.session_state["M"]
P = st.session_state["P"]
R = st.session_state["R"]
s = configuracion.CANTIDAD_SITIOS
n = configuracion.CANTIDAD_NOCHES

st.caption("ANÁLISIS")
st.title("Modelo matemático")
st.caption("Matrices de " + str(s) + " unidades × " + str(n) + " noches. Filas = unidades (i), columnas = noches (j).")

# Nombres de las filas (unidades) y de las columnas (noches desde 1).
nombres_unidades = configuracion.NOMBRES_SITIOS
numeros_noches = []
for j in range(n):
    numeros_noches.append(str(matrices.indice_a_numero(j)))      # columna 0 de NumPy -> noche "1"


def mostrar_matriz(matriz, definicion):
    """Muestra una matriz de 0 y 1 (celdas con 1 en verde), su definición y cuántas celdas valen 1.

    Recibe: la matriz de NumPy (s × n) y el texto de su definición (Etapa 2).
    No devuelve nada: dibuja en la página.
    """
    tabla = pd.DataFrame(matriz, index=nombres_unidades, columns=numeros_noches)
    # style.map llama a estado_app.estilo_celda_binaria con el valor de cada celda (0 o 1).
    st.dataframe(tabla.style.map(estado_app.estilo_celda_binaria))
    st.markdown(definicion + " **Celdas con 1: " + str(int(matriz.sum())) + " de " + str(s * n) + ".**")


# st.tabs crea una pestaña por cada nombre y devuelve una "caja" para cada una.
# Lo que se escribe dentro de "with pestaña:" aparece solo al hacer clic en esa pestaña.
pestana_m, pestana_p, pestana_r, pestana_nuevos = st.tabs(["M", "P", "R", "M − R"])

with pestana_m:
    mostrar_matriz(M, "**M (ocupación confirmada):** m_ij = 1 si la unidad i tiene una reserva confirmada "
                      "la noche j; m_ij = 0 si no (puede estar libre o retenida por una pendiente en P).")
with pestana_p:
    mostrar_matriz(P, "**P (reservas pendientes):** p_ij = 1 si la noche j de la unidad i está retenida por una "
                      "reserva pendiente. Bloquea la disponibilidad, pero no es ocupación ni ingreso.")
with pestana_r:
    mostrar_matriz(R, "**R (clientes recurrentes):** r_ij = 1 si la celda ocupada corresponde a un cliente "
                      "recurrente; r_ij = 0 si es de un cliente nuevo o no está ocupada (se consulta M).")
with pestana_nuevos:
    mostrar_matriz(indicadores.matriz_clientes_nuevos(M, R),
                   "**M − R (clientes nuevos):** 1 en las celdas ocupadas por clientes nuevos. "
                   "Nunca da −1 porque siempre se cumple r_ij ≤ m_ij.")

# ---------------------------------------------------------------------------
# Condiciones del modelo (calculadas con NumPy en matrices.cumple_condiciones)
# ---------------------------------------------------------------------------
st.subheader("Condiciones del modelo")
r_menor_o_igual_m, m_mas_p_hasta_1 = matrices.cumple_condiciones(M, P, R)

# icon="✅" muestra el emoji como ícono del mensaje (a la izquierda del texto).
if r_menor_o_igual_m:
    st.success("r_ij ≤ m_ij en todas las celdas", icon="✅")
else:
    st.error("r_ij ≤ m_ij no se cumple en alguna celda", icon="❌")

if m_mas_p_hasta_1:
    st.success("m_ij + p_ij ≤ 1 en todas las celdas", icon="✅")
else:
    st.error("m_ij + p_ij ≤ 1 no se cumple en alguna celda", icon="❌")
