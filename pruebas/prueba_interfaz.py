# pruebas/prueba_interfaz.py
# Pruebas de la INTERFAZ con AppTest (incluido en Streamlit) y de los formatos chilenos.
# Ejecutar desde la carpeta del proyecto:   python -m pruebas.prueba_interfaz
#
# ¿Qué es AppTest? Ejecuta la app de Streamlit SIN abrir el navegador, y permite
# "hacer clic" y "escribir" desde Python. Ejemplo mínimo:
#
#     from streamlit.testing.v1 import AppTest
#     at = AppTest.from_file("app.py").run()          # abre la app (sin navegador)
#     print(at.title[0].value)                        # lee el primer título de la página
#     at.text_input[0].input("Ana").run()             # escribe en el primer campo de texto
#     at.button[0].click().run()                      # hace clic en el primer botón
#     assert len(at.exception) == 0                   # la página no tuvo errores
#
# Cada .run() equivale a una re-ejecución de Streamlit (lo que pasa en cada clic real).

import os

# 1) Usar una base de datos de PRUEBA, para no tocar la base real.
#    Las funciones de base_datos.py y reservas.py reciben ruta=None y resuelven la ruta
#    AL LLAMARSE (base_datos.conectar lee configuracion.RUTA_BASE_DATOS en ese momento).
#    Por eso basta con cambiarla aquí; se hace al inicio del archivo solo por seguridad,
#    antes de que se ejecute cualquier prueba.
import configuracion

configuracion.RUTA_BASE_DATOS = "datos/prueba_interfaz.db"

from datetime import date

import numpy as np
from streamlit.testing.v1 import AppTest

import datos_simulados
import estado_app
import indicadores
import reservas

# AppTest busca el archivo DESDE LA CARPETA DE ESTE ARCHIVO (pruebas/), no desde donde se
# ejecuta el comando. Por eso "../app.py": subir a la carpeta del proyecto y abrir app.py.
# (La app, a su vez, usa rutas como "datos/..." y "paginas/...", por lo que las pruebas
# se ejecutan desde la carpeta del proyecto:  python -m pruebas.todas)
RUTA_APP = "../app.py"
PAGINAS = ["paginas/pagina_panel.py", "paginas/pagina_reservas.py", "paginas/pagina_registrar.py",
           "paginas/pagina_disponibilidad.py", "paginas/pagina_clientes.py", "paginas/pagina_reportes.py",
           "paginas/pagina_modelo.py"]


def base_con_datos_simulados():
    """Deja la base de prueba con las 36 reservas simuladas."""
    if os.path.exists(configuracion.RUTA_BASE_DATOS):
        os.remove(configuracion.RUTA_BASE_DATOS)
    datos_simulados.cargar_datos_simulados()


def abrir_app():
    """Abre la app como si fuera la primera vez (sesión nueva)."""
    return AppTest.from_file(RUTA_APP, default_timeout=60).run()


def boton(at, texto):
    """Busca un botón por su texto."""
    for b in at.button:
        if b.label == texto:
            return b
    raise ValueError("No se encontró el botón: " + texto)


def textos(elementos):
    resultado = []
    for elemento in elementos:
        resultado.append(elemento.value)
    return resultado


def metrica(at, etiqueta):
    for m in at.metric:
        if m.label == etiqueta:
            return m.value
    raise ValueError("No se encontró la métrica: " + etiqueta)


# ---------------------------------------------------------------------------
# Formatos chilenos (una sola función para cada uno, en estado_app.py)
# ---------------------------------------------------------------------------
def prueba_formatos():
    # Python, por sí solo, usa el formato de EE. UU.:
    assert f"{2610000:,}" == "2,610,000"
    assert f"{44.2:.1f}" == "44.2"
    # Las funciones de la app lo pasan al formato chileno:
    assert estado_app.formato_pesos(2610000) == "$2.610.000"
    assert estado_app.formato_pesos(70000) == "$70.000"
    assert estado_app.formato_pesos(2610000.0) == "$2.610.000"      # I viene como decimal desde NumPy
    assert estado_app.formato_porcentaje(0.442) == "44,2 %"
    assert estado_app.formato_porcentaje(1) == "100,0 %"
    assert estado_app.formato_porcentaje(0.6, decimales=0) == "60 %"
    print("OK  formato chileno: $2.610.000 y 44,2 % (comas y puntos intercambiados)")


# ---------------------------------------------------------------------------
# Todas las páginas cargan sin errores
# ---------------------------------------------------------------------------
def prueba_todas_las_paginas_cargan():
    base_con_datos_simulados()
    at = abrir_app()
    for pagina in PAGINAS:
        at.switch_page(pagina).run()
        assert len(at.exception) == 0, pagina + ": " + str(textos(at.exception))
        assert len(at.title) == 1
    print("OK  las 7 páginas cargan sin errores")


def prueba_panel_muestra_indicadores_del_modelo():
    base_con_datos_simulados()
    at = abrir_app()
    lista, M, P, R = reservas.cargar_matrices()
    I = indicadores.ingreso_estimado(np.array(configuracion.TARIFAS), M, np.array(configuracion.FACTORES))

    # La pantalla muestra exactamente lo que calcula el modelo (solo confirmadas).
    assert metrica(at, "Ingreso estimado mensual") == estado_app.formato_pesos(I) == "$2.610.000"
    assert metrica(at, "Ocupación de la temporada") == "44,2 %"
    assert metrica(at, "Reservas confirmadas") == "30"
    assert metrica(at, "Reservas pendientes") == "3"
    # Noche 1: 6 confirmadas, 0 pendientes, 4 disponibles (s = 10).
    assert metrica(at, "Ocupadas (confirmadas)") == "6"
    assert metrica(at, "Disponibles") == "4"

    # Mes completo: suma todas las celdas (noches-unidad). Ocupadas / (s × n) = ocupación de la temporada.
    at.selectbox[0].set_value(0).run()
    s = configuracion.CANTIDAD_SITIOS
    n = configuracion.CANTIDAD_NOCHES
    assert metrica(at, "Noches-unidad totales") == str(s * n) == "310"
    assert metrica(at, "Noches-unidad ocupadas") == str(int(M.sum()))
    assert metrica(at, "Noches-unidad retenidas") == str(int(P.sum()))
    assert int(M.sum()) + int(P.sum()) + int(metrica(at, "Noches-unidad disponibles")) == s * n
    assert abs(M.sum() / (s * n) - indicadores.ocupacion_temporada(M)) < 1e-9
    print("OK  panel: I = $2.610.000 y 44,2 % (iguales al modelo); «Mes completo» suma noches-unidad")


def prueba_reportes_sin_datos():
    base_con_datos_simulados()
    at = abrir_app()
    at.switch_page("paginas/pagina_reportes.py").run()
    avisos = " ".join(textos(at.info))
    assert "Sin datos" in avisos and "noche 19" in avisos and "noche 20" in avisos
    assert metrica(at, "Noches sin ocupación") == "2"
    print("OK  reportes: noches 19 y 20 aparecen como «Sin datos»")


def prueba_pagina_modelo():
    base_con_datos_simulados()
    at = abrir_app()
    at.switch_page("paginas/pagina_modelo.py").run()

    nombres_pestanas = []
    for pestana in at.tabs:
        nombres_pestanas.append(pestana.label)
    assert nombres_pestanas == ["M", "P", "R", "M − R"]
    assert len(at.dataframe) == 4                            # una matriz por pestaña

    textos_markdown = " ".join(textos(at.markdown))
    assert "Celdas con 1: 137 de 310" in textos_markdown     # M
    assert "Celdas con 1: 9 de 310" in textos_markdown       # P
    assert "Celdas con 1: 43 de 310" in textos_markdown      # R
    assert "Celdas con 1: 94 de 310" in textos_markdown      # M − R = 137 − 43
    # Los mensajes verdes (st.success) deben decir exactamente estos textos.
    assert textos(at.success) == ["r_ij ≤ m_ij en todas las celdas", "m_ij + p_ij ≤ 1 en todas las celdas"]
    assert len(at.error) == 0
    print("OK  página Modelo matemático: M, P, R y M − R con sus sumas y las dos condiciones")


def prueba_boton_actualizar_datos():
    # Otra pestaña (otra sesión) guarda una reserva directo en la tabla.
    base_con_datos_simulados()
    at = abrir_app()
    assert len(at.session_state["reservas"]) == 36
    exito, mensajes, id_reserva = reservas.crear_reserva("Otra Pestaña", "911111111", 5,
                                                         date(2027, 1, 19), 1, 2, "confirmada")
    assert exito
    at.run()
    assert len(at.session_state["reservas"]) == 36          # esta sesión todavía no lo sabe

    boton_actualizar = None
    for b in at.sidebar.button:
        if b.label == "Actualizar datos":
            boton_actualizar = b
    boton_actualizar.click().run()
    assert len(at.session_state["reservas"]) == 37          # ahora sí: volvió a leer la tabla
    assert at.session_state["M"][4, 18] == 1                # S-05, noche 19
    assert "Datos actualizados: 37 reservas" in at.toast[0].value
    print("OK  botón «Actualizar datos»: lee los cambios de otra pestaña y avisa")


# ---------------------------------------------------------------------------
# Acciones: registrar, conflicto, confirmar, cancelar y persistencia
# ---------------------------------------------------------------------------
def prueba_registrar_y_conflicto_desde_la_interfaz():
    base_con_datos_simulados()
    at = abrir_app()
    at.switch_page("paginas/pagina_registrar.py").run()

    at.text_input[0].input("Camila Rojas Fuentes")
    at.text_input[1].input("+56 9 1234 5601")             # copiado como en WhatsApp
    at.selectbox[0].set_value(5)                           # S-05
    at.date_input[0].set_value(date(2027, 1, 22))
    at.number_input[0].set_value(2)
    at.radio[0].set_value("confirmada")
    at.run()
    assert "S-05 disponible" in textos(at.success)[0]

    boton(at, "Guardar reserva").click().run()
    assert "Reserva N° 37 registrada" in textos(at.success)[0]
    assert len(at.session_state["reservas"]) == 37
    assert at.session_state["reservas"][-1]["tipo_cliente"] == 1          # Camila ya tenía confirmadas

    # Después de guardar, el formulario queda limpio (no arrastra la reserva anterior).
    assert at.text_input[0].value == "" and at.text_input[1].value == ""
    assert at.selectbox[0].value == 1 and at.number_input[0].value == 1
    assert at.radio[0].value == "pendiente"

    # Misma unidad y noches: la vista previa y el botón informan el conflicto; no se guarda.
    at.text_input[0].input("Camila Rojas Fuentes")
    at.text_input[1].input("+56 9 1234 5601")
    at.selectbox[0].set_value(5)
    at.date_input[0].set_value(date(2027, 1, 22))
    at.number_input[0].set_value(2)
    at.run()
    boton(at, "Guardar reserva").click().run()
    errores = " ".join(textos(at.error))
    assert "Conflicto" in errores and "noche 22 (22-01-2027)" in errores
    assert len(at.session_state["reservas"]) == 37
    print("OK  registrar desde el formulario y rechazo de la doble reserva")


def prueba_confirmar_y_cancelar_desde_la_interfaz():
    base_con_datos_simulados()
    at = abrir_app()
    at.switch_page("paginas/pagina_reservas.py").run()

    # La lista empieza por las pendientes: la primera es la N° 23 (Josefa).
    primera = at.selectbox[0].value
    assert primera["estado"] == "pendiente"
    boton(at, "Confirmar reserva").click().run()
    assert textos(at.success) == ["Reserva N° " + str(primera["id"]) + " confirmada. Cliente recurrente."]

    # Cancelar exige marcar la casilla.
    assert boton(at, "Cancelar reserva").disabled
    at.checkbox[0].check().run()
    elegida = at.selectbox[0].value
    boton(at, "Cancelar reserva").click().run()
    assert "cancelada" in textos(at.success)[0]

    estados = {}
    for reserva in at.session_state["reservas"]:
        estados[reserva["id"]] = reserva["estado"]
    assert estados[primera["id"]] == "confirmada" and estados[elegida["id"]] == "cancelada"
    assert len(at.session_state["reservas"]) == 36                       # nada se borra
    print("OK  confirmar y cancelar desde la tabla de reservas")


def prueba_persistencia_al_reabrir():
    base_con_datos_simulados()
    at = abrir_app()
    at.switch_page("paginas/pagina_registrar.py").run()
    at.text_input[0].input("Pedro Soto")
    at.text_input[1].input("987654321")
    at.selectbox[0].set_value(5)
    at.date_input[0].set_value(date(2027, 1, 19))
    at.number_input[0].set_value(2)
    at.radio[0].set_value("confirmada")
    at.run()
    boton(at, "Guardar reserva").click().run()

    # "Cerrar y abrir la app": una sesión NUEVA lee todo desde SQLite.
    at_nueva = abrir_app()
    lista = at_nueva.session_state["reservas"]
    M = at_nueva.session_state["M"]
    assert len(lista) == 37 and lista[-1]["nombre"] == "Pedro Soto"
    assert M[4, 18] == 1 and M[4, 19] == 1                  # S-05 (fila 4), noches 19 y 20 (columnas 18 y 19)
    lista_bd, M_bd, P_bd, R_bd = reservas.cargar_matrices()
    assert np.array_equal(M, M_bd)                           # matrices de la app = matrices desde la tabla
    print("OK  persistencia: al reabrir la app la reserva sigue y M coincide con la tabla")


prueba_formatos()
prueba_todas_las_paginas_cargan()
prueba_panel_muestra_indicadores_del_modelo()
prueba_reportes_sin_datos()
prueba_pagina_modelo()
prueba_registrar_y_conflicto_desde_la_interfaz()
prueba_boton_actualizar_datos()
prueba_confirmar_y_cancelar_desde_la_interfaz()
prueba_persistencia_al_reabrir()

os.remove(configuracion.RUTA_BASE_DATOS)
print("Todas las pruebas pasaron.")
