# matrices.py
# Operaciones con las matrices del modelo (Etapa 2):
#   M: ocupación confirmada   (s × n), m_ij = 1 si el sitio i está confirmado la noche j
#   P: reservas pendientes    (s × n), p_ij = 1 si la noche j del sitio i está retenida
#   R: clientes recurrentes   (s × n), r_ij = 1 si la celda ocupada es de un cliente recurrente
#
# Este módulo NO usa Streamlit: recibe y devuelve datos de Python y arreglos de NumPy.

import numpy as np


# ---------------------------------------------------------------------------
# Conversión de numeración (ÚNICO lugar del proyecto donde se hace):
#   numero_a_indice(numero) = numero − 1   y   indice_a_numero(indice) = indice + 1
# (Las restas de días en fechas, como "inicio + (j − 1) días", no son índices de arreglos.)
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


def indice_a_numero(indice):
    """Lo inverso: convierte un índice de NumPy (desde 0) en un número de sitio o noche (desde 1).

    Se usa para MOSTRAR resultados: la posición 18 de un vector de noches es la noche 19.
    Recibe: indice (int), por ejemplo 18.
    Devuelve: el número desde 1 (int), por ejemplo 19.
    """
    return indice + 1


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


# ---------------------------------------------------------------------------
# Validación de disponibilidad (Etapa 2, pregunta 2)
#
#   N_ocupadas = {j : m_ij = 1 o p_ij = 1}
#   La reserva se acepta solo si  N_solicitadas ∩ N_ocupadas = ∅
# ---------------------------------------------------------------------------
def noches_ocupadas(M, P, sitio):
    """Calcula N_ocupadas del sitio: noches confirmadas (M) o retenidas por pendientes (P).

    Recibe: las matrices M y P, y el sitio (desde 1).
    Devuelve: una lista con los números de noche ocupados (desde 1).
    """
    i = numero_a_indice(sitio)
    n = M.shape[1]                       # cantidad de columnas = noches de la temporada
    ocupadas = []
    for j in range(1, n + 1):            # j recorre las noches 1, 2, ..., n
        columna = numero_a_indice(j)
        if M[i, columna] == 1 or P[i, columna] == 1:
            ocupadas.append(j)
    return ocupadas


def noches_en_conflicto(M, P, sitio, a, k):
    """Calcula N_solicitadas ∩ N_ocupadas para el sitio.

    Usa conjuntos de Python (set): el operador & es la intersección (∩).
    Recibe: M, P, el sitio (desde 1), a y k.
    Devuelve: una lista ordenada con las noches en conflicto (desde 1).
              Si la lista está vacía, la intersección es ∅ y la reserva se puede aceptar.
    """
    solicitadas = set(noches_solicitadas(a, k))
    ocupadas = set(noches_ocupadas(M, P, sitio))
    conflicto = solicitadas & ocupadas
    return sorted(conflicto)


def cumple_condiciones(M, P, R):
    """Revisa las dos condiciones que siempre deben cumplir las matrices del modelo.

      r_ij ≤ m_ij        (Etapa 2): R solo marca celdas que están confirmadas en M.
      m_ij + p_ij ≤ 1    (O-08): ninguna noche está confirmada y pendiente a la vez.

    Recibe: las matrices M, P y R (s × n).
    Devuelve: dos valores booleanos (True o False): primero si se cumple r_ij ≤ m_ij
              en todas las celdas, y después si se cumple m_ij + p_ij ≤ 1 en todas las celdas.
    """
    # R <= M compara celda por celda y da una matriz del mismo tamaño con True o False.
    # .all() devuelve True solo si TODAS sus celdas son True (si una sola es False, da False).
    # bool(...) lo deja como un True/False normal de Python.
    r_menor_o_igual_m = bool((R <= M).all())
    m_mas_p_hasta_1 = bool((M + P <= 1).all())
    return r_menor_o_igual_m, m_mas_p_hasta_1


def esta_disponible(M, P, sitio, a, k):
    """Devuelve True si N_solicitadas ∩ N_ocupadas = ∅ (no hay conflicto), y False si no."""
    return len(noches_en_conflicto(M, P, sitio, a, k)) == 0
