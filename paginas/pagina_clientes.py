# paginas/pagina_clientes.py - Clientes (sin mockup: usa el estilo de la tabla de Reservas).
#
# El teléfono identifica al cliente. La clasificación usa el tipo_cliente guardado
# al confirmar cada reserva (O-01); no se recalcula.

import pandas as pd
import streamlit as st

import clientes
import estado_app

lista = st.session_state["reservas"]
lista_clientes = clientes.listar_clientes(lista)

st.caption("GESTIÓN")
st.title("Clientes")
st.caption("Un cliente = un teléfono. Es recurrente si ya tenía otra reserva confirmada al confirmar una nueva.")

# ---------------------------------------------------------------------------
# Resumen
# ---------------------------------------------------------------------------
conteo = {"Nuevo": 0, "Recurrente": 0, "Sin reservas confirmadas": 0}
for cliente in lista_clientes:
    conteo[cliente["clasificacion"]] = conteo[cliente["clasificacion"]] + 1

columna1, columna2, columna3, columna4 = st.columns(4)
columna1.metric("Clientes", len(lista_clientes), border=True)
columna2.metric("Nuevos", conteo["Nuevo"], border=True)
columna3.metric("Recurrentes", conteo["Recurrente"], border=True)
columna4.metric("Sin reservas confirmadas", conteo["Sin reservas confirmadas"], border=True,
                help="Solo tienen reservas pendientes o canceladas.")

# ---------------------------------------------------------------------------
# Lista de clientes con búsqueda
# ---------------------------------------------------------------------------
busqueda = st.text_input("Buscar por nombre o teléfono", placeholder="Ej.: Rojas o 912345601")

filas = []
for cliente in lista_clientes:
    texto = busqueda.strip().lower()
    coincide = texto in cliente["nombre"].lower() or texto in cliente["telefono"]
    if coincide:
        filas.append({"Cliente": cliente["nombre"], "Teléfono": cliente["telefono"],
                      "Reservas": cliente["reservas"], "Clasificación": cliente["clasificacion"]})


def estilo_clasificacion(valor):
    if valor == "Recurrente":
        return "color: #A9741F; background-color: #F5EAD5; font-weight: 600"
    if valor == "Nuevo":
        return "color: #24804B; background-color: #E0F2E7; font-weight: 600"
    return "color: #8A948E"


if len(filas) == 0:
    st.info("Ningún cliente coincide con la búsqueda.")
else:
    tabla = pd.DataFrame(filas)
    st.dataframe(tabla.style.map(estilo_clasificacion, subset=["Clasificación"]), hide_index=True)

# ---------------------------------------------------------------------------
# Historial de un cliente
# ---------------------------------------------------------------------------
st.subheader("Historial de reservas")

if len(lista_clientes) > 0:
    nombres_por_telefono = {}
    for cliente in lista_clientes:
        nombres_por_telefono[cliente["telefono"]] = cliente["nombre"]

    def texto_cliente(telefono):
        return nombres_por_telefono[telefono] + " · " + telefono

    telefono = st.selectbox("Cliente", list(nombres_por_telefono.keys()), format_func=texto_cliente)
    historial = clientes.historial_cliente(telefono, lista)
    st.markdown("**Clasificación:** " + clientes.clasificacion_cliente(historial))

    filas_historial = []
    for reserva in historial:
        filas_historial.append(estado_app.fila_de_reserva(reserva))
    tabla_historial = pd.DataFrame(filas_historial)
    st.dataframe(tabla_historial.style.map(estado_app.estilo_estado, subset=["Estado"]), hide_index=True)
