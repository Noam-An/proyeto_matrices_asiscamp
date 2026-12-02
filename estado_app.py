# estado_app.py
# Funciones de la INTERFAZ que comparten todas las páginas (este módulo sí usa Streamlit).
#
# st.session_state es un diccionario que sobrevive entre clics (Streamlit vuelve a ejecutar
# el script completo en cada interacción). Ahí se guardan la lista de reservas y M, P, R.

import streamlit as st

import configuracion
import matrices
import reservas

DIAS_SEMANA = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]

# Colores de estado (DISENO.md): (texto, fondo) para etiquetas y color de celda del calendario.
COLOR_ETIQUETA = {
    "confirmada": ("#B9362F", "#FBE4E2"),
    "pendiente": ("#9A6A00", "#FCF0CF"),
    "cancelada": ("#8A948E", "#F0F0EE"),
}
CELDA_DISPONIBLE = "background-color: #C4E7D1; color: #1B2620"
CELDA_CONFIRMADA = "background-color: #CF4740; color: #FFFFFF; font-weight: 600"
CELDA_PENDIENTE = "background-color: #EFBC3F; color: #1B2620; font-weight: 600"

# Celdas con 1 en la página «Modelo matemático»: un solo color (el verde de las barras).
CELDA_UNO = "background-color: #3A7455; color: #FFFFFF; font-weight: 600"

# Colores de la clasificación de clientes (página Clientes).
ESTILO_CLASIFICACION = {
    "Recurrente": "color: #A9741F; background-color: #F5EAD5; font-weight: 600",   # accent/ochre
    "Nuevo": "color: #24804B; background-color: #E0F2E7; font-weight: 600",        # verde de estado
}
ESTILO_SIN_CLASIFICACION = "color: #8A948E"                                         # text/muted

COLOR_BARRAS = "#3A7455"        # brand/forest-600
COLOR_RECURRENTES = "#A9741F"   # accent/ochre-600


# ---------------------------------------------------------------------------
# Datos en st.session_state
# ---------------------------------------------------------------------------
def recargar_datos():
    """Lee la tabla y reconstruye M, P y R (reservas.cargar_matrices) y los guarda en la sesión.

    Se llama al abrir la app y después de CADA cambio (crear, confirmar, cancelar),
    para que las matrices de la pantalla siempre coincidan con la tabla.
    """
    lista, M, P, R = reservas.cargar_matrices()
    st.session_state["reservas"] = lista
    st.session_state["M"] = M
    st.session_state["P"] = P
    st.session_state["R"] = R


def inicializar_estado():
    """Solo la primera vez (cuando "M" todavía no está en la sesión) carga los datos."""
    if "M" not in st.session_state:
        recargar_datos()


def guardar_mensaje(exito, mensajes):
    """Guarda un mensaje para mostrarlo después de st.rerun() (que vuelve a dibujar la página)."""
    st.session_state["mensaje"] = (exito, mensajes)


def mostrar_mensaje():
    """Muestra el mensaje guardado (verde si salió bien, rojo si no) y lo borra de la sesión."""
    if "mensaje" in st.session_state:
        exito, mensajes = st.session_state["mensaje"]
        for texto in mensajes:
            if exito:
                st.success(texto)
            else:
                st.error(texto)
        del st.session_state["mensaje"]


# ---------------------------------------------------------------------------
# Formatos para mostrar
# ---------------------------------------------------------------------------
# IMPORTANTE: Python escribe los números en formato de EE. UU.:
#     f"{2610000:,}"  -> "2,610,000"   (comas para los miles)
#     f"{44.2:.1f}"   -> "44.2"        (punto decimal)
# En Chile es al revés ($2.610.000 y 44,2 %). Por eso estas dos funciones cambian
# comas por puntos (o el punto por coma) con .replace. TODA la app usa solo estas
# dos funciones para mostrar dinero y porcentajes.

def formato_pesos(valor):
    """2610000 -> "$2.610.000" (formato chileno).

    f"{numero:,}" separa los miles con COMAS ("2,610,000"); luego se cambian las comas por puntos.
    """
    texto = f"{round(valor):,}"
    return "$" + texto.replace(",", ".")


def formato_porcentaje(proporcion, decimales=1):
    """0.442 -> "44,2 %"; con decimales=0: 0.6 -> "60 %" (formato chileno).

    f"{x:.1f}" deja 1 decimal con PUNTO ("44.2"); luego el punto se cambia por coma.
    """
    if decimales == 0:
        texto = f"{proporcion * 100:.0f}"
    else:
        texto = f"{proporcion * 100:.1f}"
    return texto.replace(".", ",") + " %"


def texto_fecha(fecha):
    """date(2027, 1, 8) -> "vie 08-01-2027"."""
    return DIAS_SEMANA[fecha.weekday()] + " " + reservas.formatear_fecha(fecha)


def etiqueta_noche(noche):
    """Texto para elegir una noche: "Noche 8 · vie 08-01-2027"."""
    return "Noche " + str(noche) + " · " + texto_fecha(reservas.noche_a_fecha(noche))


def etiqueta_corta_noche(noche):
    """Etiqueta del eje de los gráficos: "08" (con cero adelante, para que se ordenen bien)."""
    return f"{noche:02d}"


def etiqueta_unidad(sitio):
    """Texto para elegir una unidad: "S-02 · Sitio · $15.000 por noche"."""
    posicion = matrices.numero_a_indice(sitio)    # las listas de configuracion.py empiezan en la posición 0
    return (configuracion.NOMBRES_SITIOS[posicion] + " · " + configuracion.TIPOS_SITIOS[posicion]
            + " · " + formato_pesos(configuracion.TARIFAS[posicion]) + " por noche")


def estilo_estado(estado):
    """CSS de una celda de la columna «Estado» (lo usa Styler.map en las tablas)."""
    if estado in COLOR_ETIQUETA:
        texto, fondo = COLOR_ETIQUETA[estado]
        return "color: " + texto + "; background-color: " + fondo + "; font-weight: 600"
    return ""


def estilo_celda_binaria(valor):
    """CSS de una celda de una matriz de 0 y 1: verde si vale 1, sin color si vale 0.

    Se usa con tabla.style.map(estilo_celda_binaria): pandas la llama con el valor de cada celda.
    """
    if valor == 1:
        return CELDA_UNO
    return ""


def estilo_clasificacion(clasificacion):
    """CSS de una celda de la columna «Clasificación» de la página Clientes."""
    if clasificacion in ESTILO_CLASIFICACION:
        return ESTILO_CLASIFICACION[clasificacion]
    return ESTILO_SIN_CLASIFICACION


def texto_tipo_cliente(tipo_cliente):
    """0 -> "Nuevo", 1 -> "Recurrente", None (pendiente) -> "—"."""
    if tipo_cliente == 1:
        return "Recurrente"
    if tipo_cliente == 0:
        return "Nuevo"
    return "—"


def fila_de_reserva(reserva):
    """Convierte una reserva (diccionario de la tabla) en una fila legible para st.dataframe."""
    llegada = reservas.noche_a_fecha(reserva["noche_llegada"])
    salida = reservas.fecha_salida(llegada, reserva["noches"])
    return {
        "N°": reserva["id"],
        "Cliente": reserva["nombre"],
        "Teléfono": reserva["telefono"],
        "Unidad": reservas.nombre_sitio(reserva["sitio"]),
        "Llegada": texto_fecha(llegada),
        "Salida": texto_fecha(salida),
        "Noches": reserva["noches"],
        "Personas": reserva["personas"],
        "Estado": reserva["estado"],
        "Tipo de cliente": texto_tipo_cliente(reserva["tipo_cliente"]),
        "Registrada": reserva["fecha_creacion"],
    }


# ---------------------------------------------------------------------------
# Menú lateral
# ---------------------------------------------------------------------------
def mostrar_menu_lateral():
    inicio = reservas.noche_a_fecha(1)
    fin = reservas.noche_a_fecha(configuracion.CANTIDAD_NOCHES)
    with st.sidebar:
        st.markdown("### ⛺ ASISCAMP")
        st.markdown("**" + configuracion.NOMBRE_CAMPING + "**")
        st.caption("Temporada " + configuracion.NOMBRE_TEMPORADA + ": " + reservas.formatear_fecha(inicio) + " al " + reservas.formatear_fecha(fin)
                   + " · " + str(configuracion.CANTIDAD_NOCHES) + " noches")

        # «Actualizar datos»: vuelve a leer la tabla por si otra persona cambió algo
        # en otra pestaña (O-22). Va al final, dentro de un desplegable cerrado y como
        # botón pequeño (type="tertiary": sin borde ni fondo).
        st.divider()
        with st.expander("Opciones", icon=":material/settings:", expanded=False):
            if st.button("Actualizar datos", icon=":material/refresh:", type="tertiary"):
                recargar_datos()
                st.session_state["datos_actualizados"] = True
                st.rerun()

    # El aviso se muestra en la ejecución SIGUIENTE al clic (st.rerun borra lo dibujado antes).
    if st.session_state.get("datos_actualizados", False):
        st.toast("Datos actualizados: " + str(len(st.session_state["reservas"])) + " reservas en la tabla.",
                 icon=":material/check_circle:")
        st.session_state["datos_actualizados"] = False
