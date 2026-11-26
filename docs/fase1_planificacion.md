# ASISCAMP – Fase 1: Análisis y planificación

> Documento de trabajo del equipo. **Todavía no se programa ninguna funcionalidad.**
> Fuentes: Etapa 1 (Tabla de Planificación), Etapa 2 (Uso de Evidencias) y README (sección 4, O-01 a O-19).
> Estado: **aprobado por el equipo** (26-11-2026). Decisiones aprobadas: estructura de carpetas, O-22, parámetros simulados y orden de los archivos de referencia (sección 8, puntos 1, 2, 4 y 6). O-21 se decidió en la Fase 2 (teléfono obligatorio, guardado como `+56` + 9 dígitos). GitHub: se trabaja por turnos directamente en `main` (README, sección 9).

---

## 1. Resumen de los requisitos

### 1.1. Requisitos funcionales (qué debe hacer la app)

| ID | Requisito | Origen |
|---|---|---|
| RF-01 | Registrar una reserva con nombre, teléfono, unidad, fecha de llegada, noches, personas y estado | Etapa 2, P1 |
| RF-02 | Validar los datos: la unidad existe, la llegada está en la temporada, k ≥ 1 y a + k − 1 ≤ n | Etapa 2, P1 |
| RF-03 | Validar la disponibilidad (N_solicitadas ∩ N_ocupadas = ∅) y mostrar las noches en conflicto | Etapas 1 y 2, P2 |
| RF-04 | Manejar los estados confirmada, pendiente y cancelada con sus transiciones | Etapa 2, P4 |
| RF-05 | Confirmar o cancelar a mano una pendiente (sin vencimiento automático) | Etapa 2, P4; O-02 |
| RF-06 | Derivar el tipo de cliente c desde el teléfono al confirmar | Etapa 2, P1; O-01 |
| RF-07 | Mostrar un panel con indicadores de una noche elegida y de la temporada | Etapa 1; plan |
| RF-08 | Mostrar un calendario matricial (verde / rojo / amarillo) | Plan |
| RF-09 | Mostrar clientes: historial y clasificación nuevo/recurrente | Etapa 1, problemática |
| RF-10 | Gráficos de o(j), u(i), barras apiladas p(j) / 1 − p(j) e indicador I | Etapa 1 |
| RF-11 | Guardar las reservas en SQLite y reconstruir las matrices al abrir | O-18 |
| RF-12 | Cargar datos simulados en una base vacía | Plan; O-18 |

### 1.2. Requisitos matemáticos (qué debe calcular, sin cambiar las fórmulas)

| Elemento | Fórmula | Dónde se usa |
|---|---|---|
| Ocupación confirmada | M ∈ {0,1}^(s×n) | Indicadores, calendario, validación |
| Pendientes | P ∈ {0,1}^(s×n) | Validación, calendario, panel |
| Recurrentes | R ∈ {0,1}^(s×n), r_ij ≤ m_ij | p(j), M − R |
| Noches solicitadas | {a, …, a + k − 1}, a + k − 1 ≤ n | Validación |
| Noches ocupadas | {j : m_ij = 1 o p_ij = 1} | Validación |
| Ocupación diaria | o(j) = (1/s) Σᵢ m_ij | Panel, gráfico 1 |
| Ocupación por sitio | u(i) = (1/n) Σⱼ m_ij | Panel, gráfico 2 |
| Ingreso estimado | I = tᵀ · M · f | Panel, indicador |
| Recurrentes por noche | p(j) = Σᵢ r_ij / Σᵢ m_ij («Sin datos» si el denominador es 0) | Gráfico 3 |
| Clientes nuevos | M − R, proporción 1 − p(j) | Gráfico 3 |

Caso de validación obligatorio (Etapa 2, P3): o = (0,5; 0,5; 1), tᵀ·M = (10.000; 15.000; 25.000), **I = 70.000**.

### 1.3. Requisitos no funcionales

- Nivel de primer a segundo año: funciones, listas, diccionarios, `for`, `if`; sin clases, decoradores ni librerías extra.
- Nombres en español, coherentes con el modelo (`matriz_ocupacion`, `ocupacion_diaria`…).
- Lógica matemática separada de Streamlit (probable sin interfaz).
- Interfaz comprensible para un administrador sin conocimientos informáticos.
- Pruebas con `assert`.

---

## 2. Análisis de las funcionalidades

| Funcionalidad | Entrada | Proceso | Salida |
|---|---|---|---|
| **Crear reserva** | Formulario | 1) fecha → a; 2) validar datos; 3) N_solicitadas; 4) revisar M y P del sitio; 5) si confirmada, calcular c; 6) INSERT en SQLite; 7) actualizar M/P/R | Mensaje de éxito o de conflicto con las noches |
| **Confirmar pendiente** | id de la reserva | 1) leer la fila: ¿sigue «pendiente»?; 2) ¿cruza con otra reserva del sitio?; 3) calcular c; 4) UPDATE (estado, tipo_cliente, fecha_confirmacion); 5) p_ij = 0, m_ij = 1, r_ij = c | Mensaje; si falla, nada cambia |
| **Cancelar** | id de la reserva | 1) leer la fila; 2) UPDATE estado = «cancelada»; 3) si era confirmada: m_ij = 0, r_ij = 0; si era pendiente: p_ij = 0 | Mensaje |
| **Panel** | Noche elegida j | Sumas de columnas de M y P; conteos en el registro; promedio de M; I | Métricas y gráficos |
| **Calendario** | M y P | Recorrer cada celda: 1 en M → 🟥, 1 en P → 🟨, si no → 🟩 | Tabla unidades × noches + leyenda |
| **Clientes** | Registro | Agrupar reservas por teléfono | Tabla de clientes e historial |
| **Indicadores** | M, R, t, f | o(j), u(i), p(j), I | 3 gráficos + I |

Orden importante al guardar: **validar → escribir en SQLite → actualizar matrices**. Si la escritura en la base falla, las matrices no se tocan, y así nunca quedan distintas de la tabla.

---

## 3. Arquitectura propuesta y justificación

### 3.1. Capas

```
┌───────────────────────────────────────────────────────────┐
│  INTERFAZ (Streamlit)                                      │
│  app.py · pages/*.py · estado_app.py                       │
└──────────────┬──────────────────────────┬─────────────────┘
               │ llama funciones          │ lee matrices
┌──────────────▼──────────────┐  ┌────────▼─────────────────┐
│  RESERVAS Y CLIENTES         │  │  INDICADORES              │
│  reservas.py · clientes.py   │  │  indicadores.py           │
└───────┬──────────────┬──────┘  └────────┬─────────────────┘
        │              │                  │
┌───────▼──────┐ ┌─────▼──────────────────▼─┐  ┌──────────────────┐
│ base_datos.py│ │ matrices.py (NumPy)        │  │ configuracion.py │
│ (sqlite3)    │ │ M, P, R, disponibilidad    │  │ inicio, n, t, f  │
└──────┬───────┘ └────────────────────────────┘  └──────────────────┘
       │
  datos/asiscamp.db
```

### 3.2. Responsabilidad de cada módulo

| Módulo | Responsabilidad | Ejemplos de funciones (nombres tentativos) |
|---|---|---|
| `configuracion.py` | Solo variables: `FECHA_INICIO`, `NOMBRES_SITIOS`, `TARIFAS` (t), `FACTORES` (f). s = cantidad de sitios, n = cantidad de factores | — |
| `matrices.py` | Crear matrices, convertir numeración 1 → 0 (**único lugar**), noches solicitadas, noches en conflicto, marcar noches | `crear_matriz_vacia(s, n)`, `numero_a_indice(numero)`, `noches_solicitadas(a, k)`, `noches_en_conflicto(M, P, sitio, a, k)` |
| `indicadores.py` | Las fórmulas, cada una en su función | `ocupacion_diaria(M)`, `ocupacion_por_sitio(M)`, `ingreso_estimado(t, M, f)`, `proporcion_recurrentes(M, R)`, `matriz_clientes_nuevos(M, R)` |
| `base_datos.py` | **Todo** el SQL. Consultas con `?` | `crear_tabla()`, `guardar_reserva(reserva)`, `listar_reservas()`, `buscar_reserva(id)`, `actualizar_estado(id, estado)`, `registrar_confirmacion(id, tipo_cliente, fecha)` |
| `clientes.py` | Tipo de cliente c; historial por teléfono | `calcular_tipo_cliente(telefono, lista_reservas)`, `historial_cliente(telefono, lista_reservas)` |
| `reservas.py` | Fecha → noche, validaciones, transiciones, reconstrucción | `fecha_a_noche(fecha)`, `validar_datos(...)`, `crear_reserva(...)`, `confirmar_reserva(id)`, `cancelar_reserva(id)`, `reconstruir_matrices(lista_reservas, s, n)` |
| `datos_simulados.py` | Script: base vacía + reservas de ejemplo | `cargar_datos_simulados()` |
| `estado_app.py` | Primera carga de `st.session_state` | `inicializar_estado()` |
| `app.py`, `pages/` | Solo mostrar y recibir datos; llaman a las funciones anteriores | — |

### 3.3. Justificación

- **Sin clases**: todo se resuelve con funciones, listas, diccionarios y arreglos de NumPy. Una reserva leída de la base es un diccionario (`reserva["sitio"]`).
- **Módulos planos (sin paquetes)**: todos los `.py` de lógica en la raíz, importados con `import matrices`. Se evita explicar `__init__.py`.
- **`pages/` de Streamlit**: Streamlit crea el menú lateral automáticamente con cada archivo de esa carpeta. Es la forma más simple de navegación; el nombre `pages` es obligatorio (Streamlit lo exige en inglés).
- **Lógica sin Streamlit**: las pruebas ejecutan `indicadores.py` y `reservas.py` directamente, sin abrir el navegador.
- **Un solo módulo con SQL**: si hay un error en la base, se busca en un solo archivo.
- **Funciones puras para la reconstrucción y la clasificación**: `reconstruir_matrices` y `calcular_tipo_cliente` reciben una lista de diccionarios (no la base), así se prueban con listas escritas a mano.

### 3.4. Cómo funciona Streamlit y por qué se necesita `st.session_state`

Streamlit **vuelve a ejecutar todo el archivo `.py` de arriba abajo cada vez que el usuario hace algo** (presiona un botón, cambia una fecha, elige otra página). Todas las variables normales se crean de nuevo en cada ejecución:

```python
contador = 0                     # ← vuelve a 0 en CADA clic
if st.button("Sumar"):
    contador = contador + 1
st.write(contador)               # siempre muestra 1 o 0, nunca 2
```

`st.session_state` es un diccionario que **sobrevive** a esas re-ejecuciones mientras la pestaña está abierta:

```python
if "contador" not in st.session_state:    # solo la primera vez
    st.session_state["contador"] = 0
if st.button("Sumar"):
    st.session_state["contador"] = st.session_state["contador"] + 1
st.write(st.session_state["contador"])     # 1, 2, 3...
```

En ASISCAMP, `inicializar_estado()` hace exactamente eso: **la primera vez** lee la tabla `reservas` y reconstruye M, P y R; las siguientes veces no hace nada, porque ya están en `st.session_state`. Sin esto, la app leería la base y reconstruiría las matrices en cada clic (funcionaría, pero más lento) o, peor, si se guardaran solo en variables, se perderían.

---

## 4. Persistencia con SQLite

### 4.1. Conceptos básicos

- **Base de datos**: un archivo (`datos/asiscamp.db`) que guarda información ordenada y que sobrevive al cerrar la app.
- **Tabla**: como una hoja de cálculo: columnas con nombre y tipo, y una fila por cada reserva.
- **SQL**: el lenguaje para hablar con la base. Usaremos solo 4 instrucciones: `CREATE TABLE` (crear la tabla), `INSERT` (agregar fila), `SELECT` (leer filas) y `UPDATE` (cambiar una fila). **No usaremos `DELETE`**: una reserva cancelada queda en la tabla con estado «cancelada», para no perder el historial.

### 4.2. Ejemplo pequeño (solo para entender; no es código del proyecto)

```python
import sqlite3

conexion = sqlite3.connect(":memory:")       # base temporal en memoria (en el proyecto: un archivo)
cursor = conexion.cursor()

cursor.execute("CREATE TABLE ejemplo (id INTEGER PRIMARY KEY, nombre TEXT, sitio INTEGER)")

# Consulta con parámetros: los ? se reemplazan por los valores de la tupla
cursor.execute("INSERT INTO ejemplo (nombre, sitio) VALUES (?, ?)", ("Ana", 3))
conexion.commit()                             # confirma el cambio en la base

cursor.execute("SELECT id, nombre, sitio FROM ejemplo")
filas = cursor.fetchall()                     # lista de tuplas: [(1, 'Ana', 3)]
for fila in filas:
    print(fila[1], "reservó el sitio", fila[2])

conexion.close()
```

En el proyecto, `listar_reservas()` convertirá cada tupla en un **diccionario** (`{"id": 1, "nombre": "Ana", ...}`), para escribir `reserva["sitio"]` en lugar de `fila[2]`.

### 4.3. ¿Por qué siempre `?` y nunca armar el texto?

```python
# ❌ MAL: se arma el SQL pegando textos
cursor.execute("SELECT * FROM reservas WHERE telefono = '" + telefono + "'")
```

Si el usuario escribe un nombre con apóstrofo (`O'Higgins`), el SQL se rompe. Y si escribe algo malicioso como `' OR '1'='1`, la consulta cambia de significado y devuelve todas las filas: eso se llama **inyección SQL**. Con `?`, `sqlite3` trata el valor siempre como un dato, nunca como parte de la instrucción.

### 4.4. Tabla `reservas`

Ver la estructura completa en el README (sección 7.4). Resumen: `id, nombre, telefono, sitio, noche_llegada, noches, personas, estado, tipo_cliente, fecha_creacion, fecha_confirmacion`.

### 4.5. Flujo tabla → matrices → indicadores

```
datos/asiscamp.db ──listar_reservas()──► lista de diccionarios
                                              │
                         reconstruir_matrices(lista, s, n)
                                              │
                                   ┌──────────┼──────────┐
                                   ▼          ▼          ▼
                                   M          P          R      (st.session_state)
                                   │                     │
                         ocupacion_diaria, ingreso_estimado, proporcion_recurrentes...
```

Idea de `reconstruir_matrices` (pseudocódigo, se programa en la Fase 4):

```
M, P, R ← matrices de ceros de s × n
para cada reserva de la lista:
    i ← sitio − 1                                (conversión 1 → 0)
    para cada noche j desde (noche_llegada − 1) hasta (noche_llegada − 1 + noches − 1):
        si estado es "confirmada": M[i, j] ← 1 y R[i, j] ← tipo_cliente
        si estado es "pendiente":  P[i, j] ← 1
        si estado es "cancelada":  no se marca nada
```

### 4.6. ¿Por qué guardar solo el registro y no también las matrices?

El dueño del camping dijo: *"todo esto está en un cuaderno y en el celular, y a veces no coincide lo que anoté en un lado con lo del otro"*. Si guardáramos la tabla **y** las matrices, tendríamos el mismo problema: un error a la mitad podría dejar la tabla con una reserva que la matriz no tiene. Guardando **solo la tabla** (única fuente de verdad) y calculando las matrices desde ella, M, P y R **siempre** coinciden con las reservas. Las matrices son un resultado, no un dato.

---

## 5. Relación entre el modelo matemático y las funcionalidades

| Elemento del modelo | Módulo | Funcionalidad de la app |
|---|---|---|
| Variables i, a, k, x, e, q | `reservas.py`, `base_datos.py` | Formulario y tabla `reservas` |
| c (derivado de x) | `clientes.py` | Clasificación al confirmar; página Clientes |
| M | `matrices.py` | Calendario (🟥), panel, todos los indicadores |
| P | `matrices.py` | Calendario (🟨), "unidades retenidas", validación |
| R y M − R | `matrices.py`, `indicadores.py` | Gráfico de barras apiladas |
| N_solicitadas ∩ N_ocupadas = ∅ | `matrices.py` | Mensaje de conflicto con las noches |
| a + k − 1 ≤ n | `reservas.py` | Mensaje "fuera de la temporada" |
| o(j) = (1/s) Σᵢ m_ij | `indicadores.py` | Gráfico 1, porcentaje de la temporada |
| u(i) = (1/n) Σⱼ m_ij | `indicadores.py` | Gráfico 2 |
| I = tᵀ · M · f | `indicadores.py` | Métrica de ingreso |
| p(j), 1 − p(j) | `indicadores.py` | Gráfico 3, «Sin datos» |
| Transiciones de estado | `reservas.py` | Botones Confirmar / Cancelar |

Cada sumatoria se programará primero con un ciclo `for` y luego con NumPy (por ejemplo, `M.sum(axis=0)` para Σᵢ m_ij), comprobando que dan el mismo resultado.

**Indexación (anticipo de la Fase 3):** en las fórmulas el primer sitio es i = 1; en NumPy es `M[0]`. Por eso existirá una sola función `numero_a_indice(numero)` que resta 1, y todo el código la usará. La interfaz siempre mostrará "Sitio 1", "Noche 1".

---

## 6. Dependencias previstas

| Dependencia | ¿Se instala? | Uso |
|---|---|---|
| Python 3.11 o superior (equipo actual: 3.13) | Sí | Lenguaje |
| NumPy | `pip` | Matrices y vectores |
| Streamlit | `pip` | Interfaz web (instala pandas por su cuenta) |
| pandas | Viene con Streamlit | Solo en la interfaz: tablas y calendario con colores (`Styler`). Decisión posterior, ver O-27 |
| sqlite3, datetime, os | No (vienen con Python) | Base de datos, fechas, carpeta `datos/` |
| Git + GitHub | Programa aparte | Control de versiones |
| Figma | Web | Mockups antes de la Fase 5 |

Los gráficos se hacen con `st.bar_chart` (incluido en Streamlit) y el calendario con emojis de colores en una tabla de Streamlit: no se necesita CSS personalizado ni otras librerías de gráficos.

---

## 7. Nuevas inconsistencias detectadas (O-20 a O-25)

Registradas en la sección 4 del README, **sin aplicar**:

| ID | Problema | Consecuencia si no se decide |
|---|---|---|
| O-20 | La Etapa 2 permite mostrar p(j) = 0 en noches sin ocupación | El gráfico mostraría 100 % de clientes nuevos en una noche vacía |
| O-21 | El formato del teléfono no está definido (ni que sea obligatorio) | `912345678` y `9 1234 5678` serían clientes distintos; un teléfono vacío uniría a todos los clientes sin teléfono |
| O-22 | Dos pestañas abiertas tienen matrices distintas en `st.session_state` | **Posible doble reserva** al crear una reserva nueva desde una pestaña desactualizada |
| O-23 | Los indicadores del panel (disponibles, retenidas, % temporada) no están en las Etapas | Falta documentarlos; no cambian las fórmulas |
| O-24 | No se define qué noches tienen f > 1 ni las tarifas t | Hay que usar valores simulados |
| O-25 | El nombre del proyecto cambia entre la Etapa 1 y la 2 | Detalle de forma |

---

## 8. Decisiones que el equipo debe aprobar

1. **Estructura de carpetas** (README, sección 6) y uso de `pages/` para el menú lateral.
2. **O-22**: ¿se aprueba volver a leer la tabla antes de validar cada reserva nueva? Recomiendo aprobarla antes de la Fase 4, porque evita la doble reserva, que es el problema central del proyecto.
3. **O-21**: ¿teléfono obligatorio y guardado solo con dígitos? (Si no se aprueba, se compara el texto tal como se escribe.)
4. **Parámetros simulados** (propuesta, editable en `configuracion.py`):
   - Temporada: 1 al 31 de enero de 2027 → n = 31.
   - Unidades: Sitio 1 a Sitio 8 y Quincho 1 a Quincho 2 → s = 10.
   - t: $15.000 por noche los sitios y $25.000 por jornada los quinchos.
   - f: 1,5 los viernes y sábados, 1 el resto.
   - Unas 15 reservas simuladas: confirmadas, pendientes y canceladas, con teléfonos repetidos y al menos una noche sin ocupación (para ver «Sin datos»).
5. **Organización en GitHub** (se define en la Fase 2): ramas simples por integrante o trabajo por turnos.
6. **Archivos de referencia**: mover la Etapa 1 y la Etapa 2 a `docs/referencia/` y borrar `README (1).md` (ya copiado como `README.md`).

---

## 9. Plan de fases

| Fase | Contenido | Resultado verificable |
|---|---|---|
| 1 | Análisis y planificación (este documento) | Aprobación del equipo |
| 2 | Entorno virtual, `requirements.txt`, `.gitignore`, GitHub, app mínima | `streamlit run app.py` muestra "Hola ASISCAMP" |
| 3 | `matrices.py` e `indicadores.py` sin Streamlit | `python -m pruebas.prueba_modelo` pasa el caso I = 70.000 |
| 4 | `base_datos.py`, `clientes.py`, `reservas.py`, datos simulados | Pruebas de estados, clasificación y persistencia |
| 5 | Mockups de Figma → interfaz | App navegable con las 5 secciones |
| 6 | Pruebas completas (lista del plan) | Todas las pruebas pasan |
| 7 | README final, capturas, preguntas de defensa | Entrega |

---

## 10. Comprobación de comprensión (Fase 1)

Antes de aprobar, cada integrante debería poder responder:

1. ¿Por qué M no se guarda en la base de datos? ¿De dónde sale cada vez que se abre la app?
2. Una reserva confirmada en el sitio 3, llegada en la noche 5, por 2 noches: ¿qué celdas de M quedan en 1, en la numeración de las fórmulas y en la de NumPy?
3. ¿Por qué una reserva pendiente bloquea la disponibilidad pero no suma al ingreso I?
4. ¿Qué pasaría si Streamlit no tuviera `st.session_state` y guardáramos M en una variable normal?
5. ¿Por qué usamos `?` en las consultas SQL en lugar de pegar el teléfono en el texto?
6. Si se cancela una reserva confirmada, ¿qué cambia en la tabla y qué cambia en M y R?
7. ¿Por qué `matrices.py` no debe importar Streamlit?
8. En una noche sin reservas confirmadas, ¿por qué no se puede mostrar p(j) = 0?
