# ASISCAMP · Especificación de diseño (mockups de Figma)

Guía para la Fase 5 (interfaz en Streamlit).

> **Decisión del equipo (O-26):** los mockups son una referencia **visual** (distribución, colores, componentes).
> Las **reglas y los cálculos** salen de la Etapa 2 y del README (sección 7), nunca de las imágenes.
> Los números que aparecen en las imágenes (28 %, $1.024.000, RUT, etc.) son de una versión anterior y **no sirven como prueba**.

- Archivo Figma: https://www.figma.com/design/PCulKFLcru1VWKX5hdA7A9
- Viewport de referencia: escritorio, 1440 × 900 px.

## Imágenes

| Archivo | Pantalla | Qué tomar de la imagen | Qué NO tomar (ajustar en Figma cuando se pueda) |
|---|---|---|---|
| `Pantalla 1 · Dashboard.png` | Panel principal | 4 tarjetas KPI arriba, gráfico de ocupación diaria, tarjeta de ingreso | Ingreso con pendientes; barras de ocupación diaria con pendientes (ej.: 28 nov = 42 %; según el modelo, 25 %); "Actividad reciente"; "Movimientos de hoy" |
| `Pantalla 2 · Reservas.png` | Reservas | Tabla de reservas, etiquetas de estado, filtro por estado | RUT, "Exportar CSV", paginación, columna "Monto" |
| `Pantalla 3 · Disponibilidad.png` | Calendario | Matriz unidades × noches, colores, leyenda, número de reserva en las celdas, **agrupación de filas en Sitios y Quinchos** con el filtro «Todas / Sitios / Quinchos» | Fila «Ocupación por noche» y columna «Ocup.» con pendientes (ej.: S-01 = 50 %; según el modelo, 21 %) |
| `Pantalla 4 · Registrar reserva.png` | Registrar reserva | Dos bloques (cliente / estadía), panel de validación a la derecha, selector Pendiente/Confirmada, **resumen con la fecha de salida calculada** | RUT, correo, fecha de salida **como campo de ingreso** (se ingresa k), validación de capacidad |
| `Pantalla 5 · Reportes.png` | Indicadores | Barras de ocupación por unidad, tarjetas KPI, bloque de clientes nuevos/recurrentes | Ocupación por unidad con pendientes, dona por estado, ingresos por tipo de unidad, "Ticket promedio", ingreso con pendientes |
| `componentes.png` | Biblioteca de componentes | Botones, campos, etiquetas, avisos | — |
| *(no hay mockup)* | Clientes | Usar el estilo de la tabla de Reservas | — |

## Pantallas y navegación

Menú lateral (`st.navigation` en `app.py`; páginas en `paginas/`):

| Página | Archivo | Contenido (según el plan de desarrollo) |
|---|---|---|
| Panel principal | `paginas/pagina_panel.py` | Selector de noche j (o «Mes completo»: noches-unidad s × n, Σᵢⱼ m_ij, Σᵢⱼ p_ij y disponibles); unidades totales (s), ocupadas (Σᵢ m_ij), **retenidas por pendientes** (Σᵢ p_ij) y disponibles (s − Σᵢ m_ij − Σᵢ p_ij); reservas confirmadas y pendientes; % de ocupación de la temporada; ingreso estimado mensual I (bajo una línea divisoria «Totales del mes», porque no dependen de la noche elegida); gráficos de o(j) y u(i) |
| Reservas | `paginas/pagina_reservas.py` | Tabla del registro con filtro por estado; botones **Confirmar** (solo pendientes) y **Cancelar** (pendientes y confirmadas) |
| Registrar reserva | `paginas/pagina_registrar.py` | Formulario (se ingresa la cantidad de noches k) y mensaje de validación de disponibilidad. El resumen muestra la **fecha de salida calculada** = fecha de llegada + k días (solo informativa, no se guarda) |
| Disponibilidad | `paginas/pagina_disponibilidad.py` | «Calendario de disponibilidad (M y P)»: combina M (rojo) y P (amarillo) con el N° de reserva y leyenda; filas agrupadas en Sitios y Quinchos, con filtro «Todas / Sitios / Quinchos» (ver nota) |
| Clientes | `paginas/pagina_clientes.py` | Nombre, teléfono, historial de reservas y clasificación nuevo/recurrente |
| Reportes | `paginas/pagina_reportes.py` | Barras de o(j); barras de u(i); **barras apiladas p(j) y 1 − p(j)** por noche («Sin datos» en noches sin ocupación); ingreso I |
| Modelo matemático | `paginas/pagina_modelo.py` | Sin mockup. `st.tabs` con M, P, R y M − R mostradas con 0 y 1 (`st.dataframe`; celdas con 1 en el verde de las barras `#3A7455`, celdas con 0 sin color). Bajo cada una, su definición de la Etapa 2 y «Celdas con 1: X de 310». Al final, las condiciones r_ij ≤ m_ij y m_ij + p_ij ≤ 1 con `st.success` / `st.error` (`matrices.cumple_condiciones`) |

> **Nota sobre la agrupación (O-04):** agrupar o filtrar filas es solo una forma de **ver** la matriz y no contradice la O-04, que se refiere a no separar los **indicadores**. Por eso, la fila de ocupación por noche muestra siempre o(j) calculada con **todas** las unidades (s), aunque el filtro muestre solo sitios o solo quinchos. El tipo de cada unidad se lee de `configuracion.py`.

Estructura común: título de página (`st.title`) con una línea de subtítulo (`st.caption`) y, en el menú lateral, el nombre del camping y las fechas de la temporada (leídas de `configuracion.py`).

Fuera del alcance (anotado como mejora futura en el README): inicio y cierre de sesión, perfil, notificaciones, actividad reciente, movimientos del día, exportar CSV/reportes, paginación, ticket promedio, separación de indicadores por tipo de unidad.

## Tokens

### Color

| Token | Hex | Uso |
|---|---|---|
| brand/forest-900 | `#163225` | Fondo del menú lateral |
| brand/forest-800 | `#1E4332` | Tarjetas dentro del menú lateral |
| brand/forest-700 | `#2B5C43` | **Color primario**: botones, ítem activo, enlaces |
| brand/forest-600 | `#3A7455` | Barras de gráficos |
| brand/forest-100 | `#E2EDE5` | Fondos suaves |
| brand/forest-50 | `#F0F5F1` | Chips de icono neutros |
| accent/ochre-600 | `#A9741F` | Ingresos, recurrentes |
| accent/ochre-100 | `#F5EAD5` | Fondo de chips ocre |
| neutral/bg | `#F5F3EE` | Fondo de la app |
| neutral/surface | `#FFFFFF` | Tarjetas |
| neutral/surface-muted | `#FAF8F4` | Encabezados de tabla |
| neutral/border | `#E3DED3` | Bordes |
| neutral/border-strong | `#CBC4B5` | Borde de inputs |
| text/primary | `#1B2620` | Texto principal |
| text/secondary | `#55635B` | Texto secundario |
| text/muted | `#8A948E` | Ayudas, fechas |
| text/on-dark-muted | `#A7BFB1` | Texto inactivo en el menú lateral |

### Estados (regla fija en todo el producto, siempre color + texto)

| Estado | Etiqueta (texto / fondo) | Celda de matriz |
|---|---|---|
| Disponible | `#24804B` / `#E0F2E7` | `#C4E7D1` |
| Confirmada | `#B9362F` / `#FBE4E2` | `#CF4740` (texto blanco) |
| Pendiente | `#9A6A00` / `#FCF0CF` | `#EFBC3F` (texto oscuro) |
| Cancelada | Texto gris (`text/muted`) | No se muestra en la matriz |
| Info (avisos) | `#2C6491` / `#E2EDF6` | — |

### Tipografía, espaciado y radios

Referencia de Figma: Inter; H1 Bold 24, H2 Semi Bold 18, cuerpo 14, leyendas 12. Radios: 8 (botones), 12 (tarjetas).
En Streamlit se usa la tipografía y el espaciado propios del tema; **no se escribe CSS personalizado** (plan, sección 7).

## Componentes → Streamlit

| Componente Figma | Implementación |
|---|---|
| Menú lateral | `st.navigation` con `st.Page` (nombre e ícono de cada página) + `st.sidebar` |
| Colores generales | Tema en `.streamlit/config.toml` (`primaryColor`, `backgroundColor`, etc.), sin CSS |
| Tarjeta KPI | `st.metric` dentro de `st.columns(4)` y `st.container(border=True)` |
| Botón primario / secundario | `st.button(type="primary")` / `st.button()`; `st.form_submit_button` en formularios |
| Campos | `st.text_input` (nombre, teléfono), `st.selectbox` (unidad), `st.date_input` (llegada), `st.number_input` (noches y personas) |
| Selector Pendiente / Confirmada y filtro Todas / Sitios / Quinchos | `st.radio(horizontal=True)` |
| Avisos | `st.success` / `st.error` / `st.info` / `st.warning` |
| Tabla de reservas y clientes | `st.dataframe` |
| Matriz de disponibilidad | DataFrame de pandas armado desde M y P (ya calculadas con NumPy) + `Styler.apply`, mostrado con `st.table` para colorear cada celda con los colores de estado; número de reserva en la celda; leyenda (O-27) |
| Gráficos | `st.bar_chart` (o(j), u(i) y barras apiladas p(j) / 1 − p(j)) |

## Reglas de negocio (Etapa 2 y decisiones del equipo)

1. **Noches:** la noche 1 es la fecha de inicio de la temporada. Una reserva con llegada en la noche a y k noches ocupa a, …, a + k − 1; el día de salida no se cuenta (O-11, provisoria).
2. **Sitios y quinchos** son unidades arrendables por jornada con la misma lógica; la diferencia de precio está solo en t (O-04).
3. **M y P son matrices separadas** de 0 y 1. Las pendientes bloquean la unidad, pero **no** cuentan como ocupación ni como ingreso.
4. **Ocupación diaria:** o(j) = (1/s) · Σᵢ m_ij (solo confirmadas).
5. **Ingreso estimado:** I = tᵀ · M · f (solo confirmadas, con el factor f de cada noche).
6. **Cliente = teléfono**, obligatorio, guardado como `+56` + 9 dígitos (O-21).
7. **Tipo de cliente:** se calcula al confirmar; recurrente si ya existe otra reserva **confirmada** con el mismo teléfono (O-01).
8. **Validaciones al registrar:** la unidad existe, la llegada está en la temporada, k ≥ 1, a + k − 1 ≤ n y sin cruce con confirmadas ni pendientes. **No** se valida la capacidad (O-03).
9. **Proporción de recurrentes:** p(j) = Σᵢ r_ij / Σᵢ m_ij; si no hay ocupación, «Sin datos» y la noche no se grafica.

## Datos de ejemplo

Parámetros simulados aprobados (en `configuracion.py`):

| Parámetro | Valor |
|---|---|
| Temporada | 1 al 31 de enero de 2027 → n = 31 |
| Unidades | S-01 a S-08 (sitios) y Q-01, Q-02 (quinchos) → s = 10 |
| t | $15.000 por noche (sitios), $25.000 por jornada (quinchos) |
| f | 1,5 viernes y sábados; 1 el resto |

Las reservas simuladas se definen en la Fase 4 (`datos_simulados.py`). Los resultados esperados del panel se calculan con las funciones del modelo y se verifican en las pruebas; no se copian de las imágenes.

## Resultado esperado obligatorio

Caso de validación de la Etapa 2, pregunta 3 (prueba automática):

| Dato | Valor |
|---|---|
| s, n | 2, 3 |
| t | (10.000; 15.000) |
| f | (1; 1,5; 1,5) |
| M | [[1, 0, 1], [0, 1, 1]] |
| o(j) | (0,5; 0,5; 1) |
| tᵀ · M | (10.000; 15.000; 25.000) |
| **I** | **70.000** |
