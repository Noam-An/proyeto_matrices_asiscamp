# ASISCAMP · Fase 7: documentación y preparación de la defensa

> Documento de trabajo del equipo para preparar la presentación y la Etapa 3.
> Complementa al [README](../README.md) (instalación, modelo, observaciones), al [guion corto de la presentación](guion_presentacion.md) y al [guion de demostración completo](guion_demo.md).

## Índice

1. Qué se entrega
2. Arquitectura explicada
3. Presentación: estructura (8 min), reparto y retrospectiva de un minuto
4. Ensayo: cada integrante ejecuta el guion en su computador
5. Preguntas y respuestas para la defensa
6. Errores que encontramos durante el desarrollo (y qué aprendimos)
7. Sección 4 del README resumida para la Etapa 3 (O-01 a O-28)
8. Lista de verificación antes de presentar

---

## 1. Qué se entrega

| Elemento | Dónde |
|---|---|
| Prototipo funcional (7 páginas) | `streamlit run app.py` |
| Modelo matemático en NumPy (M, P, R, o(j), u(i), I, p(j), M − R) | `matrices.py`, `indicadores.py` |
| Registro de reservas en SQLite (única fuente de verdad) | `base_datos.py`, `datos/asiscamp.db` |
| 36 reservas simuladas de un camping de Coquimbo | `datos_simulados.py` |
| 39 pruebas automáticas con `assert` | `python -m pruebas.todas` · cobertura en README, sección 10.1 |
| Observaciones para la retrospectiva (O-01 a O-28) | README, sección 4 · resumen en la sección 7 de este documento |
| Guion corto para la presentación (4 min, por principio) | [guion_presentacion.md](guion_presentacion.md) |
| Guion de demostración completo con valores exactos | [guion_demo.md](guion_demo.md) |
| Capturas de pantalla | [capturas/](capturas/) |

**Cifras clave de los datos simulados (para recordar en la presentación):** 10 unidades (8 sitios y 2 quinchos), 31 noches (enero de 2027), 36 reservas (30 confirmadas, 3 pendientes y 3 canceladas), ocupación de la temporada **44,2 %**, ingreso estimado **I = $2.610.000**, noches sin ocupación: **19 y 20**. Caso de validación de la Etapa 2: **I = 70.000**.

---

## 2. Arquitectura explicada

### 2.1. Capas

```
                 ┌───────────────────────────────────────────────┐
  INTERFAZ       │ app.py (menú)  ·  paginas/pagina_*.py          │  ← Streamlit y pandas
  (Streamlit)    │ estado_app.py (session_state, formatos, colores)│    SOLO aquí
                 └──────────────┬────────────────────────────────┘
                                │ llama funciones y recibe resultados
                 ┌──────────────▼────────────────────────────────┐
  LÓGICA         │ reservas.py   (validar, crear, confirmar, cancelar,│
  (sin Streamlit)│                reconstruir M, P, R)               │
                 │ clientes.py   (teléfono, tipo de cliente c)       │
                 └───────┬─────────────────────┬────────────────┘
                         │                     │
                 ┌───────▼────────┐   ┌────────▼─────────────────┐   ┌────────────────┐
  DATOS Y        │ base_datos.py  │   │ matrices.py (NumPy)       │   │ configuracion.py│
  MODELO         │ (único con SQL)│   │ indicadores.py (fórmulas) │   │ inicio, n, t, f │
                 └───────┬────────┘   └───────────────────────────┘   └────────────────┘
                         │
                 datos/asiscamp.db (tabla reservas)
```

**Regla principal:** los módulos de lógica y del modelo no importan Streamlit ni pandas. Por eso se pueden probar sin abrir la app (`prueba_modelo.py` y `prueba_reservas.py`).

### 2.2. Flujo de los datos

```
tabla reservas (SQLite) ──listar_reservas()──► lista de diccionarios
        ▲                                             │
        │ guardar / actualizar                reconstruir_matrices()
        │                                             ▼
  crear / confirmar / cancelar          M, P, R  (en st.session_state)
        ▲                                             │
        │                                     indicadores.py
   formulario y botones ◄──── páginas ◄──── o(j), u(i), I, p(j)
```

Las matrices **no se guardan**: se calculan desde la tabla al abrir la app y después de cada cambio. Así nunca pueden quedar distintas de las reservas (el problema del «cuaderno y el celular» de la entrevista).

### 2.3. Qué pasa cuando se registra una reserva (paso a paso)

1. La administradora completa el formulario y presiona *Guardar reserva* (`pagina_registrar.py`).
2. `reservas.crear_reserva()` valida los datos (`validar_datos`): unidad, fechas, a + k − 1 ≤ n, teléfono.
3. Vuelve a leer la tabla y reconstruye M y P (O-22), y calcula N_solicitadas ∩ N_ocupadas (`matrices.noches_en_conflicto`).
4. Si hay conflicto, devuelve el mensaje con la noche y la fecha, y **no guarda nada**.
5. Si es confirmada, calcula c con el teléfono (`clientes.calcular_tipo_cliente`).
6. Guarda la fila con `INSERT` y parámetros `?` (`base_datos.guardar_reserva`).
7. La página llama a `estado_app.recargar_datos()` (nuevas M, P y R) y a `st.rerun()` (vuelve a dibujar todo con los datos nuevos).

---

## 3. Presentación: estructura, reparto y retrospectiva

> ⚠️ **Todas las integrantes deben dominar todos los temas**, porque las preguntas del profesor son **individuales**: cualquiera puede recibir una pregunta sobre el modelo, SQLite, la interfaz o las pruebas. Los bloques de abajo solo definen **quién habla** en cada parte de la presentación.

### 3.1. Estructura de la presentación (8 minutos, margen hasta 10)

| Parte | Tiempo | Acumulado | Contenido | Habla | Apoyo |
|---|---|---|---|---|---|
| **1. Proyecto** | 1:30 | 1:30 | Problema (cuaderno y celular: dobles reservas, sin disponibilidad clara, sin estimar ingresos, se pierde el historial). Objetivo general (README, sección 3, ajustado según el docente, O-28). Solución: prototipo web con Python, NumPy, Streamlit y SQLite, con datos simulados de un camping de Coquimbo | ______________ | README, secciones 1 a 3 |
| **2. Modelo** | 1:00 | 2:30 | M, P y R (unidades × noches, 0 y 1). Validación N_solicitadas ∩ N_ocupadas = ∅. Fórmulas o(j), u(i), I = tᵀ·M·f, p(j) y M − R. Caso de la Etapa 2: I = 70.000 | ______________ | README, sección 7 |
| **3. Demostración** | 4:00 | 6:30 | Guion corto por principio: M, I, R, conjuntos, P, o(j) y u(i), p(j) y M − R | ______________ | [guion_presentacion.md](guion_presentacion.md) |
| **4. Retrospectiva** | 1:00 | 7:30 | Cuatro puntos: O-26, O-18, O-01 y lo pendiente (ver 3.3) | ______________ | Sección 3.3 |
| **5. Cierre** | 0:30 | 8:00 | Qué cumple el objetivo; 39 pruebas automáticas; próximos pasos para la Etapa 3 | ______________ | Sección 1 de este documento |

Sugerencia de reparto (lo decide el equipo): una integrante abre con **Proyecto** y cierra; otra presenta el **Modelo**; otra hace la **Demostración** (si prefieren, dos integrantes se la reparten: pasos 1 a 4 y 5 a 7); otra presenta la **Retrospectiva**.

### 3.2. Temas para preparar las preguntas (todas los repasan todos)

Cada bloque agrupa temas y preguntas de la sección 5. La «coordinadora» solo organiza el repaso de ese bloque con el resto del equipo; **todas** deben poder responder cualquier pregunta.

| Bloque | Coordina el repaso | Temas | Archivos | Preguntas (sección 5) |
|---|---|---|---|---|
| **A. Modelo y NumPy** | ______________ | M, P y R; N_solicitadas ∩ N_ocupadas = ∅; o(j), u(i), I = tᵀ·M·f, p(j), M − R; caso I = 70.000; numeración desde 1 vs. desde 0; `.all()` | `matrices.py`, `indicadores.py`, `configuracion.py` | A1–A11 |
| **B. Reservas y SQLite** | ______________ | Tabla `reservas` como única fuente de verdad; estados y transiciones; tipo de cliente; teléfono; validaciones | `base_datos.py`, `reservas.py`, `clientes.py`, `datos_simulados.py` | B1–B10 |
| **C. Interfaz** | ______________ | Las 7 páginas, incluida *Modelo matemático*; `session_state` y `st.rerun()`; función como parámetro; `st.tabs`; mockups como referencia visual; pandas solo para mostrar | `app.py`, `estado_app.py`, `paginas/` | C1–C12 |
| **D. Pruebas y retrospectiva** | ______________ | Pruebas con `assert` y AppTest; errores encontrados; observaciones O-01 a O-28 | `pruebas/`, README sección 4 | D1–D8 |

### 3.3. Retrospectiva de un minuto (qué decir)

Cuatro puntos de unos 15 segundos cada uno:

| # | Observación | Qué decir |
|---|---|---|
| 1 | **O-26 · El modelo manda sobre Figma** | «Los mockups de Figma contaban las pendientes como ocupación e ingreso: mostraban 28 % de ocupación, y con el modelo de la Etapa 2 es 18,5 %. Decidimos usar Figma solo como referencia visual y seguir las fórmulas del modelo.» |
| 2 | **O-18 · SQLite como mejora de la persistencia** | «Las Etapas no decían dónde guardar las reservas. Usamos SQLite con una sola tabla como única fuente de verdad, y las matrices se reconstruyen desde ella. Así no pueden quedar distintas, que era el problema del cuaderno y el celular.» |
| 3 | **O-01 · Cliente recurrente y el caso de Martina** | «Definimos que un cliente es recurrente si, al confirmar, su teléfono ya tiene otra reserva confirmada. Queda abierto qué pasa al cancelar: Martina confirmó una segunda reserva, la canceló, y hoy aparece como nueva. Lo llevamos a la Etapa 3.» |
| 4 | **Lo pendiente · O-02 y O-03** | «Faltan dos reglas del modelo: el vencimiento automático de las pendientes en uno o dos días (O-02) y la validación de la capacidad de cada unidad (O-03). Hoy se registran, pero no se aplican.» |

---

## 4. Ensayo: cada integrante ejecuta el guion en su computador

Antes de presentar, **cada una** hace esto una vez en su propio computador. El objetivo es detectar problemas de instalación o de Windows antes del día de la defensa.

### 4.1. Pasos

```bash
git pull                                  # traer la última versión (trabajo por turnos)
python -m venv venv                       # solo la primera vez
venv\Scripts\activate
pip install -r requirements.txt
python -m pruebas.todas                   # deben pasar las 39 pruebas
del datos\asiscamp.db                     # si existe (en macOS/Linux: rm datos/asiscamp.db)
python datos_simulados.py
streamlit run app.py
```

Luego seguir el [guion de demostración](guion_demo.md) completo y anotar abajo si algo no coincidió.

### 4.2. Problemas frecuentes en Windows

| Síntoma | Causa probable | Solución |
|---|---|---|
| `python` no se reconoce | Python no está en el PATH | Reinstalar Python marcando «Add python.exe to PATH», o usar `py` en vez de `python` |
| En PowerShell, `venv\Scripts\activate` da error de «ejecución de scripts deshabilitada» | Política de ejecución de PowerShell | Ejecutar una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, o usar la terminal **cmd** |
| `ModuleNotFoundError: No module named 'streamlit'` | El entorno virtual no está activado | Activarlo: debe aparecer `(venv)` al inicio de la línea |
| `ModuleNotFoundError: No module named 'matrices'` en las pruebas | Se ejecutó desde la carpeta `pruebas/` | Ejecutar desde la carpeta del proyecto: `python -m pruebas.todas` |
| La app muestra «Todavía no hay reservas» | No se cargaron los datos simulados | Presionar *Cargar datos simulados* o ejecutar `python datos_simulados.py` |
| `Port 8501 is already in use` | Hay otra app de Streamlit abierta | Cerrar la otra terminal, o `streamlit run app.py --server.port 8502` |
| Los valores no coinciden con el guion | La base no partió desde cero | Borrar `datos\asiscamp.db` y volver a cargar los datos simulados |
| `del datos\asiscamp.db` dice que no existe | Es la primera vez | No es un error: seguir con `python datos_simulados.py` |

### 4.3. Registro del ensayo

| Integrante | Fecha | ¿Pasaron las 39 pruebas? | ¿El guion coincidió? | Problemas encontrados |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |

---

## 5. Preguntas y respuestas para la defensa

Las respuestas son cortas a propósito: hay que poder decirlas con las propias palabras. Entre paréntesis, dónde está el código.

### Bloque A · Modelo y NumPy

**A1. ¿Qué contienen M, P y R?**
Tres matrices de 0 y 1 de tamaño s × n (unidades × noches). M: noches confirmadas. P: noches retenidas por pendientes. R: celdas confirmadas de clientes recurrentes. Se cumple r_ij ≤ m_ij (R solo marca donde M tiene 1) y m_ij + p_ij ≤ 1 (una noche no puede estar confirmada y pendiente a la vez).

**A2. ¿Por qué las pendientes están en P y no en M?**
Para que M tenga solo estadías seguras: así o(j), u(i) e I no cambian de fórmula y no cuentan reservas que tal vez no se concreten. Pero P sí se usa al validar, para que una pendiente bloquee la unidad (como el lápiz del dueño en el cuaderno).

**A3. ¿Por qué NumPy numera desde 0 y qué hicimos con eso?**
Las fórmulas dicen «sitio 1, noche 1», pero en NumPy la primera fila es la 0. Si se escribe `M[1, 1]` pensando en «sitio 1, noche 1», se marca el sitio 2 y la noche 2, sin ningún error. Por eso la conversión está solo en `matrices.numero_a_indice()` (resta 1) e `indice_a_numero()` (suma 1). Nunca se escribe `- 1` o `+ 1` a mano.

**A4. ¿Cómo se comprueba la disponibilidad?**
Con conjuntos de Python: `set(noches_solicitadas) & set(noches_ocupadas)`. El operador `&` es la intersección ∩. Si el resultado está vacío, se acepta; si no, esas son las noches en conflicto (`matrices.noches_en_conflicto`).

**A5. ¿Qué significa `M[:, j]`?**
La columna j completa: `:` significa «todas las filas». Su suma es Σᵢ m_ij, las unidades ocupadas en la noche j (`pagina_panel.py`). Del mismo modo, `M[i]` o `M[i, :]` es la fila i.

**A6. ¿Qué hacen `axis=0` y `axis=1`?**
`M.sum(axis=0)` suma «hacia abajo»: un resultado por columna (por noche) = Σᵢ m_ij, base de o(j). `M.sum(axis=1)` suma «hacia el lado»: un resultado por fila (por unidad) = Σⱼ m_ij, base de u(i). En `indicadores.py` cada una está también con un ciclo `for`, y las pruebas comprueban que dan lo mismo.

**A7. ¿Cómo se calcula I = tᵀ · M · f?**
`(t @ M) @ f`. El operador `@` es la multiplicación de matrices. `t @ M` da el ingreso base de cada noche (vector de n valores) y al multiplicar por f se aplica el factor de cada noche y se suma todo. Dimensiones: (1 × s)(s × n)(n × 1) = 1 × 1. En el caso de la Etapa 2: tᵀ·M = (10.000; 15.000; 25.000) e I = 10.000 · 1 + 15.000 · 1,5 + 25.000 · 1,5 = 70.000.

**A8. ¿Para qué sirve `raise ValueError` en `comprobar_dimensiones`?**
Si t no tiene s valores o f no tiene n, la multiplicación daría un error difícil de entender o un resultado equivocado. `raise` detiene el programa con un mensaje claro («f debe tener 3 valores…»). En la prueba se usa `try` / `except ValueError` para comprobar que el error efectivamente ocurre (`prueba_dimensiones_incorrectas`).

**A9. ¿Qué pasa con p(j) en una noche sin ocupación?**
Σᵢ m_ij = 0, así que p(j) = 0/0 no está definida. La función devuelve `None` y la app muestra «Sin datos». No se usa 0, porque entonces 1 − p(j) = 100 % diría que todos los clientes fueron nuevos en una noche sin clientes (O-20). En los datos simulados pasa en las noches 19 y 20.

**A10. ¿Por qué `float(...)` en `proporcion_recurrentes`?**
La división de dos números de NumPy da un número de tipo NumPy. `float()` lo convierte en un número normal de Python, igual al que devuelve la versión con `for`, para que la comparación entre ambas versiones sea directa.

**A11. ¿Qué hace `.all()` en `cumple_condiciones`?**
`R <= M` compara las dos matrices **celda por celda** y da otra matriz del mismo tamaño con `True` o `False`. `.all()` devuelve `True` solo si **todas** sus celdas son `True`; basta un `False` para que dé `False`. Así, `(R <= M).all()` responde en una línea «¿se cumple r_ij ≤ m_ij en todas las celdas?», y `(M + P <= 1).all()` responde «¿se cumple m_ij + p_ij ≤ 1 en todas?» (`matrices.cumple_condiciones`, con su prueba en `prueba_modelo.py`).

### Bloque B · Reservas y SQLite

**B1. ¿Por qué SQLite y por qué una sola tabla?**
Viene incluido con Python (módulo `sqlite3`), guarda en un archivo y sobrevive al cerrar la app. Una sola tabla, `reservas`, es la **única fuente de verdad**: las matrices se calculan desde ella y nunca se guardan aparte (O-18).

**B2. ¿Por qué no se usa `DELETE`?**
Porque una reserva cancelada debe quedar en el historial del cliente. Se cambia su estado a «cancelada» con `UPDATE` y ya no ocupa celdas.

**B3. ¿Por qué las consultas usan `?`?**
Si el SQL se arma pegando textos, un apóstrofo (`O'Higgins`) lo rompe, y un texto malicioso puede cambiar la consulta (inyección SQL). Con `?`, `sqlite3` trata el valor siempre como dato. Hay una prueba con «Bernardo O'Higgins» (`prueba_apostrofo_en_nombre`).

**B4. ¿Cómo se reconstruyen M, P y R desde la tabla?**
`reservas.reconstruir_matrices()` crea tres matrices de ceros y, por cada reserva no cancelada, aplica la transición «nueva → su estado» con `actualizar_matrices()`: las confirmadas marcan M y R; las pendientes, P. Es la misma función que implementa la tabla de transiciones de la Etapa 2.

**B5. ¿Por qué se saltan las canceladas al reconstruir?**
Si una cancelada se aplicara como «poner ceros», podría borrar las celdas de otra reserva que después tomó esas mismas noches, y el resultado dependería del orden de la lista. Hay una prueba con ese caso en los dos órdenes (`prueba_cancelada_no_borra_otra_reserva`).

**B6. ¿Cómo se decide si un cliente es recurrente?**
Al **confirmar**: c = 1 si en la tabla ya existe **otra** reserva confirmada con el mismo teléfono; si no, c = 0. Se guarda en `tipo_cliente` y no se recalcula (decisión del equipo sobre O-01). Ejemplo: Lucas Araya tenía una pendiente creada antes; al confirmarla después de otra confirmada, quedó recurrente.

**B7. ¿Cómo se maneja el teléfono?**
Es obligatorio. Se quitan espacios y símbolos; si quedan 11 dígitos que empiezan con 56 (copiado desde WhatsApp), se quita el 56. Debe quedar con 9 dígitos y se guarda como `+56XXXXXXXXX` (O-21). Así `9 1234 5678` y `+56 9 1234 5678` son el mismo cliente.

**B8. ¿Qué se valida antes de confirmar una pendiente?**
Que siga «pendiente» en la tabla y que sus noches no choquen con **otra** reserva confirmada o pendiente del mismo sitio. Si algo falla, no se modifica nada (`prueba_confirmar_pendiente_que_ya_no_es_valida`).

**B9. ¿Por qué se vuelve a leer la tabla antes de registrar (O-22)?**
Si la app está abierta en dos pestañas, cada una tiene sus propias matrices en la sesión. Releer la tabla justo antes de validar evita aceptar una doble reserva con matrices desactualizadas.

**B10. ¿Qué es `historial[-1]`?**
El último elemento de la lista (el índice −1 cuenta desde el final). En `clientes.listar_clientes` se usa para mostrar el nombre de la reserva más reciente del cliente.

### Bloque C · Interfaz

**C1. ¿Por qué se necesita `st.session_state`?**
Streamlit vuelve a ejecutar el archivo completo en cada clic, y las variables normales se crean de nuevo. `st.session_state` es un diccionario que sobrevive entre clics: ahí están la lista de reservas y M, P y R. `inicializar_estado()` las carga solo la primera vez.

**C2. ¿Qué hacen `recargar_datos()` y `st.rerun()` después de una acción?**
`recargar_datos()` vuelve a leer la tabla y reconstruye M, P y R en la sesión. `st.rerun()` vuelve a dibujar la página de inmediato con esos datos nuevos. El mensaje («Reserva N° 37 registrada…») se guarda antes en la sesión para mostrarlo después del `rerun`.

**C3. ¿Qué significa pasar una función como parámetro (`format_func=...`)?**
Se pasa el **nombre** de la función, sin paréntesis. Streamlit la llama por su cuenta con cada opción. Ejemplo: en el selector de noche, las opciones son los números 1 a 31 y `format_func=estado_app.etiqueta_noche` convierte cada número en «Noche 8 · vie 08-01-2027». La opción elegida sigue siendo el número. Si se escribiera `etiqueta_noche()` con paréntesis, se llamaría a la función en ese momento (y daría error, porque le falta el número).

**C4. ¿Y `style.map` y `Styler.apply`?**
Es la misma idea, pero con pandas. `tabla.style.map(estilo_estado, subset=["Estado"])` llama a `estilo_estado` con **cada celda** de esa columna y usa el CSS que devuelve. `tabla.style.apply(colorear, axis=None)` llama a `colorear` **una sola vez con toda la tabla** y espera otra tabla del mismo tamaño con el CSS de cada celda (calendario).

**C5. ¿Cómo puede `colorear` usar M y P si no los recibe como parámetros?**
Se definieron afuera, en el nivel superior de `pagina_disponibilidad.py`. Una función puede **leer** las variables definidas fuera de ella. Solo las lee; no las modifica.

**C6. ¿Por qué pandas solo en la interfaz (O-27)?**
Los cálculos del modelo se hacen con NumPy (`indicadores.py`). pandas solo recibe esos resultados ya calculados para mostrarlos: tablas, gráficos y el calendario con colores (`Styler`), sin escribir CSS personalizado.

**C7. ¿Por qué la app muestra `$2.610.000` si Python escribe `2,610,000`?**
Python usa el formato de EE. UU.: `f"{2610000:,}"` da `"2,610,000"` y `f"{44.2:.1f}"` da `"44.2"`. Las funciones `formato_pesos()` y `formato_porcentaje()` de `estado_app.py` intercambian comas y puntos con `.replace`. Toda la app usa solo esas dos funciones, y hay una prueba (`prueba_formatos`).

**C8. ¿Por qué `st.navigation` y la carpeta `paginas/` (y no `pages/`)?**
Con `pages/`, Streamlit llamaba «app» al panel. Con `st.navigation`, `app.py` define el nombre y el ícono de cada página y hace una sola vez lo que todas comparten (configuración, carga de datos y menú lateral).

**C9. ¿Cómo se usaron los mockups de Figma?**
Solo como referencia **visual** (O-26): colores, distribución y componentes. Sus reglas y cifras contradecían la Etapa 2 (contaban pendientes en la ocupación y el ingreso, y usaban RUT), así que se siguieron las fórmulas. Los colores se aplicaron con el tema de Streamlit (`.streamlit/config.toml`), sin CSS.

**C10. ¿Por qué la fila o(j) del calendario no cambia al filtrar «Quinchos»?**
El filtro solo cambia qué filas se **ven**. o(j) se calcula siempre con las 10 unidades; separar indicadores por tipo de unidad no está aprobado (O-04).

**C11. ¿Dónde se ven las matrices del modelo en la app?**
En la página **Modelo matemático** (última del menú). Tiene una pestaña por matriz (M, P, R y M − R) con sus 0 y 1: filas = unidades S-01 … Q-02, columnas = noches 1 … 31, y las celdas con 1 en verde. Bajo cada una está su definición de la Etapa 2 y cuántas celdas valen 1 (con los datos simulados: M = 137, P = 9, R = 43 y M − R = 94 de 310). Al final aparecen las dos condiciones (r_ij ≤ m_ij y m_ij + p_ij ≤ 1) en un mensaje verde (`st.success`), o rojo (`st.error`) si alguna no se cumpliera. El calendario de *Disponibilidad* no es una matriz del modelo: **combina** M (rojo) y P (amarillo) y escribe el número de reserva. En la demostración se ve cómo una reserva confirmada cambia celdas de M de 0 a 1 (guion, pasos 1 y 3).

**C12. ¿Qué hace `st.tabs`?**
Crea pestañas: `pestana_m, pestana_p, pestana_r, pestana_nuevos = st.tabs(["M", "P", "R", "M − R"])` devuelve una «caja» por pestaña, y lo que se escribe dentro de `with pestana_m:` aparece solo al hacer clic en esa pestaña. Streamlit envía el contenido de todas a la vez; cambiar de pestaña no vuelve a ejecutar el script.

### Bloque D · Pruebas y retrospectiva

**D1. ¿Cómo funcionan las pruebas con `assert`?**
`assert condición` no hace nada si la condición es verdadera, y detiene el programa con `AssertionError` si es falsa. Cada prueba prepara datos, llama a una función y comprueba el resultado esperado. Ejemplo: `assert casi_iguales(I, 70000)`.

**D2. ¿Qué es AppTest?**
Una herramienta incluida en Streamlit que ejecuta la app **sin navegador** y permite escribir en los campos y hacer clic desde Python: `at = AppTest.from_file("../app.py").run()`, luego `at.text_input[0].input("Ana")` y `at.button[0].click().run()`. Con ella se prueban las 7 páginas, el registro, el conflicto, confirmar, cancelar y la persistencia (`prueba_interfaz.py`).

**D3. ¿Cómo prueban que los datos persisten al cerrar la app?**
Se registra una reserva con AppTest y luego se abre una sesión **nueva** (como cerrar y abrir la app). La reserva sigue ahí y la matriz M de la app es igual a la reconstruida desde la tabla (`prueba_persistencia_al_reabrir`).

**D4. ¿Las pruebas modifican los datos reales?**
No. Usan bases aparte (`datos/prueba_*.db`) que se borran al terminar. Lo verificamos comparando la huella (md5) del archivo real antes y después.

**D5. Cuenten un error real que encontraron con las pruebas: el de la ruta por defecto.**
Las funciones tenían `ruta=configuracion.RUTA_BASE_DATOS` como valor por defecto. Python calcula ese valor **una sola vez, al importar el módulo**. Cuando se ejecutaban todas las pruebas juntas, las de reservas importaban `base_datos.py` primero; el cambio de ruta que hacían después las pruebas de la interfaz llegaba tarde, y esas pruebas **escribieron en la base real**. Por separado no pasaba. La solución fue `ruta=None` y que `conectar()` lea la ruta **al llamarse**. Lección: los valores por defecto se fijan al definir la función, y conviene ejecutar todas las pruebas juntas.

**D6. ¿Las pruebas siempre tenían razón?**
No. Dos veces falló una prueba porque **el valor esperado que escribimos estaba mal** (una matriz R de prueba y un conteo de estados), no el código. Una prueba compara lo esperado con lo calculado; cuando no coinciden, hay que revisar ambos.

**D7. ¿Qué son las observaciones O-01 a O-28?**
Inconsistencias o vacíos de las Etapas 1 y 2 detectados durante el desarrollo. No se corrigieron por cuenta propia: algunas tienen decisión del equipo, otras una solución provisoria en el código y otras quedan abiertas para la retrospectiva de la Etapa 3 (resumen en la sección 7).

**D8. ¿Cuál es el caso abierto más importante?**
O-01, la cancelación: Martina Soto confirmó una segunda reserva (recurrente) y la canceló; la app la muestra como «Nuevo» porque solo mira las confirmadas. La regla no dice si eso es correcto. Está con sus datos en el README.

### Preguntas generales (cualquiera puede recibirlas)

**G1. ¿Qué problema resuelve ASISCAMP?** Las dobles reservas, no saber la disponibilidad, no estimar el ingreso de la temporada y perder el historial de clientes, porque los campings anotan en cuaderno y celular.

**G2. ¿Cuál es el objetivo general y qué cumple el prototipo?** Objetivo (ajustado según la retroalimentación del docente, O-28): «Desarrollar un prototipo web en Python (Streamlit) basado en matrices de ocupación y cálculo de ingresos, que valide la disponibilidad de las reservas de sitios y quinchos de campings de Coquimbo, calcule la ocupación diaria y por sitio, estime el ingreso de la temporada y determine la proporción de clientes nuevos y recurrentes, para apoyar las decisiones del administrador.» El prototipo cumple cada parte: valida la disponibilidad con N_solicitadas ∩ N_ocupadas = ∅, calcula o(j) y u(i), estima I = tᵀ·M·f y determina p(j) y M − R, todo a partir de las matrices M, P y R. (La Etapa 1 decía «Diseñar un modelo matemático…»; el modelo sigue siendo la base del prototipo.)

**G3. ¿Qué no hace?** No vence las pendientes automáticamente (O-02), no valida la capacidad (O-03), no calcula el personal requerido y trabaja con datos simulados para un solo administrador (README, sección 12).

**G4. ¿Qué pasaría si se cambia un valor de f?** Cambia el ingreso I de las noches afectadas, pero no la ocupación: f solo multiplica la tarifa. Ejemplo del guion: una reserva de viernes y sábado en un sitio suma 15.000 × (1,5 + 1,5) = 45.000.

---

## 6. Errores que encontramos durante el desarrollo (y qué aprendimos)

| Fase | Qué pasó | Cómo se detectó | Qué aprendimos |
|---|---|---|---|
| 3 | Una prueba de «Sin datos» falló: la matriz R de prueba estaba mal escrita | `AssertionError` | Revisar también el valor esperado de la prueba |
| 4 | Un conteo de estados esperado estaba mal (12/3/2, no 11/4/2) | `AssertionError` | Ídem; contar a mano antes de escribir la prueba |
| 4 | Las canceladas al reconstruir dependían del orden de la lista | Revisión del equipo | Hacer explícitas las reglas, aunque «ya funcione» |
| 4 | El teléfono copiado desde WhatsApp (`+56 …`) se rechazaba | Revisión del equipo | Pensar en cómo llegan los datos reales (entrevista) |
| 5 | El mensaje de conflicto aparecía dos veces | Prueba con AppTest | Probar la interfaz como usuaria |
| 5 | El calendario con `st.dataframe` no se veía en capturas; las celdas cortaban «S-01» | Capturas de pantalla | Elegir el componente según el uso (`st.table` para una tabla fija) |
| 6 | Las pruebas juntas escribían en la base real (ruta por defecto) | Huella md5 del archivo | Valores por defecto se fijan al importar; ejecutar todas las pruebas juntas |
| 6 | Restas de 1 escritas a mano fuera de `matrices.py` | Revisión de complejidad | Respetar las reglas propias en todo el código, no solo en el modelo |

---

## 7. Sección 4 del README resumida para la Etapa 3 (O-01 a O-28)

Una línea por observación: **qué teníamos** en las Etapas 1 y 2, **qué detectamos** y **qué decidimos** (o si sigue abierta). El detalle de cada una está en la sección 4 del README.

**Leyenda de la última columna:** ✅ decisión del equipo aplicada · 🟡 solución provisoria en el código (sigue abierta) · ⬜ abierta, sin cambios en el código.

| ID | Qué teníamos | Qué detectamos | Qué decidimos | |
|---|---|---|---|---|
| O-01 | c = 1 si el teléfono está en «una reserva confirmada anterior» | «Anterior» y el momento del cálculo eran ambiguos; la cancelación no está definida | c se calcula al confirmar (otra confirmada con el mismo teléfono) y se guarda. Cancelación abierta: caso Martina | ✅ / ⬜ |
| O-02 | Las pendientes «vencen en 1 o 2 días» | Sin plazo exacto, sin fecha de creación ni mecanismo | Se guarda `fecha_creacion`; se confirman o cancelan a mano, sin vencimiento automático | 🟡 |
| O-03 | El número de personas sirve «para validar la capacidad» | No hay variable de capacidad ni condición en el modelo | Se registra el número de personas, sin validar | 🟡 |
| O-04 | Una matriz por **noches** para sitios y quinchos | Los quinchos se arriendan por día; o(j) los mezcla | Cada fila es una unidad arrendable por jornada, con la misma lógica; la diferencia de precio va en t | ✅ |
| O-05 | M, P y R se actualizan al registrar | Una celda no dice a qué reserva pertenece: sin registro no se puede cancelar ni confirmar | Tabla `reservas` en SQLite como registro; falta documentarla en el informe | 🟡 |
| O-06 | El abono aparece en la entrevista; I = ingreso estimado | El modelo no incluye el abono; I es comprometido, no dinero recibido | Abierta | ⬜ |
| O-07 | t = «tarifa por sitio» | Puede entenderse como precio de toda la temporada | Abierta (el prototipo usa tarifa por noche) | ⬜ |
| O-08 | Se explicita r_ij ≤ m_ij | Falta m_ij + p_ij ≤ 1 | Las pruebas lo verifican; falta escribirlo en el documento | 🟡 |
| O-09 | Ejemplo numérico con o(j) e I | Faltan u(i), p(j) y una R de ejemplo | Abierta (las pruebas usan esos valores solo como datos de prueba) | ⬜ |
| O-10 | o(j) y u(i) con sumatorias | La pregunta pide notación con vectores y matrices | Abierta | ⬜ |
| O-11 | La fecha de llegada «se convierte al número de noche» | Sin fecha de inicio ni regla de salida | Noche 1 = fecha de inicio; la noche de salida no se ocupa | 🟡 |
| O-12 | «Simplifica la validación de conflictos» | Agregar P la hace un poco más compleja | Abierta (redacción) | ⬜ |
| O-13 | Retrospectiva de la Etapa 2 | No menciona que se agregaron nombre y personas al formulario | Abierta (redacción) | ⬜ |
| O-14 | Documento de la Etapa 1 | Pie «Física Mecánica», errata y símbolos perdidos | Abierta (forma) | ⬜ |
| O-15 | Bibliografía (Rosen, Lay) | Falta año y edición (APA) | Abierta (forma) | ⬜ |
| O-16 | Consulta al profesor como «fuente de información» | Es una validación docente, no una fuente | Abierta (forma) | ⬜ |
| O-17 | La Etapa 1 define 3 gráficos e I | La Etapa 2 no los menciona | Abierta en el documento; el prototipo implementa los 3 gráficos | ⬜ |
| O-18 | No se indicaba dónde ni cómo se guardan las reservas | Matrices y registro separados podrían quedar distintos (cuaderno vs. celular) | SQLite, una tabla como única fuente de verdad; M, P y R se reconstruyen | ✅ |
| O-19 | `noche_llegada` se guarda como número | Depende de la fecha de inicio: si esta cambia, las reservas se desplazan | No cambiar la fecha de inicio con reservas cargadas | 🟡 |
| O-20 | Sin ocupación, p(j) se muestra «0 o sin datos» | Con 0, el gráfico diría 100 % de clientes nuevos en una noche vacía | El prototipo muestra «Sin datos» y no grafica la noche; falta corregir el documento | 🟡 |
| O-21 | x = teléfono del cliente | Sin formato: el mismo cliente podía quedar como dos; un teléfono vacío uniría a todos | Obligatorio, 9 dígitos (se acepta con +56), guardado como `+56XXXXXXXXX` | ✅ |
| O-22 | Matrices en la sesión de cada pestaña | Una pestaña desactualizada podía aceptar una doble reserva | Releer la tabla antes de validar una reserva nueva | ✅ |
| O-23 | Indicadores de la Etapa 2 | El panel usa indicadores no documentados (disponibles, retenidas, % temporada) | Implementados como derivados de M y P; falta documentarlos | 🟡 |
| O-24 | f «valora distinto las noches de alta demanda» | No se dice qué noches ni qué tarifas | Valores simulados: f = 1,5 viernes y sábados; sitios $15.000, quinchos $25.000 | 🟡 |
| O-25 | Nombre de la Etapa 1 y de la Etapa 2 | Son distintos y no se explica el cambio | Abierta (forma) | ⬜ |
| O-26 | Mockups de Figma | Contaban pendientes en ocupación e ingreso, usaban RUT, sin f; afecta todos los gráficos de ocupación | Mockups solo como referencia visual; reglas de la Etapa 2 | ✅ |
| O-27 | Tecnologías: Python, NumPy, Streamlit, Figma, GitHub | El calendario con colores necesitaba pandas (`Styler`) | pandas solo en la interfaz; el modelo usa solo NumPy | ✅ |
| O-28 | Objetivo: «Diseñar un modelo matemático…» | El profesor indicó que el objetivo debía reflejar el prototipo que se entrega | Objetivo nuevo: «Desarrollar un prototipo web en Python (Streamlit)…»; falta confirmar el texto exacto con el profesor | ✅ |

**Resumen (28):** 8 con decisión del equipo (O-01 en su regla de clasificación, O-04, O-18, O-21, O-22, O-26, O-27 y O-28), 9 con solución provisoria en el código (O-02, O-03, O-05, O-08, O-11, O-19, O-20, O-23 y O-24) y 11 abiertas sin cambios en el código (O-06, O-07, O-09, O-10, O-12 a O-17 y O-25; la mayoría de redacción o forma del documento). Todas siguen «Pendiente de revisión» hasta incorporarlas formalmente en la Etapa 3.

**Sugerencia para la retrospectiva:** priorizar las de tipo modelo con prioridad alta que siguen abiertas: **O-01** (cancelación, con el caso de Martina), **O-02** (vencimiento de pendientes) y **O-03** (capacidad).

---

## 8. Lista de verificación antes de presentar

- [ ] Las cuatro integrantes ejecutaron el guion en su computador (tabla 4.3 completa).
- [ ] Ensayaron la presentación completa con cronómetro: 8 minutos (máximo 10), con el [guion corto](guion_presentacion.md) en la demostración.
- [ ] Cada una puede decir la retrospectiva de un minuto (sección 3.3) y el objetivo general nuevo.
- [ ] El texto del objetivo general está confirmado con el profesor (O-28).
- [ ] `python -m pruebas.todas` pasa (39 pruebas) en el computador de la presentación.
- [ ] La base parte desde cero: `datos/asiscamp.db` borrado y `python datos_simulados.py` ejecutado.
- [ ] Cada responsable repasó las preguntas de su bloque **y** de los otros tres.
- [ ] Están a mano: README (sección 4), este documento, el guion y las capturas (por si falla la demo en vivo).
- [ ] Reparto de bloques completado en la tabla de la sección 3.
- [ ] La sección 4 del README está lista como insumo para la Etapa 3.
