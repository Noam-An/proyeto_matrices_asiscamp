# pruebas/prueba_modelo.py
# Pruebas del modelo matemático con assert (sin pytest).
# Ejecutar desde la carpeta del proyecto:   python -m pruebas.prueba_modelo
#
# Si un assert falla, Python se detiene y muestra AssertionError con la línea del error.
# Si todo está bien, se imprime "OK" al final de cada prueba.

import numpy as np

import indicadores
import matrices


# ---------------------------------------------------------------------------
# Datos del caso de validación obligatorio (Etapa 2, pregunta 3)
# ---------------------------------------------------------------------------
t_caso = np.array([10000, 15000])
f_caso = np.array([1, 1.5, 1.5])
M_caso = np.array([[1, 0, 1],
                   [0, 1, 1]])


def casi_iguales(a, b):
    """Compara números decimales (evita problemas de redondeo como 0.1 + 0.2 = 0.30000000000000004)."""
    return np.allclose(a, b)


def verificar_propiedades(M, P, R):
    """Propiedades que siempre deben cumplirse (no son reglas nuevas del modelo):
    r_ij ≤ m_ij  y  ninguna celda con m_ij = 1 y p_ij = 1 a la vez (O-08)."""
    assert np.all(R <= M), "Hay una celda con r_ij = 1 y m_ij = 0"
    assert np.all(M + P <= 1), "Hay una celda confirmada y pendiente a la vez"


# ---------------------------------------------------------------------------
# Paso 1: numeración y creación de matrices
# ---------------------------------------------------------------------------
def prueba_numeracion():
    # Sitio 1 / noche 1 de la fórmula = índice 0 en NumPy.
    assert matrices.numero_a_indice(1) == 0
    assert matrices.numero_a_indice(3) == 2
    # Y al revés: índice 18 de NumPy = noche 19. Ida y vuelta devuelve el mismo número.
    assert matrices.indice_a_numero(18) == 19
    assert matrices.indice_a_numero(matrices.numero_a_indice(5)) == 5
    print("OK  numeración desde 1 <-> índice desde 0 (ida y vuelta)")


def prueba_crear_matrices():
    M = matrices.crear_matriz_vacia(2, 3)
    assert M.shape == (2, 3)       # 2 filas (sitios) y 3 columnas (noches)
    assert M.sum() == 0            # sin reservas: todas las celdas en 0
    print("OK  crear matriz vacía de s × n")


def prueba_noches_solicitadas():
    # Ejemplo de la Etapa 2, pregunta 1: a = 10, k = 3 -> {10, 11, 12}
    assert matrices.noches_solicitadas(10, 3) == [10, 11, 12]
    assert matrices.noches_solicitadas(1, 1) == [1]
    print("OK  N_solicitadas = {a, ..., a+k-1}")


def prueba_construir_M_del_caso_de_validacion():
    #   Sitio 1: noche 1 y noche 3   (dos reservas de 1 noche)
    #   Sitio 2: noches 2 y 3        (una reserva de 2 noches)
    M = matrices.crear_matriz_vacia(2, 3)
    matrices.marcar_noches(M, sitio=1, a=1, k=1, valor=1)
    matrices.marcar_noches(M, sitio=1, a=3, k=1, valor=1)
    matrices.marcar_noches(M, sitio=2, a=2, k=2, valor=1)
    assert np.array_equal(M, M_caso)
    print("OK  M construida con marcar_noches coincide con la Etapa 2")


# ---------------------------------------------------------------------------
# Paso 2: validación de disponibilidad
# ---------------------------------------------------------------------------
def prueba_disponibilidad_ejemplo_etapa_2():
    # Etapa 2, pregunta 2: el sitio 4 está ocupado las noches {10, 11, 12}.
    M = matrices.crear_matriz_vacia(5, 20)
    P = matrices.crear_matriz_vacia(5, 20)
    matrices.marcar_noches(M, sitio=4, a=10, k=3, valor=1)

    # Pide {12, 13}: la intersección es {12} -> conflicto.
    assert matrices.noches_en_conflicto(M, P, sitio=4, a=12, k=2) == [12]
    assert matrices.esta_disponible(M, P, sitio=4, a=12, k=2) == False

    # Pide {13, 14}: la intersección es vacía -> se acepta.
    assert matrices.noches_en_conflicto(M, P, sitio=4, a=13, k=2) == []
    assert matrices.esta_disponible(M, P, sitio=4, a=13, k=2) == True

    # El mismo pedido en otro sitio no tiene conflicto.
    assert matrices.esta_disponible(M, P, sitio=3, a=10, k=3) == True
    print("OK  disponibilidad: ejemplo de la Etapa 2 ({12} ≠ ∅ y {13,14} ∩ N_ocupadas = ∅)")


def prueba_pendiente_bloquea():
    # Una pendiente en P también bloquea la noche (N_ocupadas usa M o P).
    M = matrices.crear_matriz_vacia(2, 5)
    P = matrices.crear_matriz_vacia(2, 5)
    matrices.marcar_noches(P, sitio=1, a=2, k=2, valor=1)      # pendiente noches 2 y 3
    assert matrices.noches_en_conflicto(M, P, sitio=1, a=1, k=3) == [2, 3]
    print("OK  una pendiente (P) bloquea la disponibilidad")


def prueba_transicion_pendiente_a_confirmada():
    # Pendiente -> confirmada: p_ij = 0, m_ij = 1, r_ij = c (aquí c = 1)
    M = matrices.crear_matriz_vacia(2, 5)
    P = matrices.crear_matriz_vacia(2, 5)
    R = matrices.crear_matriz_vacia(2, 5)
    matrices.marcar_noches(P, sitio=2, a=1, k=3, valor=1)
    verificar_propiedades(M, P, R)

    matrices.marcar_noches(P, sitio=2, a=1, k=3, valor=0)
    matrices.marcar_noches(M, sitio=2, a=1, k=3, valor=1)
    matrices.marcar_noches(R, sitio=2, a=1, k=3, valor=1)
    assert P.sum() == 0 and M.sum() == 3 and R.sum() == 3
    verificar_propiedades(M, P, R)
    print("OK  transición pendiente -> confirmada mantiene r ≤ m y m + p ≤ 1")


def prueba_cumple_condiciones():
    # Matrices correctas: R solo donde M tiene 1, y P en noches distintas de M.
    M = np.array([[1, 0, 1],
                  [0, 1, 1]])
    P = np.array([[0, 1, 0],
                  [0, 0, 0]])
    R = np.array([[1, 0, 0],
                  [0, 0, 1]])
    assert matrices.cumple_condiciones(M, P, R) == (True, True)

    # r_ij = 1 donde m_ij = 0 (sitio 1, noche 2): no cumple r ≤ m.
    R_mala = np.array([[1, 1, 0],
                       [0, 0, 1]])
    assert matrices.cumple_condiciones(M, P, R_mala) == (False, True)

    # Noche confirmada y pendiente a la vez (sitio 1, noche 1): no cumple m + p ≤ 1.
    P_mala = np.array([[1, 0, 0],
                       [0, 0, 0]])
    assert matrices.cumple_condiciones(M, P_mala, R) == (True, False)
    print("OK  cumple_condiciones detecta r > m y m + p > 1")


# ---------------------------------------------------------------------------
# Pasos 3 a 6: indicadores con el caso de validación (Etapa 2, pregunta 3)
# ---------------------------------------------------------------------------
def prueba_ocupacion_diaria():
    o = indicadores.ocupacion_diaria(M_caso)
    assert casi_iguales(o, [0.5, 0.5, 1])                                  # resultado esperado
    assert casi_iguales(o, indicadores.ocupacion_diaria_con_for(M_caso))   # for = NumPy
    print("OK  o(j) = (0,5; 0,5; 1)")


def prueba_ocupacion_por_sitio():
    u = indicadores.ocupacion_por_sitio(M_caso)
    assert casi_iguales(u, [2 / 3, 2 / 3])                                 # cada sitio, 2 de 3 noches
    assert casi_iguales(u, indicadores.ocupacion_por_sitio_con_for(M_caso))
    assert casi_iguales(indicadores.ocupacion_temporada(M_caso), 4 / 6)    # 4 celdas ocupadas de 6
    print("OK  u(i) = (2/3; 2/3) y ocupación de la temporada = 4/6")


def prueba_ingreso_estimado():
    assert casi_iguales(indicadores.ingreso_por_noche(t_caso, M_caso), [10000, 15000, 25000])
    I = indicadores.ingreso_estimado(t_caso, M_caso, f_caso)
    assert casi_iguales(I, 70000)
    assert casi_iguales(I, indicadores.ingreso_estimado_con_for(t_caso, M_caso, f_caso))
    print("OK  tᵀ·M = (10.000; 15.000; 25.000) e I = 70.000")


def prueba_dimensiones_incorrectas():
    # f con 2 valores para 3 noches: debe detenerse con ValueError, no calcular.
    f_mala = np.array([1, 1.5])
    hubo_error = False
    try:
        indicadores.ingreso_estimado(t_caso, M_caso, f_mala)
    except ValueError:
        hubo_error = True
    assert hubo_error
    print("OK  I no se calcula si las dimensiones de t o f no coinciden")


def prueba_recurrentes_y_nuevos():
    # R de prueba (solo para esta prueba): sitio 1 recurrente la noche 1, sitio 2 la noche 3.
    R = np.array([[1, 0, 0],
                  [0, 0, 1]])
    P = matrices.crear_matriz_vacia(2, 3)
    verificar_propiedades(M_caso, P, R)

    p = indicadores.proporcion_recurrentes(M_caso, R)
    assert casi_iguales(p, [1, 0, 0.5])
    assert p == indicadores.proporcion_recurrentes_con_for(M_caso, R)
    assert casi_iguales(indicadores.proporcion_nuevos(p), [0, 1, 0.5])

    nuevos = indicadores.matriz_clientes_nuevos(M_caso, R)
    assert np.array_equal(nuevos, [[0, 0, 1],
                                   [0, 1, 0]])
    print("OK  p(j), 1 − p(j) y M − R")


def prueba_noche_sin_datos():
    # La noche 2 no tiene ocupación: p(2) no está definida -> None («Sin datos»), nunca 0.
    M = np.array([[1, 0, 1],
                  [1, 0, 0]])
    R = np.array([[1, 0, 1],
                  [0, 0, 0]])
    p = indicadores.proporcion_recurrentes(M, R)
    assert p[1] is None
    assert indicadores.proporcion_nuevos(p)[1] is None    # tampoco se muestra "100 % nuevos"
    assert casi_iguales(p[0], 0.5) and casi_iguales(p[2], 1)
    assert indicadores.proporcion_recurrentes_con_for(M, R)[1] is None
    print("OK  noche sin ocupación: p(j) = «Sin datos» (None), no 0")


prueba_numeracion()
prueba_crear_matrices()
prueba_noches_solicitadas()
prueba_construir_M_del_caso_de_validacion()
prueba_disponibilidad_ejemplo_etapa_2()
prueba_pendiente_bloquea()
prueba_transicion_pendiente_a_confirmada()
prueba_cumple_condiciones()
prueba_ocupacion_diaria()
prueba_ocupacion_por_sitio()
prueba_ingreso_estimado()
prueba_dimensiones_incorrectas()
prueba_recurrentes_y_nuevos()
prueba_noche_sin_datos()
print("Todas las pruebas pasaron.")
