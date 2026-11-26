# paginas/pagina_registrar.py - Registrar reserva (mockup: Pantalla 4 · Registrar reserva).
#
# Se ingresa la cantidad de noches k. La fecha de salida (llegada + k) solo se muestra.
# El panel de la derecha revisa la disponibilidad mientras se completa el formulario;
# al guardar, reservas.crear_reserva vuelve a leer la tabla y valida todo de nuevo (O-22).

import streamlit as st

import configuracion
import estado_app
import matrices
import reservas

M = st.session_state["M"]
P = st.session_state["P"]
s = configuracion.CANTIDAD_SITIOS
n = configuracion.CANTIDAD_NOCHES
inicio = reservas.noche_a_fecha(1)
fin = reservas.noche_a_fecha(n)

st.caption("GESTIÓN")
st.title("Registrar reserva")
st.caption("Complete los datos. La disponibilidad se revisa antes de guardar.")

estado_app.mostrar_mensaje()

formulario, resumen = st.columns([3, 2])

with formulario:
    with st.container(border=True):
        st.subheader("1. Datos del cliente")
        nombre = st.text_input("Nombre completo *")
        telefono = st.text_input("Teléfono *", placeholder="912345678 o +56 9 1234 5678",
                                 help="Identifica al cliente: con él se sabe si es nuevo o recurrente.")

    with st.container(border=True):
        st.subheader("2. Unidad y fechas")
        sitio = st.selectbox("Unidad *", options=list(range(1, s + 1)), format_func=estado_app.etiqueta_unidad)
        columna1, columna2, columna3 = st.columns(3)
        fecha_llegada = columna1.date_input("Fecha de llegada *", value=inicio, min_value=inicio,
                                            max_value=fin, format="DD/MM/YYYY")
        noches = columna2.number_input("Cantidad de noches *", min_value=1, max_value=n, value=1, step=1)
        personas = columna3.number_input("Personas", min_value=1, value=2, step=1,
                                         help="Se registra, pero no se valida contra la capacidad (O-03).")
        estado = st.radio("Estado de la reserva *", ["pendiente", "confirmada"], horizontal=True,
                          format_func=str.capitalize,
                          help="Una pendiente bloquea la unidad hasta que se confirme o se cancele.")

a = reservas.fecha_a_noche(fecha_llegada)
salida = reservas.fecha_salida(fecha_llegada, noches)
nombre_unidad = reservas.nombre_sitio(sitio)

aviso_mostrado = ""      # para no repetir el mismo mensaje bajo el botón "Guardar"

with resumen:
    with st.container(border=True):
        st.subheader("Validación de disponibilidad")
        if a + noches - 1 > n:
            st.warning("La estadía termina después de la temporada. La última noche disponible es el "
                       + reservas.formatear_fecha(fin) + ".")
        else:
            conflicto = matrices.noches_en_conflicto(M, P, sitio, a, noches)
            if len(conflicto) > 0:
                aviso_mostrado = reservas.mensaje_conflicto(sitio, conflicto)
                st.error(aviso_mostrado)
            else:
                st.success(nombre_unidad + " disponible: sin cruces del " + reservas.formatear_fecha(fecha_llegada)
                           + " al " + reservas.formatear_fecha(salida) + ".")

    with st.container(border=True):
        st.subheader("Resumen de la reserva")
        if nombre.strip() == "":
            texto_cliente = "—"
        else:
            texto_cliente = nombre.strip()
        st.markdown("**Cliente:** " + texto_cliente)
        st.markdown("**Unidad:** " + estado_app.etiqueta_unidad(sitio))
        st.markdown("**Llegada:** " + estado_app.texto_fecha(fecha_llegada) + " (noche " + str(a) + ")")
        st.markdown("**Salida:** " + estado_app.texto_fecha(salida) + " *(calculada: llegada + k)*")
        if noches == 1:
            texto_noches = "1 noche"
        else:
            texto_noches = str(noches) + " noches"
        st.markdown("**Estadía:** " + texto_noches + " · " + str(personas) + " personas")
        st.markdown("**Estado:** " + estado)

        if st.button("Guardar reserva", type="primary", icon=":material/save:", use_container_width=True):
            exito, mensajes, id_reserva = reservas.crear_reserva(
                nombre, telefono, sitio, fecha_llegada, int(noches), int(personas), estado)
            if exito:
                estado_app.guardar_mensaje(exito, mensajes)
                estado_app.recargar_datos()
                st.rerun()
            else:
                for texto in mensajes:
                    if texto != aviso_mostrado:
                        st.error(texto)
                if aviso_mostrado != "":
                    st.error("No se guardó la reserva: revise el conflicto indicado arriba.")
