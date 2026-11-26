# ASISCAMP

Prototipo académico (INACAP) de gestión de reservas y ocupación de un camping en Coquimbo.
Stack: Python + NumPy + Streamlit + SQLite. Ver `README.md` y `docs/fase1_planificacion.md`.

## Reglas generales

- El modelo matemático de la Etapa 2 (README, sección 7) manda sobre cualquier otro documento. Las fórmulas no se cambian.
- Las observaciones de la sección 4 del README no se aplican sin aprobación del equipo; las inconsistencias nuevas se registran con el siguiente ID (O-28, …).
- Código de nivel de 1.º–2.º año: funciones, listas, diccionarios, `for`/`if`, NumPy. Sin clases innecesarias, sin CSS personalizado, sin librerías extra. Pruebas con `assert`.
- **pandas solo en las páginas de Streamlit** (`paginas/`), para mostrar tablas, gráficos y el calendario con `Styler` (O-27). Los indicadores se calculan solo con NumPy; pandas recibe resultados ya calculados.
- Se trabaja por fases y se espera la aprobación del equipo antes de pasar a la siguiente.
- Enseñar, no solo entregar código: explicar el problema y la lógica antes del código, explicar cada función (qué recibe y qué devuelve) y cerrar cada paso con preguntas de comprensión.

## Reglas técnicas

- **SQL solo en `base_datos.py`**: una sola tabla (`reservas`), solo `CREATE TABLE`, `INSERT`, `SELECT` y `UPDATE`, siempre con parámetros (`?`), nunca concatenando textos y **sin `DELETE`** (una cancelada se marca «cancelada»).
- **Los módulos de lógica no importan Streamlit** (`matrices.py`, `indicadores.py`, `reservas.py`, `clientes.py`, `base_datos.py`). Reciben y devuelven datos de Python y arreglos de NumPy.
- **Conversión de numeración solo en `matrices.py`**: `numero_a_indice()` (desde 1 → índice de NumPy desde 0) e `indice_a_numero()` (al revés, para mostrar). Nunca escribir `sitio - 1` o `j + 1` a mano. La tabla, la interfaz y el resto del código usan sitio y noche desde 1. (Las restas de días en fechas, como `inicio + (j − 1) días`, no son índices.)
- **M, P y R no se guardan**: se reconstruyen desde la tabla `reservas` (única fuente de verdad, O-18). Al guardar: validar → escribir en SQLite → actualizar las matrices.
- **Antes de validar una reserva nueva, volver a leer la tabla** y reconstruir M y P (O-22).
- **Parámetros del camping en `configuracion.py`** (fecha de inicio, unidades, t, f), no en la base de datos.
- **Teléfono**: obligatorio, 9 dígitos (se acepta también con `+56` adelante), guardado como `+56XXXXXXXXX` (O-21). **Tipo de cliente c**: se calcula una vez al confirmar y se guarda en `tipo_cliente` (O-01).
- **Ruta de la base**: las funciones reciben `ruta=None` y `base_datos.conectar()` la resuelve con `configuracion.RUTA_BASE_DATOS` al llamarse. Nunca escribir `ruta=configuracion.RUTA_BASE_DATOS` como valor por defecto (se fija al importar y las pruebas terminarían escribiendo en la base real).
- **Formatos**: dinero y porcentajes solo con `estado_app.formato_pesos()` y `estado_app.formato_porcentaje()` (cambian comas y puntos al formato chileno).
- Pruebas: `python -m pruebas.todas` desde la carpeta del proyecto, con el entorno virtual activado. Usan bases aparte (`datos/prueba_*.db`); la real no se toca. Cobertura en README, sección 10.1.

## Diseño de la interfaz

Estructura: `app.py` arma el menú con `st.navigation` y carga los datos; las páginas están en `paginas/pagina_*.py`; lo compartido (session_state, formatos, colores) está en `estado_app.py`. Después de crear, confirmar o cancelar: `estado_app.recargar_datos()` y `st.rerun()`.

Antes de crear o modificar cualquier pantalla de Streamlit:

1. Lee `docs/mockups/DISENO.md` (colores, componentes → Streamlit, pantallas y reglas de negocio).
2. Abre el PNG de la pantalla correspondiente en `docs/mockups/` (`Pantalla 1 · Dashboard.png` … `Pantalla 5 · Reportes.png`). Úsalo solo como referencia **visual** (O-26): las reglas y los números de las imágenes no valen.
3. Respeta la codificación de estados: verde = disponible, rojo = confirmada, amarillo = pendiente.
4. No agregues mapas ni planos del camping: la disponibilidad se muestra solo con tablas y matrices.
5. Verifica los cálculos con el caso de validación de la Etapa 2 (I = 70.000) y con las pruebas de `pruebas/`, no con las cifras de los mockups.
