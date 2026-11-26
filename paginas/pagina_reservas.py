# paginas/pagina_reservas.py - Reservas (mockup: Pantalla 2 · Reservas).
#
# Tabla del registro con filtro por estado, y botones Confirmar y Cancelar.
# Después de cada acción se recargan los datos desde la tabla (estado_app.recargar_datos).

import pandas as pd
import streamlit as st

import estado_app
import reservas

lista = st.session_state["reservas"]

st.caption("GESTIÓN")
st.title("Reservas")
st.caption(str(len(lista)) + " reservas registradas. Las canceladas se conservan en el historial.")

estado_app.mostrar_mensaje()

# ---------------------------------------------------------------------------
# Filtro por estado
# ---------------------------------------------------------------------------
cantidad = {"todas": len(lista), "confirmada": 0, "pendiente": 0, "cancelada": 0}
for reserva in lista:
    cantidad[reserva["estado"]] = cantidad[reserva["estado"]] + 1

nombres_filtro = {"todas": "Todas", "confirmada": "Confirmadas", "pendiente": "Pendientes", "cancelada": "Canceladas"}


def texto_filtro(opcion):
    return nombres_filtro[opcion] + " (" + str(cantidad[opcion]) + ")"


def texto_reserva(reserva):
    """Texto de una reserva en la lista «Confirmar o cancelar»."""
    llegada = reservas.noche_a_fecha(reserva["noche_llegada"])
    salida = reservas.fecha_salida(llegada, reserva["noches"])
    return ("N° " + str(reserva["id"]) + " · " + reserva["nombre"] + " · "
            + reservas.nombre_sitio(reserva["sitio"]) + " · " + reservas.formatear_fecha(llegada)
            + " al " + reservas.formatear_fecha(salida) + " · " + reserva["estado"])


filtro = st.radio("Mostrar", ["todas", "confirmada", "pendiente", "cancelada"],
                  format_func=texto_filtro, horizontal=True, label_visibility="collapsed")

filas = []
for reserva in lista:
    if filtro == "todas" or reserva["estado"] == filtro:
        filas.append(estado_app.fila_de_reserva(reserva))

if len(filas) == 0:
    st.info("No hay reservas con ese estado.")
else:
    tabla = pd.DataFrame(filas)
    # style.map: se pasa el nombre de la función, sin paréntesis; pandas la llama con el valor
    # de cada celda de la columna «Estado» y usa el CSS que devuelve para pintarla.
    tabla_con_colores = tabla.style.map(estado_app.estilo_estado, subset=["Estado"])
    st.dataframe(tabla_con_colores, hide_index=True)

# ---------------------------------------------------------------------------
# Confirmar o cancelar
# ---------------------------------------------------------------------------
st.subheader("Confirmar o cancelar una reserva")

# Solo pendientes y confirmadas (una cancelada no cambia de estado). Primero las pendientes,
# que son las que se pueden confirmar.
activas = []
for reserva in lista:
    if reserva["estado"] == "pendiente":
        activas.append(reserva)
for reserva in lista:
    if reserva["estado"] == "confirmada":
        activas.append(reserva)

if len(activas) == 0:
    st.info("No hay reservas pendientes ni confirmadas.")
else:
    with st.container(border=True):
        elegida = st.selectbox("Reserva", activas, format_func=texto_reserva)
        es_pendiente = elegida["estado"] == "pendiente"

        izquierda, derecha = st.columns(2)
        with izquierda:
            st.caption("Solo las pendientes se pueden confirmar. Antes se revisa que sus noches sigan libres.")
            if st.button("Confirmar reserva", type="primary", icon=":material/check_circle:", disabled=not es_pendiente):
                exito, mensajes = reservas.confirmar_reserva(elegida["id"])
                estado_app.guardar_mensaje(exito, mensajes)
                estado_app.recargar_datos()
                st.rerun()
        with derecha:
            seguro = st.checkbox("Sí, quiero cancelar esta reserva (no se puede deshacer)")
            if st.button("Cancelar reserva", icon=":material/cancel:", disabled=not seguro):
                exito, mensajes = reservas.cancelar_reserva(elegida["id"])
                estado_app.guardar_mensaje(exito, mensajes)
                estado_app.recargar_datos()
                st.rerun()
