# app.py - Aplicación mínima de la Fase 2.
# Solo comprueba que Python, NumPy y Streamlit funcionan juntos.
# NO es la interfaz final: esa se construye en la Fase 5 a partir de los mockups de Figma.

import numpy as np
import streamlit as st

st.title("Hola ASISCAMP")
st.write("Si ves esta página, el entorno está listo.")

# Matriz M del caso de validación (Etapa 2, pregunta 3), solo para probar NumPy.
M = np.array([[1, 0, 1],
              [0, 1, 1]])

st.write("Matriz M de prueba:")
st.write(M)
st.write("NumPy versión", np.__version__, "- Streamlit versión", st.__version__)
