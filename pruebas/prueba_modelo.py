# pruebas/prueba_modelo.py
# Pruebas del modelo matemático con assert (sin pytest).
# Ejecutar desde la carpeta del proyecto:   python -m pruebas.prueba_modelo
#
# Si un assert falla, Python se detiene y muestra AssertionError con la línea del error.
# Si todo está bien, se imprime "OK" al final de cada prueba.

import numpy as np

import matrices


def prueba_numeracion():
    # Sitio 1 / noche 1 de la fórmula = índice 0 en NumPy.
    assert matrices.numero_a_indice(1) == 0
    assert matrices.numero_a_indice(3) == 2
    print("OK  numeración desde 1 -> índice desde 0")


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
    # Caso de validación (Etapa 2, pregunta 3): M = [[1,0,1],[0,1,1]]
    #   Sitio 1: noche 1 y noche 3   (dos reservas de 1 noche)
    #   Sitio 2: noches 2 y 3        (una reserva de 2 noches)
    M = matrices.crear_matriz_vacia(2, 3)
    matrices.marcar_noches(M, sitio=1, a=1, k=1, valor=1)
    matrices.marcar_noches(M, sitio=1, a=3, k=1, valor=1)
    matrices.marcar_noches(M, sitio=2, a=2, k=2, valor=1)

    esperada = np.array([[1, 0, 1],
                         [0, 1, 1]])
    assert np.array_equal(M, esperada)
    print("OK  M construida con marcar_noches coincide con la Etapa 2")


prueba_numeracion()
prueba_crear_matrices()
prueba_noches_solicitadas()
prueba_construir_M_del_caso_de_validacion()
print("Todas las pruebas pasaron.")
