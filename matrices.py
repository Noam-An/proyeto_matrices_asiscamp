# matrices.py
# Operaciones con las matrices del modelo (Etapa 2):
#   M: ocupación confirmada   (s × n), m_ij = 1 si el sitio i está confirmado la noche j
#   P: reservas pendientes    (s × n), p_ij = 1 si la noche j del sitio i está retenida
#   R: clientes recurrentes   (s × n), r_ij = 1 si la celda ocupada es de un cliente recurrente
#
# Este módulo NO usa Streamlit: recibe y devuelve datos de Python y arreglos de NumPy.

import numpy as np


# ---------------------------------------------------------------------------
# Conversión de numeración (ÚNICO lugar del proyecto donde se hace)
#
# Las fórmulas y la interfaz cuentan desde 1:  sitio 1, ..., s  y  noche 1, ..., n
# NumPy cuenta desde 0:                        fila 0, ..., s-1 y columna 0, ..., n-1
#
# Por eso, el sitio i de la fórmula está en la fila i - 1 de la matriz,
# y la noche j de la fórmula está en la columna j - 1.
# ---------------------------------------------------------------------------
def numero_a_indice(numero):
    """Convierte un número de sitio o de noche (desde 1) en un índice de NumPy (desde 0).

    Recibe: numero (int), por ejemplo el sitio 1 o la noche 3.
    Devuelve: el índice de NumPy (int), por ejemplo 0 o 2.
    """
    return numero - 1


def crear_matriz_vacia(s, n):
    """Crea una matriz de s filas (sitios) y n columnas (noches) llena de ceros.

    Se usa para crear M, P y R al comienzo: sin reservas, todas las celdas valen 0.
    Recibe: s (cantidad de sitios) y n (cantidad de noches).
    Devuelve: un arreglo de NumPy de tamaño s × n con enteros 0.
    """
    return np.zeros((s, n), dtype=int)


def noches_solicitadas(a, k):
    """Calcula N_solicitadas = {a, a+1, ..., a+k-1} (Etapa 2, pregunta 1).

    Recibe: a (noche de llegada, desde 1) y k (cantidad de noches).
    Devuelve: una lista con los números de noche (desde 1).
    Ejemplo: a = 10, k = 3  ->  [10, 11, 12]
    """
    noches = []
    for j in range(a, a + k):     # range llega hasta a + k - 1 (el último no se incluye)
        noches.append(j)
    return noches


def marcar_noches(matriz, sitio, a, k, valor):
    """Escribe 'valor' en las celdas del sitio para cada noche de N_solicitadas.

    Ejemplos de uso (tabla de transiciones de la Etapa 2):
      marcar_noches(M, sitio, a, k, 1)  -> confirmar: m_ij = 1
      marcar_noches(P, sitio, a, k, 1)  -> pendiente: p_ij = 1
      marcar_noches(P, sitio, a, k, 0)  -> liberar una pendiente: p_ij = 0
      marcar_noches(R, sitio, a, k, c)  -> tipo de cliente: r_ij = c

    Recibe: la matriz, el sitio (desde 1), a y k, y el valor (0 o 1).
    Devuelve: nada. Modifica la matriz que recibe.
    """
    i = numero_a_indice(sitio)
    for j in noches_solicitadas(a, k):
        matriz[i, numero_a_indice(j)] = valor
