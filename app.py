# app.py - Punto de entrada de la aplicación:   streamlit run app.py
#
# Este archivo arma el menú lateral (st.navigation) y hace lo que comparten todas las páginas:
# configurar la página, cargar los datos en st.session_state y mostrar el menú.
# Cada página está en la carpeta paginas/.

import streamlit as st

import datos_simulados
import estado_app

st.set_page_config(page_title="ASISCAMP", page_icon="⛺", layout="wide")

# En la nube (Streamlit Community Cloud) la base se borra cada vez que la app se reinicia.
# Si la tabla está vacía, se cargan las reservas simuladas; si ya tiene reservas, no hace nada.
datos_simulados.cargar_datos_simulados()

estado_app.inicializar_estado()

paginas = [
    st.Page("paginas/pagina_panel.py", title="Panel principal", icon=":material/dashboard:", default=True),
    st.Page("paginas/pagina_reservas.py", title="Reservas", icon=":material/event_note:"),
    st.Page("paginas/pagina_registrar.py", title="Registrar reserva", icon=":material/add_circle:"),
    st.Page("paginas/pagina_disponibilidad.py", title="Disponibilidad", icon=":material/grid_view:"),
    st.Page("paginas/pagina_clientes.py", title="Clientes", icon=":material/group:"),
    st.Page("paginas/pagina_reportes.py", title="Reportes", icon=":material/bar_chart:"),
    st.Page("paginas/pagina_modelo.py", title="Modelo matemático", icon=":material/functions:"),
]

pagina_actual = st.navigation(paginas)
estado_app.mostrar_menu_lateral()
pagina_actual.run()
