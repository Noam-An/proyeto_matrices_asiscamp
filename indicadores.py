# indicadores.py
# Indicadores del modelo (Etapa 2, pregunta 3). Las fórmulas NO se modifican.
#
# Cada sumatoria aparece dos veces:
#   1) "..._con_for": la fórmula escrita paso a paso con ciclos for (para entenderla).
#   2) La versión con NumPy: la que usa la app (más corta y más rápida).
# Las pruebas comprueban que ambas dan el mismo resultado.
#
# Este módulo NO usa Streamlit ni pandas: recibe y devuelve arreglos de NumPy.

import numpy as np


# ---------------------------------------------------------------------------
# A. Ocupación diaria:  o(j) = (1/s) · Σ_{i=1}^{s} m_ij
#    Para cada noche j (columna), suma los sitios ocupados y divide por s.
# ---------------------------------------------------------------------------
def ocupacion_diaria_con_for(M):
    s = M.shape[0]                 # filas = sitios
    n = M.shape[1]                 # columnas = noches
    resultado = []
    for j in range(n):             # recorre las columnas (índices de NumPy, desde 0)
        suma = 0
        for i in range(s):         # Σ_{i=1}^{s} m_ij : recorre las filas de la columna j
            suma = suma + M[i, j]
        resultado.append(suma / s)
    return np.array(resultado)


def ocupacion_diaria(M):
    """o(j) para todas las noches.

    Recibe: M (s × n).
    Devuelve: un vector de n valores entre 0 y 1 (posición 0 = noche 1).
    M.sum(axis=0) suma "hacia abajo": una suma por cada columna = Σ_i m_ij.
    """
    s = M.shape[0]
    return M.sum(axis=0) / s


# ---------------------------------------------------------------------------
# B. Ocupación por sitio:  u(i) = (1/n) · Σ_{j=1}^{n} m_ij
#    Para cada sitio i (fila), suma las noches ocupadas y divide por n.
# ---------------------------------------------------------------------------
def ocupacion_por_sitio_con_for(M):
    s = M.shape[0]
    n = M.shape[1]
    resultado = []
    for i in range(s):             # recorre las filas
        suma = 0
        for j in range(n):         # Σ_{j=1}^{n} m_ij : recorre las columnas de la fila i
            suma = suma + M[i, j]
        resultado.append(suma / n)
    return np.array(resultado)


def ocupacion_por_sitio(M):
    """u(i) para todos los sitios.

    Recibe: M (s × n).
    Devuelve: un vector de s valores entre 0 y 1 (posición 0 = sitio 1).
    M.sum(axis=1) suma "hacia el lado": una suma por cada fila = Σ_j m_ij.
    """
    n = M.shape[1]
    return M.sum(axis=1) / n


def ocupacion_temporada(M):
    """Porcentaje de ocupación de la temporada (indicador del panel, ver O-23).

    Es el promedio de todos los valores de M, que es igual al promedio de o(j).
    Devuelve: un número entre 0 y 1.
    """
    return M.mean()


# ---------------------------------------------------------------------------
# C. Ingreso estimado:  I = tᵀ · M · f
#    t: tarifas por sitio (tamaño s), f: factores por noche (tamaño n).
#    Dimensiones: (1 × s) · (s × n) · (n × 1) = 1 × 1  -> un solo número.
#    Es la suma de t_i · m_ij · f_j sobre todas las celdas.
# ---------------------------------------------------------------------------
def comprobar_dimensiones(t, M, f):
    """Verifica que t tenga s valores y f tenga n valores antes de multiplicar.

    Si no coinciden, se detiene con un mensaje claro (raise ValueError),
    en vez de entregar un resultado equivocado o un error difícil de entender.
    """
    s = M.shape[0]
    n = M.shape[1]
    if len(t) != s:
        raise ValueError("t debe tener " + str(s) + " valores (uno por sitio), pero tiene " + str(len(t)))
    if len(f) != n:
        raise ValueError("f debe tener " + str(n) + " valores (uno por noche), pero tiene " + str(len(f)))


def ingreso_estimado_con_for(t, M, f):
    comprobar_dimensiones(t, M, f)
    s = M.shape[0]
    n = M.shape[1]
    total = 0
    for i in range(s):
        for j in range(n):
            total = total + t[i] * M[i, j] * f[j]   # solo suman las celdas con m_ij = 1
    return total


def ingreso_por_noche(t, M):
    """Calcula tᵀ · M: el ingreso base de cada noche (sin el factor f).

    El operador @ es la multiplicación de matrices de NumPy.
    Devuelve: un vector de n valores.
    """
    return t @ M


def ingreso_estimado(t, M, f):
    """I = tᵀ · M · f: ingreso estimado de las reservas confirmadas.

    Recibe: t (tamaño s), M (s × n) y f (tamaño n), como arreglos de NumPy.
    Devuelve: un número (el ingreso total).
    """
    comprobar_dimensiones(t, M, f)
    return ingreso_por_noche(t, M) @ f


# ---------------------------------------------------------------------------
# D. Proporción de clientes recurrentes:  p(j) = Σ_i r_ij / Σ_i m_ij
#    Si Σ_i m_ij = 0 (noche sin ocupación), p(j) NO está definida:
#    se devuelve None y la interfaz muestra «Sin datos».
#    No se reemplaza por 0, porque entonces 1 − p(j) = 1 diría "100 % nuevos" (O-20).
# ---------------------------------------------------------------------------
def proporcion_recurrentes_con_for(M, R):
    s = M.shape[0]
    n = M.shape[1]
    resultado = []
    for j in range(n):
        recurrentes = 0
        ocupados = 0
        for i in range(s):
            recurrentes = recurrentes + R[i, j]
            ocupados = ocupados + M[i, j]
        if ocupados == 0:
            resultado.append(None)            # «Sin datos»
        else:
            resultado.append(recurrentes / ocupados)
    return resultado


def proporcion_recurrentes(M, R):
    """p(j) para todas las noches.

    Recibe: M y R (s × n).
    Devuelve: una lista de n valores; cada uno es un número entre 0 y 1, o None si no hay datos.
    Las dos sumatorias se hacen con NumPy; la división se hace noche por noche
    para poder revisar el caso "sin datos" con un if.
    """
    recurrentes = R.sum(axis=0)     # Σ_i r_ij para cada noche
    ocupados = M.sum(axis=0)        # Σ_i m_ij para cada noche
    resultado = []
    for j in range(len(ocupados)):
        if ocupados[j] == 0:
            resultado.append(None)
        else:
            # float(...) convierte el número de NumPy en un número normal de Python,
            # igual que los que devuelve la versión con for.
            resultado.append(float(recurrentes[j] / ocupados[j]))
    return resultado


# ---------------------------------------------------------------------------
# E. Clientes nuevos:  M − R   y su proporción por noche  1 − p(j)
# ---------------------------------------------------------------------------
def matriz_clientes_nuevos(M, R):
    """M − R: 1 en las celdas ocupadas por clientes nuevos.

    Funciona porque siempre se cumple r_ij ≤ m_ij (nunca da −1).
    """
    return M - R


def proporcion_nuevos(p):
    """1 − p(j) para cada noche; None donde p(j) no está definida.

    Recibe: la lista que devuelve proporcion_recurrentes.
    Devuelve: una lista del mismo tamaño.
    """
    resultado = []
    for valor in p:
        if valor is None:
            resultado.append(None)
        else:
            resultado.append(1 - valor)
    return resultado
