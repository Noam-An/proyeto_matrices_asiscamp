# ASISCAMP

> Prototipo de aplicación web para la gestión matricial de la ocupación y reservas de sitios y quinchos en campings de Coquimbo (Python, NumPy y Streamlit).

**Proyecto ABPro – INACAP – Funciones y Matrices**

Integrantes:

- Araceli Javiera Salazar Carrillo – Ingeniería Informática
- Katharine Alejandra Ramos Vega – Ingeniería Informática
- Rocío Daniela Araya Bordones – Ingeniería Informática
- María José Maldonado Vélez – Analista Programador

**Documentos complementarios:** [planificación (Fase 1)](docs/fase1_planificacion.md) · [guion de demostración completo](docs/guion_demo.md) · [guion corto para la presentación](docs/guion_presentacion.md) · [defensa y resumen para la Etapa 3 (Fase 7)](docs/fase7_defensa.md) · [especificación de diseño](docs/mockups/DISENO.md)

---

## Índice

1. Nombre y descripción del proyecto
2. Problemática
3. Objetivo general
4. Errores y aspectos que deben corregirse
5. Tecnologías utilizadas
6. Estructura de carpetas
7. Modelo matemático
8. Funcionalidades
9. Instrucciones de instalación
10. Instrucciones de ejecución
11. Ejemplos de uso
12. Limitaciones y mejoras pendientes

---

## 1. Nombre y descripción del proyecto

**ASISCAMP** es un prototipo de aplicación web donde el administrador de un camping ingresa cada reserva mediante un formulario. El sistema valida la disponibilidad en una matriz de ocupación, alerta en caso de conflicto, actualiza las matrices de ocupación (M), pendientes (P) y clientes recurrentes (R), y presenta un panel con indicadores y gráficos.

El prototipo trabaja con **datos simulados** de un camping de Coquimbo.

## 2. Problemática

Los campings de Coquimbo gestionan sus reservas, su base de clientes y su personal de forma manual o con herramientas informales (cuaderno y celular). No cuentan con un registro estructurado de la ocupación por sitio y por fecha, lo que provoca:

- Dobles reservas.
- Dificultad para conocer la disponibilidad.
- Dificultad para planificar el personal según la demanda.
- Dificultad para estimar los ingresos de la temporada.
- Pérdida del historial de clientes.

## 3. Objetivo general

Desarrollar un prototipo web en Python (Streamlit) basado en matrices de ocupación y cálculo de ingresos, que valide la disponibilidad de las reservas de sitios y quinchos de campings de Coquimbo, calcule la ocupación diaria y por sitio, estime el ingreso de la temporada y determine la proporción de clientes nuevos y recurrentes, para apoyar las decisiones del administrador.

> **Nota:** objetivo ajustado según la retroalimentación del docente (la Etapa 1 decía «Diseñar un modelo matemático…»). Ver O-28: el texto exacto está pendiente de confirmar con el profesor.

---

## 4. Errores y aspectos que deben corregirse

> ⚠️ **IMPORTANTE:** estas observaciones salen de la revisión de las Etapas 1 y 2. **Se reservan para la retrospectiva de la Etapa 3.**
> Están **documentadas, pero NO corregidas ni implementadas**. No deben provocar cambios en el código, las matrices ni las fórmulas actuales hasta que el equipo las apruebe.

### Tratamiento en el prototipo

Ninguna observación cambia las fórmulas del modelo. El código las trata así:

| Observaciones | Tratamiento en el código |
|---|---|
| O-04, O-18 y la regla de clasificación de O-01 | Se aplica la decisión del equipo. La documentación formal queda pendiente para la Etapa 3 |
| O-02, O-03, O-05, O-08, O-11 y O-19 | Solo una solución provisoria mínima (ver tabla siguiente). La observación sigue abierta |
| Resto de O-01 a O-19 (incluidos los casos de cancelación de O-01) | No se implementa ninguna corrección sin aprobación del equipo |
| O-20 en adelante | Registradas. Solo se aplican las que tienen decisión del equipo (O-21, O-22, O-26, O-27 y O-28); el resto espera aprobación |

Notas de implementación provisoria (no resuelven la observación):

| Observación | Solución provisoria en el prototipo |
|---|---|
| O-02 | Se guarda `fecha_creacion`; el administrador confirma o cancela las pendientes a mano. Sin vencimiento automático |
| O-03 | El número de personas se registra, pero no se valida contra la capacidad |
| O-05 | Se usa la tabla `reservas` de SQLite como registro de reservas |
| O-08 | Las pruebas verifican que ninguna celda tenga m_ij = 1 y p_ij = 1 a la vez |
| O-11 | Noche 1 = fecha de inicio de la temporada (definida en `configuracion.py`) |
| O-19 | No se cambia la fecha de inicio una vez cargadas las reservas |

### Resumen

| ID | Observación | Tipo | Prioridad | Estado |
|---|---|---|---|---|
| O-01 | Historial de clientes y cancelaciones | Modelo | Alta | Pendiente de revisión (decisión parcial: regla de clasificación) |
| O-02 | Vencimiento de reservas pendientes | Modelo | Alta | Pendiente de revisión |
| O-03 | Validación de capacidad de los sitios | Modelo | Alta | Pendiente de revisión |
| O-04 | Diferenciación entre sitios y quinchos | Modelo | Media | Pendiente de revisión (decisión: justificar) |
| O-05 | Registro de reservas no explicitado en el modelo | Modelo / documento | Alta | Pendiente de revisión |
| O-06 | Abono e ingreso estimado vs. dinero recibido | Documento | Media | Pendiente de revisión |
| O-07 | Definición del vector de tarifas t | Documento | Media | Pendiente de revisión |
| O-08 | Condición m_ij + p_ij ≤ 1 no explicitada | Documento | Media | Pendiente de revisión |
| O-09 | Ejemplo numérico incompleto | Documento | Media | Pendiente de revisión |
| O-10 | Notación vectorial de o(j) y u(i) | Documento | Baja | Pendiente de revisión |
| O-11 | Numeración de noches, llegada y salida | Modelo / documento | Media | Pendiente de revisión |
| O-12 | Redacción de la pregunta 4 | Documento | Baja | Pendiente de revisión |
| O-13 | Retrospectiva incompleta | Documento | Baja | Pendiente de revisión |
| O-14 | Errores de forma en la Etapa 1 | Forma | Baja | Pendiente de revisión |
| O-15 | Datos bibliográficos incompletos | Forma | Baja | Pendiente de revisión |
| O-16 | Validación docente presentada como fuente | Forma | Baja | Pendiente de revisión |
| O-17 | Gráficos no mencionados en la Etapa 2 | Documento | Baja | Pendiente de revisión |
| O-18 | Persistencia de datos y fuente única | Modelo / documento | Media | Pendiente de revisión (decisión: SQLite simple) |
| O-19 | Noche de llegada depende de la fecha de inicio | Implementación | Baja | Pendiente de revisión |
| O-20 | p(j) en noches sin ocupación: la Etapa 2 permite mostrar 0 | Documento | Media | Pendiente de revisión |
| O-21 | Formato y validación del teléfono | Modelo / implementación | Media | Pendiente de revisión (decisión: obligatorio, formato +56 + 9 dígitos) |
| O-22 | Matrices de la sesión desactualizadas (varias pestañas) | Implementación | Media | Pendiente de revisión (decisión: releer la tabla antes de validar) |
| O-23 | Indicadores del panel no definidos en las Etapas | Documento | Baja | Pendiente de revisión |
| O-24 | Criterio para los valores de t y f | Documento | Baja | Pendiente de revisión |
| O-25 | Nombre del proyecto distinto entre la Etapa 1 y la Etapa 2 | Forma | Baja | Pendiente de revisión |
| O-26 | Los mockups de Figma contradicen el modelo matemático | Diseño / modelo | Alta | Pendiente de revisión (decisión: mockups solo como referencia visual) |
| O-27 | Uso de pandas en la interfaz | Tecnología | Baja | Pendiente de revisión (decisión: solo en las páginas de Streamlit) |
| O-28 | Objetivo general ajustado según el docente | Documento | Media | Pendiente de revisión (decisión: objetivo nuevo; confirmar texto con el profesor) |

---

### O-01. Historial de clientes y cancelaciones

**Origen:** Etapa 2, pregunta 1 (tipo de cliente c).

**Problema:** el cliente recurrente se identifica por el teléfono y por "una reserva confirmada anterior del historial", pero no se precisa:

- Si "anterior" significa *registrada antes* o *con fecha de estadía antes*.
- En qué momento se calcula c: al registrar la pendiente o al confirmarla.
- Qué ocurre al cancelar una reserva confirmada:
  - Un cliente ya registrado podría volver a clasificarse como nuevo si su historial se borra.
  - Al revés, una reserva posterior podría quedar con c = 1 aunque la reserva que la hacía recurrente ya no exista.

**Propuesta original (no aplicada):** calcular c **al confirmar**; "anterior" = registrada antes en el historial; una vez asignado, c no se recalcula. El historial conserva las reservas canceladas (con estado "cancelada") para no perder al cliente.

**Decisión parcial del equipo (regla de clasificación):**

- c se calcula **una sola vez, al confirmar**, y se guarda en la columna `tipo_cliente`.
- «Anterior» significa *ya confirmada en ese momento* (no "registrada antes"): c = 1 si existe **otra** reserva con el mismo teléfono y estado «confirmada»; si no, c = 0.
- Se guarda `fecha_confirmacion` como registro para verificar la clasificación y mostrar el historial.
- R se reconstruye con el `tipo_cliente` guardado; no se recalcula. En las pendientes, `tipo_cliente` queda vacío (NULL).

Ejemplo que justifica la regla (si "anterior" fuera por fecha de creación, A quedaría como nuevo):

| Día | Hecho | Clasificación |
|---|---|---|
| 1 dic | Se crea A (pendiente), teléfono X | — |
| 2 dic | Se crea B, confirmada directamente, teléfono X | B nuevo |
| 3 dic | Se confirma A | A recurrente |

Texto propuesto para la Etapa 3:

> El tipo de cliente se determina al confirmar la reserva: es recurrente (c = 1) si su teléfono ya tiene otra reserva confirmada en ese momento, y nuevo (c = 0) si no. La clasificación se guarda junto con la fecha de confirmación y no se recalcula.

**Sigue pendiente:** qué ocurre con la clasificación y el historial cuando se cancela una reserva confirmada.

**Ejemplo real del prototipo (datos simulados, para la Etapa 3): Martina Soto Bravo, teléfono +56912345611**

| N° | Unidad | Fechas | Al confirmar | Después |
|---|---|---|---|---|
| 9 | Q-02 | 2 ene 2027, 1 jornada | c = 0 (nueva: primera confirmada) | Sigue confirmada |
| 36 | Q-02 | 30 ene 2027, 1 jornada | c = 1 (recurrente: ya existía la N° 9) | Se **cancela** |

Resultado en la app: la N° 36 queda en la tabla con `tipo_cliente = 1`, pero como está cancelada no entra en R. En la página Clientes, Martina aparece como **Nuevo**, porque la clasificación del cliente solo mira sus reservas confirmadas. ¿Es correcto? Martina sí volvió a reservar, aunque después canceló. La regla no lo define.

El caso inverso también está abierto: si se hubiera cancelado la N° 9 y no la N° 36, la N° 36 seguiría con c = 1 aunque la reserva que la hacía recurrente ya no exista.

> Nota: el prototipo no recalcula nada al cancelar; solo aplica la regla decidida. Este ejemplo se presenta en la retrospectiva para decidir el caso de cancelación.

**Estado:** Pendiente de revisión (regla de clasificación decidida; casos de cancelación abiertos).

### O-02. Vencimiento de reservas pendientes

**Origen:** Etapa 2, pregunta 4 y entrevista a Ernesto Ramos.

**Problema:** se dice que las pendientes "vencen en 1 o 2 días", pero no se define:

- El plazo exacto (¿1 o 2 días? ¿lo elige el administrador?).
- La fecha y hora de creación de la pendiente.
- La fecha límite (creación + plazo).
- Quién o qué libera las celdas de P (automático al abrir la app o una acción manual).

Además, este plazo se mide en **tiempo real**, no en índices de noche de la temporada, por lo que no puede guardarse dentro de P.

**Propuesta (no aplicada):** guardar `fecha_creacion` en el registro de la reserva; fecha límite = creación + plazo; al revisar pendientes, las vencidas pasan a p_ij = 0.

**Estado:** Pendiente de revisión.

### O-03. Validación de capacidad de los sitios

**Origen:** Etapa 2, pregunta 1.

**Problema:** el formulario registra el número de personas "para validar la capacidad del sitio", pero el modelo no define la variable ni el vector de capacidades ni la condición.

**Propuesta (no aplicada):** agregar q (número de personas), un vector de capacidades κ (tamaño s) y la condición:

```
personas_solicitadas ≤ capacidad_del_sitio      (q ≤ κᵢ)
```

**Estado:** Pendiente de revisión.

### O-04. Diferenciación entre sitios y quinchos

**Origen:** nombre del proyecto y Etapa 2, pregunta 2.

**Problema:** el proyecto gestiona sitios y quinchos, pero el modelo usa una única matriz por **noches**. Un quincho normalmente se arrienda por día, no por noche. Además, o(j) promedia sitios y quinchos como si fueran equivalentes.

**Propuesta (no aplicada):** definir que cada fila es una "unidad arrendable por jornada" y justificarlo, o separar los indicadores por tipo de unidad.

**Decisión del equipo:** se elige **justificar** que cada fila es una unidad arrendable por jornada (sitio o quincho), tratadas con la misma lógica de reservas y tarifas. Así **las fórmulas del modelo no cambian**. La separación de indicadores por tipo de unidad queda como mejora futura.

Texto propuesto para la Etapa 3:

> Cada fila de M representa una unidad arrendable (sitio o quincho) y cada columna una jornada de la temporada. En el prototipo ambos se tratan con la misma lógica de reservas y tarifas para simplificar el modelo; la diferencia de precio entre un sitio y un quincho se refleja en el vector de tarifas t.

**Estado:** Pendiente de revisión (decisión tomada; falta incorporarla al documento en la Etapa 3).

### O-05. Registro de reservas no explicitado en el modelo

**Origen:** Etapa 2, preguntas 1 y 4.

**Problema:** una celda m_ij = 1 no indica a qué reserva pertenece. Para cancelar, confirmar una pendiente, hacer vencer una pendiente o consultar el historial de un teléfono, se necesita una **tabla o lista de reservas** (i, a, k, x, e, q, fecha de creación). El documento no la menciona.

**Propuesta (no aplicada en el documento):** agregar a la Etapa 2: *"Las reservas se guardan en un registro de reservas y las matrices M, R y P se actualizan a partir de ese registro."*

> Nota de implementación: el prototipo **necesita** una lista de reservas para poder cancelar y confirmar. Usarla en el código no cambia el modelo matemático (M, P, R y las fórmulas siguen iguales); lo pendiente es **documentarla** en el informe.

**Estado:** Pendiente de revisión.

### O-06. Abono e ingreso estimado vs. dinero recibido

**Origen:** entrevista (fuente de la pregunta 1) y Etapa 2, pregunta 3.

**Problema:**

- La entrevista menciona el **abono** como dato registrado, pero el modelo no lo incluye.
- I = tᵀ·M·f es el ingreso **comprometido** por las reservas confirmadas, no el dinero efectivamente recibido (abonos y pagos).

**Propuesta (no aplicada):** aclarar que el abono no es una variable, sino el criterio para que e = confirmada; y diferenciar "ingreso estimado o comprometido" de "dinero recibido".

**Estado:** Pendiente de revisión.

### O-07. Definición del vector de tarifas t

**Origen:** Etapa 2, pregunta 3.

**Problema:** "tarifa por sitio" puede entenderse como el precio de toda la temporada.

**Propuesta (no aplicada):** *"t es el vector de tarifas base por noche de cada sitio, y f_j es el factor que multiplica esa tarifa según la demanda de la noche j."*

**Estado:** Pendiente de revisión.

### O-08. Condición m_ij + p_ij ≤ 1 no explicitada

**Origen:** Etapa 2, preguntas 2 y 4.

**Problema:** se explicita r_ij ≤ m_ij, pero no que una celda no puede estar confirmada y pendiente a la vez.

**Propuesta (no aplicada):** agregar *"siempre se cumple m_ij + p_ij ≤ 1"*.

**Estado:** Pendiente de revisión.

### O-09. Ejemplo numérico incompleto

**Origen:** Etapa 2, pregunta 3.

**Problema:** el ejemplo calcula o(j) e I, pero no u(i) ni p(j) (falta una matriz R de ejemplo).

**Propuesta (no aplicada):**

- u = (2/3; 2/3).
- Con R = [[1,0,0],[0,0,1]]: p = (1; 0; 0,5).
- M − R = [[0,0,1],[0,1,0]], proporción de nuevos 1 − p = (0; 1; 0,5).

**Estado:** Pendiente de revisión.

### O-10. Notación vectorial de o(j) y u(i)

**Origen:** Etapa 2, pregunta 3 (la pregunta pide "vectores y matrices").

**Propuesta (no aplicada):** o = (1/s)·**1**ᵀ·M y u = (1/n)·M·**1**, con **1** un vector de unos.

**Estado:** Pendiente de revisión.

### O-11. Numeración de noches, llegada y salida

**Origen:** Etapa 1 (procedimiento, texto cortado) y Etapa 2 (pregunta 1).

**Problema:** se dice que la fecha de llegada "se convierte al número de noche", pero no se define:

- La fecha de inicio de la temporada (noche 1).
- La diferencia entre fecha de llegada, noches ocupadas y fecha de salida (salida = llegada + k días; la noche de salida no se ocupa).
- Que se cumpla 1 ≤ a y k ≥ 1, además de a + k − 1 ≤ n.

**Estado:** Pendiente de revisión.

### O-12. Redacción de la pregunta 4

**Problema:** la viñeta "Simplifica la validación de conflictos" es imprecisa, porque agregar P la hace un poco más compleja.

**Propuesta (no aplicada):** *"Mantiene una validación simple: la disponibilidad se revisa con una sola condición, m_ij + p_ij = 0 en las noches solicitadas."*

**Estado:** Pendiente de revisión.

### O-13. Retrospectiva incompleta

**Problema:** la retrospectiva de la Etapa 2 no menciona que se agregaron al formulario el nombre del cliente y el número de personas.

**Estado:** Pendiente de revisión.

### O-14. Errores de forma en la Etapa 1

- El pie de página dice "INACAP – Física Mecánica"; el ramo es **Funciones y Matrices**.
- Errata: "Analista programdor".
- Símbolos perdidos (∈, ∩, ∅, Σ) y el párrafo del procedimiento viene cortado ("hasta lleg…").

**Estado:** Pendiente de revisión.

### O-15. Datos bibliográficos incompletos

**Problema:** a Rosen (*Matemáticas discretas y sus aplicaciones*) y a Lay (*Álgebra lineal y sus aplicaciones*) les falta el año y la edición (formato APA).

**Estado:** Pendiente de revisión.

### O-16. Validación docente presentada como fuente

**Problema:** la consulta al profesor Alex Díaz figura como "fuente de información" de la pregunta 1; en rigor es una **validación docente**.

**Estado:** Pendiente de revisión.

### O-17. Gráficos no mencionados en la Etapa 2

**Problema:** la Etapa 1 define tres gráficos (o(j), u(i), barras apiladas de p(j)) y el indicador I; la Etapa 2 no los menciona ni dice cómo se muestra el caso "sin datos".

**Estado:** Pendiente de revisión.

### O-18. Persistencia de datos y fuente única

**Origen:** revisión de la implementación (decisión de almacenamiento).

**Problema:** las Etapas 1 y 2 no indican dónde ni cómo se guardan las reservas. Si las matrices y el registro se guardaran por separado, podrían quedar distintos: es el mismo problema del cuaderno y el celular que describió el dueño del camping.

**Decisión del equipo:**

- El registro de reservas se guarda en una base de datos **SQLite simple** (`datos/asiscamp.db`), con el módulo `sqlite3` que viene incluido con Python, como **única fuente de verdad**.
- Una sola tabla, `reservas` (id, nombre, teléfono, sitio, noche de llegada, noches, personas, estado, tipo de cliente, fecha de creación, fecha de confirmación).
- Solo SQL básico (`CREATE TABLE`, `INSERT`, `SELECT`, `UPDATE`), con consultas con parámetros. Sin `DELETE`: las canceladas se marcan como «cancelada» y permanecen en la tabla.
- Los parámetros del camping (fecha de inicio, n, sitios, t, f) van en un archivo de configuración, no en la base de datos.
- Mientras la app está abierta se trabaja con `st.session_state`, y cada cambio se guarda de inmediato en SQLite.
- Las matrices M, P y R **no se guardan**: se reconstruyen desde la tabla al abrir la aplicación.

Texto propuesto para la Etapa 3:

> Las reservas se almacenan en una base de datos SQLite, en una tabla que funciona como única fuente de verdad. Al abrir la aplicación, el sistema lee las reservas y reconstruye las matrices M, P y R, lo que garantiza que siempre coincidan con las reservas y que se cumplan r_ij ≤ m_ij y m_ij + p_ij ≤ 1.

**Limitación:** si la app se publica en Streamlit Community Cloud, el archivo `.db` se reinicia cuando se reinicia el servidor. Se incluye una carga de datos simulados para partir siempre de un estado conocido. El archivo `.db` no se sube a GitHub.

**Estado:** Pendiente de revisión (decisión tomada; falta incorporarla al documento en la Etapa 3).

### O-19. Noche de llegada depende de la fecha de inicio

**Origen:** revisión de la estructura de la tabla `reservas`.

**Problema:** la tabla guarda `noche_llegada` como número de noche de la temporada (1, 2, 3…), y ese número depende de la fecha de inicio definida en la configuración. Si después se cambia la fecha de inicio, todas las reservas guardadas quedan desplazadas a otras fechas.

**Propuesta (no aplicada):** guardar también la fecha de llegada real (`fecha_llegada`, TEXT) y calcular el número de noche a partir de ella, o prohibir cambiar la fecha de inicio cuando ya existan reservas.

**Solución provisoria:** no cambiar la fecha de inicio de la temporada una vez cargadas las reservas.

**Estado:** Pendiente de revisión.

### O-20. p(j) en noches sin ocupación: la Etapa 2 permite mostrar 0

**Origen:** Etapa 2, pregunta 3 ("el prototipo muestra 0 o «sin datos»"). Detectada en la Fase 1.

**Problema:** si en la noche j no hay ocupación (Σᵢ m_ij = 0), p(j) no está definida. La Etapa 2 permite mostrar **0**, pero entonces la proporción de nuevos sería 1 − p(j) = 1, y el gráfico de barras apiladas mostraría **100 % de clientes nuevos en una noche vacía**. Además, O-17 dice que la Etapa 2 no indica cómo se muestra el caso "sin datos", pero sí lo indica (con esta opción ambigua).

**Propuesta (no aplicada en el documento):** eliminar la opción "0" y dejar solo: *"Si Σᵢ m_ij = 0, p(j) no está definida: se muestra «Sin datos» y la noche se excluye del gráfico."*

> Nota: el prototipo ya muestra «Sin datos» y no grafica esas noches, porque así lo exige el plan de desarrollo. La fórmula de p(j) no cambia.

**Estado:** Pendiente de revisión.

### O-21. Formato y validación del teléfono

**Origen:** Etapa 2, pregunta 1 (x = teléfono, identificador del cliente). Detectada en la Fase 1.

**Problema:** el teléfono es lo único que identifica al cliente, pero no se define su formato. El sistema compara textos exactos, así que:

- `912345678`, `9 1234 5678` y `+56912345678` serían **tres clientes distintos**, y un cliente recurrente quedaría como nuevo (c = 0).
- Si el teléfono se deja vacío, todas las reservas sin teléfono se tratarían como **un mismo cliente**, y quedarían como recurrentes.

**Propuesta (no aplicada):** exigir el teléfono (no vacío) y guardarlo solo con dígitos, en un formato único (por ejemplo, 9 dígitos sin `+56` ni espacios).

**Decisión del equipo (Fase 2):**

- El teléfono es **obligatorio**.
- Se escribe con sus 9 dígitos (por ejemplo, `912345678`); se quitan los espacios y otros símbolos.
- Se guarda en la columna `telefono` con el código de país agregado: `+56912345678`. Así, un mismo cliente siempre tiene el mismo texto y la comparación para calcular c funciona.
- Si no quedan exactamente 9 dígitos, la reserva no se registra y se muestra un mensaje.
- **Ajuste aprobado (Fase 4):** si quedan 11 dígitos que empiezan con 56 (el número se copió con el código de país, como lo muestra WhatsApp: `+56 9 1234 5678`), se quita el 56 y se siguen las reglas anteriores. Lo guardado es igual (`+56912345678`), así que el cálculo de c no cambia.

Aplicado en la Fase 4 (`clientes.normalizar_telefono`). No cambia el modelo: x sigue siendo el teléfono.

**Estado:** Pendiente de revisión (decisión tomada; falta incorporarla al documento en la Etapa 3).

### O-22. Matrices de la sesión desactualizadas (varias pestañas)

**Origen:** revisión de la persistencia (O-18). Detectada en la Fase 1.

**Problema:** cada pestaña del navegador tiene su propio `st.session_state`. Si la app está abierta en dos pestañas (o la usan dos personas), la pestaña B no ve la reserva que se acaba de guardar en la pestaña A. Si la validación de una reserva **nueva** se hace solo con las matrices M y P de la sesión, la pestaña B podría aceptar las mismas noches: una **doble reserva**, que es justamente el problema que el proyecto busca evitar. (La confirmación de una pendiente sí revisa la tabla, por lo que no tiene este problema.)

**Propuesta (no aplicada):** antes de validar una reserva nueva, volver a leer la tabla `reservas` y reconstruir M, P y R (la misma función que se usa al abrir la app). No cambia las fórmulas ni la condición N_solicitadas ∩ N_ocupadas = ∅; solo asegura que M y P estén al día.

**Decisión del equipo (Fase 1):** se aprueba la propuesta. Se aplicará en la Fase 4.

**Estado:** Pendiente de revisión (decisión tomada; falta incorporarla al documento en la Etapa 3).

### O-23. Indicadores del panel no definidos en las Etapas

**Origen:** plan de desarrollo (panel principal). Detectada en la Fase 1.

**Problema:** el panel muestra indicadores que no aparecen en las Etapas 1 y 2: unidades ocupadas, retenidas y disponibles en una noche j (Σᵢ m_ij, Σᵢ p_ij y s − Σᵢ m_ij − Σᵢ p_ij), conteos de reservas y porcentaje de ocupación de la temporada (promedio de todos los valores de M, igual al promedio de o(j)). Son derivados directos de M, P y del registro, pero no están documentados. "Unidades disponibles" además supone m_ij + p_ij ≤ 1 (ver O-08).

Además, el selector del panel tiene la opción «Mes completo», que muestra **noches-unidad** (una unidad en una noche = una celda): totales s × n, ocupadas Σᵢ Σⱼ m_ij, retenidas Σᵢ Σⱼ p_ij y disponibles s × n − Σ m − Σ p. Ocupadas / (s × n) es el mismo porcentaje de ocupación de la temporada.

**Propuesta (no aplicada en el documento):** agregarlos a la Etapa 3 como indicadores derivados, sin cambiar las fórmulas existentes.

**Estado:** Pendiente de revisión.

### O-24. Criterio para los valores de t y f

**Origen:** Etapa 2, preguntas 1 y 3. Detectada en la Fase 1.

**Problema:** se dice que f "permite valorar distinto las noches de alta demanda", pero no se indica **qué noches** tienen factor mayor que 1 (fines de semana, feriados, Año Nuevo…) ni **qué tarifa** tiene un sitio o un quincho. Complementa a O-07, que trata del significado de t, no de sus valores.

**Propuesta (no aplicada):** definir el criterio en la Etapa 3 (por ejemplo, f_j = 1,5 en viernes, sábados y feriados; f_j = 1 en el resto).

> Nota: el prototipo usa valores **simulados** de t y f, escritos en `configuracion.py` y señalados como simulados.

**Estado:** Pendiente de revisión.

### O-25. Nombre del proyecto distinto entre la Etapa 1 y la Etapa 2

**Origen:** Etapa 1, punto 1; Etapa 2, título. Detectada en la Fase 1.

**Problema:** la Etapa 1 se llama "Sistema de automatización para la organización de camping ASISCAMP", y la Etapa 2, "ASISCAMP: prototipo de aplicación web para la gestión matricial…". No se explica el cambio de nombre.

**Propuesta (no aplicada):** mencionar el cambio de nombre en la retrospectiva de la Etapa 3.

**Estado:** Pendiente de revisión.

### O-26. Los mockups de Figma contradicen el modelo matemático

**Origen:** `docs/mockups/` (5 pantallas y `DISENO.md`). Detectada al revisar los mockups.

**Problema:** el estilo visual de los mockups es adecuado, pero sus reglas de negocio y sus datos de ejemplo no siguen la Etapa 2 ni las decisiones del equipo:

| Mockup / `DISENO.md` | Modelo (Etapa 2) o decisión del equipo |
|---|---|
| La ocupación del período cuenta las pendientes: 47/168 = **28 %** | Solo M (confirmadas): 31/168 = **18,5 %** con los mismos datos |
| Las barras de ocupación diaria (Dashboard) y la fila «Ocupación por noche» (Disponibilidad) cuentan las pendientes. Ej.: sábado 28 nov = **42 %** (5/12) | o(j) = (1/s) Σᵢ m_ij usa solo M: sábado 28 nov = **25 %** (3/12) |
| La ocupación por unidad (Reportes y columna «Ocup.») cuenta las pendientes. Ej.: S-01 = **50 %** (7/14) | u(i) = (1/n) Σⱼ m_ij usa solo M: S-01 = **21 %** (3/14) |
| Ingreso estimado = confirmadas + pendientes = **$1.024.000** | I = tᵀ·M·f: solo confirmadas (**$668.000** si f = 1). Las pendientes no generan ingreso |
| Los montos no usan el factor f (aunque se indica "Tarifas +20 %" en temporada alta) | I incluye el vector f |
| Una sola matriz M con valores 0, 1 y 2 | M y P son dos matrices binarias separadas |
| El cliente se identifica por el **RUT**; recurrente = "RUT con más de una reserva" (cuenta pendientes) | Se identifica por el **teléfono** (O-21); c se calcula al confirmar, contando solo las confirmadas (O-01) |
| No aparece el gráfico de barras apiladas p(j) / 1 − p(j) por noche | Es uno de los 3 gráficos de la Etapa 1 |
| Se valida la capacidad ("4 de 6 personas") | O-03 sigue abierta: no se valida |
| Ingresos e indicadores separados por sitios y quinchos | O-04: misma lógica, sin separar indicadores (mejora futura) |
| Campos RUT, correo y fecha de salida | La tabla `reservas` no tiene RUT ni correo; el formulario pide la cantidad de noches k |
| Período 26 nov – 9 dic 2026, 12 unidades y tarifas propias | Parámetros simulados aprobados: enero 2027, n = 31, 8 sitios + 2 quinchos |
| No hay página Clientes ni botones para confirmar o cancelar | Son funcionalidades obligatorias (gestión de clientes y de estados) |

Además, `CLAUDE.md` pide verificar los cálculos con esos resultados (28 % y $1.024.000), que no coinciden con el modelo, y menciona archivos (`01-dashboard.png`…) con nombres distintos a los subidos.

En resumen, el error afecta **todos** los gráficos e indicadores de ocupación (total del período, o(j) y u(i)), no solo el total.

**Propuesta (no aplicada):** usar los mockups como referencia **visual** (distribución, colores, colores de estado, componentes) y ajustar a la Etapa 2 las reglas de negocio, los datos de ejemplo y los "resultados esperados" de `DISENO.md` y `CLAUDE.md`. Las fórmulas no cambian.

**Decisión del equipo:** se aprueba la propuesta. Los mockups son solo referencia visual; se corrigieron `DISENO.md` y `CLAUDE.md` para que sigan la Etapa 2. Se agrega la página Clientes y los botones Confirmar y Cancelar. Lo que está fuera del alcance queda como mejora futura (sección 12). Las imágenes de Figma se ajustarán cuando el equipo pueda.

**Estado:** Pendiente de revisión (decisión tomada; las imágenes de Figma aún muestran la versión anterior).

### O-27. Uso de pandas en la interfaz

**Origen:** revisión de los mockups (calendario con colores y tablas). Detectada antes de la Fase 5.

**Problema:** las Etapas 1 y 2 nombran como tecnologías a Python, NumPy, Streamlit, Figma y GitHub, pero no a pandas. Para reproducir el calendario del mockup (celdas de colores con el número de reserva) sin CSS personalizado se necesita el `Styler` de pandas.

**Decisión del equipo:**

- pandas se usa **solo en las páginas de Streamlit** (`paginas/`) para **mostrar** tablas, gráficos y el calendario con colores (`Styler`).
- El modelo matemático y la lógica (`matrices.py`, `indicadores.py`, `reservas.py`, `clientes.py`, `base_datos.py`) **no lo usan**: los indicadores se calculan solo con NumPy, y pandas solo recibe resultados ya calculados para mostrarlos.
- No requiere una instalación aparte: viene incluido con Streamlit. Se fija su versión en `requirements.txt` porque el código lo importa directamente.

Texto propuesto para la Etapa 3:

> Para la presentación de tablas y del calendario se usa pandas, incluido con Streamlit. Los cálculos del modelo se realizan exclusivamente con NumPy.

**Estado:** Pendiente de revisión (decisión tomada; falta incorporarla al documento en la Etapa 3).

### O-28. Objetivo general ajustado según la retroalimentación del docente

**Origen:** retroalimentación del profesor antes de la presentación. Afecta a la Etapa 1 (objetivo general) y a la sección 3 de este README.

**Problema:** el objetivo de la Etapa 1 dice «**Diseñar un modelo matemático** de ocupación y reservas…», pero el producto que se entrega y se defiende es un **prototipo web** que implementa ese modelo. El profesor indicó que el objetivo debía reflejar el desarrollo del prototipo.

| Antes (Etapa 1) | Ahora (decisión del equipo) |
|---|---|
| Diseñar un modelo matemático de ocupación y reservas para los campings de Coquimbo que arriendan sitios y quinchos, que a partir de matrices de sitios por noches calcule la ocupación diaria y por sitio, estime el ingreso de la temporada y determine la proporción de clientes nuevos y recurrentes, para apoyar las decisiones del administrador. | Desarrollar un prototipo web en Python (Streamlit) basado en matrices de ocupación y cálculo de ingresos, que valide la disponibilidad de las reservas de sitios y quinchos de campings de Coquimbo, calcule la ocupación diaria y por sitio, estime el ingreso de la temporada y determine la proporción de clientes nuevos y recurrentes, para apoyar las decisiones del administrador. |

**Decisión del equipo:** usar el objetivo nuevo en el README y en los documentos de la presentación. No cambia el modelo, las fórmulas ni el código: el prototipo ya valida la disponibilidad y calcula los mismos indicadores.

**Estado:** Pendiente de revisión (decisión tomada; **falta confirmar el texto exacto con el profesor** e incorporarlo a la Etapa 3).

---

## 5. Tecnologías utilizadas

| Tecnología | Propósito |
|---|---|
| Python | Programación y lógica del sistema |
| NumPy | Operaciones con matrices y vectores |
| Streamlit | Interfaz web |
| Figma | Diseño de referencia y mockups |
| GitHub | Control de versiones |
| SQLite (módulo `sqlite3` de Python) | Persistencia del registro de reservas (ver O-18) |

Solo se instalan **NumPy** y **Streamlit**. `sqlite3`, `datetime` y `os` vienen incluidos con Python. Streamlit instala por su cuenta otras librerías; de ellas, el proyecto usa **pandas** solo en las páginas de la interfaz, para mostrar tablas y el calendario con colores (O-27). Los cálculos del modelo usan solo NumPy. Las pruebas se escriben con `assert`, sin pytest.

## 6. Estructura de carpetas

*Aprobada en la Fase 1. Los archivos se crean a medida que avanzan las fases.*

```
proyeto_matrices_asiscamp/
├── README.md
├── requirements.txt        # Dependencias (se genera en la Fase 2)
├── .gitignore              # Excluye venv/, __pycache__/ y datos/*.db
│
├── configuracion.py        # Parámetros: fecha de inicio, n, nombres de sitios, t y f
├── matrices.py             # M, P y R; noches solicitadas; disponibilidad; conversión 1 → 0
├── indicadores.py          # o(j), u(i), I = tᵀ·M·f, p(j) y M − R
├── base_datos.py           # ÚNICO módulo con SQL (sqlite3): tabla reservas
├── clientes.py             # Tipo de cliente c a partir del teléfono; historial
├── reservas.py             # Fecha → noche, validaciones, crear/confirmar/cancelar, reconstruir matrices
├── datos_simulados.py      # Carga reservas simuladas en una base vacía
│
├── app.py                  # Interfaz: punto de entrada; arma el menú (st.navigation) y carga los datos
├── estado_app.py           # Interfaz: st.session_state, formatos ($, %, fechas) y menú lateral
├── paginas/                # Interfaz: una página por sección
│   ├── pagina_panel.py     # Panel principal
│   ├── pagina_reservas.py  # Tabla del registro; botones Confirmar y Cancelar
│   ├── pagina_registrar.py # Formulario de nueva reserva
│   ├── pagina_disponibilidad.py  # Calendario matricial
│   ├── pagina_clientes.py
│   ├── pagina_reportes.py  # Indicadores y gráficos
│   └── pagina_modelo.py    # Matrices M, P, R y M − R con 0 y 1, y sus condiciones
├── .streamlit/
│   └── config.toml         # Tema de colores tomado de los mockups (sin CSS)
│
├── datos/
│   └── asiscamp.db         # Se crea al ejecutar. NO se sube a GitHub
├── pruebas/
│   ├── prueba_modelo.py    # Caso de validación (Etapa 2, pregunta 3), r ≤ m, m + p ≤ 1
│   └── prueba_reservas.py  # Validaciones, estados, clasificación y persistencia
└── docs/
    ├── fase1_planificacion.md
    ├── guion_demo.md       # Demostración completa con valores exactos (Fase 6)
    ├── guion_presentacion.md  # Demostración corta (4 min) por principio del modelo
    ├── fase7_defensa.md    # Estructura de la presentación, reparto, preguntas, retrospectiva y resumen O-01 a O-28
    ├── capturas/           # Capturas de las páginas (Fase 7)
    ├── mockups/            # Imágenes de Figma + DISENO.md (referencia visual, O-26)
    └── referencia/         # Etapa 1 (PDF) y Etapa 2 (DOCX)
```

> Cambio en la Fase 5: la carpeta `pages/` se reemplazó por `paginas/` con `st.navigation`. Así `app.py` define los nombres e íconos del menú y hace en un solo lugar lo que comparten todas las páginas (configuración, carga de datos y menú lateral). El prefijo `pagina_` evita confusiones con los módulos `reservas.py` y `clientes.py`.

Regla de separación: los módulos de lógica (`matrices.py`, `indicadores.py`, `reservas.py`, `clientes.py`, `base_datos.py`) **nunca importan Streamlit**. Reciben y devuelven datos de Python y arreglos de NumPy, por lo que se pueden probar sin abrir la interfaz.

## 7. Modelo matemático

| Elemento | Definición |
|---|---|
| Matriz de ocupación confirmada | M ∈ {0,1}^(s×n), m_ij = 1 si el sitio i tiene reserva confirmada la noche j |
| Matriz de pendientes | P ∈ {0,1}^(s×n), p_ij = 1 si la noche j del sitio i está retenida por una pendiente |
| Matriz de recurrentes | R ∈ {0,1}^(s×n), r_ij = 1 si la celda ocupada corresponde a un cliente recurrente; r_ij ≤ m_ij |
| Noches solicitadas | N_solicitadas = {a, a+1, …, a+k−1}, con a + k − 1 ≤ n |
| Noches ocupadas | N_ocupadas = {j : m_ij = 1 o p_ij = 1} |
| Validación | N_solicitadas ∩ N_ocupadas = ∅ |
| Ocupación diaria | o(j) = (1/s) · Σᵢ m_ij |
| Ocupación por sitio | u(i) = (1/n) · Σⱼ m_ij |
| Ingreso estimado | I = tᵀ · M · f |
| Proporción de recurrentes | p(j) = Σᵢ r_ij / Σᵢ m_ij (si Σᵢ m_ij = 0 → "sin datos") |
| Clientes nuevos | M − R |

| Estado | Operación |
|---|---|
| Confirmada | m_ij = 1 y r_ij = c en las noches de la estadía |
| Pendiente | p_ij = 1 en las noches de la estadía |
| Pendiente → confirmada | p_ij = 0, m_ij = 1, r_ij = c |
| Cancelada (si estaba confirmada) | m_ij = 0 y r_ij = 0 |
| Cancelada (si estaba pendiente) | p_ij = 0 |

Una reserva cancelada no cambia de estado otra vez. Antes de confirmar una pendiente se verifica que siga «pendiente» en la tabla y que sus noches no se crucen con otra reserva confirmada o pendiente del mismo sitio.

### 7.1. Tipo de cliente c (decisión parcial del equipo, O-01)

c se calcula **una sola vez, al confirmar**: c = 1 si en la tabla existe **otra** reserva con el mismo teléfono y estado «confirmada»; si no, c = 0. Se guarda en `tipo_cliente` junto con `fecha_confirmacion`. R se reconstruye con ese valor guardado; no se recalcula.

### 7.2. Numeración de noches (provisoria, O-11)

Noche 1 = fecha de inicio de la temporada (en `configuracion.py`). La temporada es **un mes**: se elige con `MES_TEMPORADA` y `ANIO_TEMPORADA`, la noche 1 es el día 1 de ese mes y n se calcula con `dias_del_mes()` (31, 30, 29 o 28). Cambiar el mes solo con la base vacía (O-19); los datos simulados son de enero de 2027 y no se cargan con otro mes. La noche j corresponde a la fecha *inicio + (j − 1) días*. Una reserva con llegada a y k noches ocupa las noches a, …, a + k − 1; el cliente se va el día a + k (esa noche no se ocupa).

### 7.3. Indexación: fórmulas vs. NumPy

Las fórmulas numeran desde 1 (sitio 1…s, noche 1…n); NumPy numera desde 0. La conversión (`índice = número − 1`) se hace en **una sola función** de `matrices.py`. La tabla y la interfaz siempre usan la numeración desde 1.

### 7.4. Registro de reservas: tabla `reservas` (SQLite)

Única fuente de verdad (O-18). Las matrices M, P y R **no se guardan**: se reconstruyen desde esta tabla al abrir la app.

| Columna | Tipo | Variable | Notas |
|---|---|---|---|
| id | INTEGER PRIMARY KEY | — | Autoincremental |
| nombre | TEXT | — | Nombre del cliente |
| telefono | TEXT | x | Texto, no número |
| sitio | INTEGER | i | Desde 1 |
| noche_llegada | INTEGER | a | Desde 1 |
| noches | INTEGER | k | k ≥ 1 |
| personas | INTEGER | q | Se registra, no se valida (O-03) |
| estado | TEXT | e | `confirmada`, `pendiente` o `cancelada` |
| tipo_cliente | INTEGER | c | 0 o 1; NULL mientras esté pendiente |
| fecha_creacion | TEXT | — | `AAAA-MM-DD HH:MM` |
| fecha_confirmacion | TEXT | — | NULL si nunca se confirmó |

Flujo: **tabla `reservas` → matrices M, P, R → indicadores**.

## 8. Funcionalidades

| Sección | Qué hace | Elementos del modelo |
|---|---|---|
| Panel principal | Unidades (sitios y quinchos) totales, ocupadas, retenidas por pendientes y disponibles en la noche elegida; reservas confirmadas y pendientes; % de ocupación de la temporada; ingreso estimado (solo confirmadas); gráficos de ocupación | s, Σᵢ m_ij, Σᵢ p_ij, o(j), u(i), I |
| Reservas | Tabla del registro con filtro por estado; botones Confirmar y Cancelar | Transiciones de estado |
| Registrar reserva | Formulario (nombre, teléfono, unidad, fecha de llegada, noches, personas, estado), validación y registro | N_solicitadas, N_ocupadas, a + k − 1 ≤ n |
| Disponibilidad | Calendario de disponibilidad (M y P): unidades × noches, verde disponible, rojo confirmada, amarillo pendiente, con el N° de reserva y leyenda | M y P (combinadas) |
| Clientes | Nombre, teléfono, historial de reservas y clasificación nuevo/recurrente | c, R |
| Reportes | Barras de o(j) y u(i); barras apiladas p(j) y 1 − p(j) («Sin datos» si no hay ocupación); ingreso I | o(j), u(i), p(j), M − R, I |
| Modelo matemático | Una pestaña por matriz (M, P, R y M − R) con sus 0 y 1, su definición y la cantidad de celdas con 1; comprobación de r_ij ≤ m_ij y m_ij + p_ij ≤ 1 | M, P, R, M − R y sus condiciones |

La distribución y los colores siguen los mockups de Figma (`docs/mockups/`), usados solo como referencia visual (O-26).

El tipo de cliente no se ingresa: el sistema lo deriva del teléfono. Todos los indicadores se calculan desde las matrices o el registro, nunca se ingresan a mano.

## 9. Instrucciones de instalación

Requisitos: Python 3.11 o superior (probado con 3.13) y Git.

```bash
git clone https://github.com/Noam-An/proyeto_matrices_asiscamp.git
cd proyeto_matrices_asiscamp
python -m venv venv
venv\Scripts\activate          # Windows  (en macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

Versiones fijadas en `requirements.txt`: NumPy 2.5.5, Streamlit 1.67.0 y pandas 3.1.1 (la que trae Streamlit; ver O-27).

### Trabajo en equipo con Git (por turnos en `main`)

El equipo trabaja **por turnos**, directamente en la rama `main`. Solo una integrante modifica el código a la vez.

```bash
git pull                          # 1. ANTES de empezar: traer lo último que subió el equipo
# ... trabajar y probar ...
git add .                         # 2. Preparar los cambios
git commit -m "Describe el cambio"  # 3. Guardarlos con un mensaje claro
git push                          # 4. Subirlos y avisar al equipo que el turno terminó
```

## 10. Instrucciones de ejecución

Con el entorno virtual activado:

```bash
python datos_simulados.py          # Crea datos/asiscamp.db con 36 reservas simuladas (solo si está vacía)
streamlit run app.py               # Abre la aplicación en el navegador (http://localhost:8501)
python -m pruebas.todas            # Ejecuta TODAS las pruebas (las tres de abajo)
python -m pruebas.prueba_modelo    # Pruebas del modelo (caso I = 70.000, disponibilidad, indicadores)
python -m pruebas.prueba_reservas  # Pruebas de reservas, estados, clientes y SQLite (usa una base aparte)
python -m pruebas.prueba_interfaz  # Pruebas de la interfaz con AppTest y de los formatos (usa una base aparte)
```

Para detener la app: `Ctrl + C` en la terminal. Las pruebas imprimen `OK` por cada caso y terminan con «Todas las pruebas pasaron.» Para volver a los datos simulados desde cero: borrar `datos/asiscamp.db` y ejecutar de nuevo `python datos_simulados.py`.

### 10.1. Qué cubre cada prueba (Fase 6)

Lista de pruebas del plan de desarrollo y la prueba automática que la cubre. Archivos: `M` = `pruebas/prueba_modelo.py`, `R` = `pruebas/prueba_reservas.py`, `I` = `pruebas/prueba_interfaz.py`.

| Caso del plan | Prueba que lo cubre |
|---|---|
| Reservas válidas | `R` `prueba_reserva_valida_y_conflicto` · `I` `prueba_registrar_y_conflicto_desde_la_interfaz` |
| Conflictos de disponibilidad | `M` `prueba_disponibilidad_ejemplo_etapa_2` · `R` `prueba_reserva_valida_y_conflicto` · `I` `prueba_registrar_y_conflicto_desde_la_interfaz` |
| Reservas fuera de la temporada (y datos inválidos) | `R` `prueba_validaciones` (llegada antes/después de la temporada, a + k − 1 > n, k = 0, unidad inexistente, teléfono, nombre, estado) |
| Reservas pendientes | `M` `prueba_pendiente_bloquea` · `R` `prueba_pendiente_bloquea_y_tipo_null` |
| Confirmaciones | `R` `prueba_confirmar_y_cancelar` · `I` `prueba_confirmar_y_cancelar_desde_la_interfaz` |
| Confirmar una pendiente que ya no es válida (se rechaza sin modificar nada) | `R` `prueba_confirmar_pendiente_que_ya_no_es_valida` |
| Cancelaciones (y que una cancelada no cambie más ni se borre) | `R` `prueba_confirmar_y_cancelar` · `R` `prueba_cancelada_no_borra_otra_reserva` · `I` `prueba_confirmar_y_cancelar_desde_la_interfaz` |
| Clasificación nuevo / recurrente | `R` `prueba_clasificacion_recurrente` · `R` `prueba_lista_de_clientes` |
| Pendiente creada antes, confirmada después de otra del mismo teléfono (recurrente) | `R` `prueba_pendiente_antigua_confirmada_despues` · `R` `prueba_datos_simulados` (Lucas Araya) |
| Cálculos matriciales (caso de la Etapa 2: I = 70.000) | `M` `prueba_construir_M_del_caso_de_validacion` · `prueba_ocupacion_diaria` · `prueba_ocupacion_por_sitio` · `prueba_ingreso_estimado` · `prueba_dimensiones_incorrectas` |
| Indicadores, incluida la noche sin ocupación («Sin datos») | `M` `prueba_recurrentes_y_nuevos` · `prueba_noche_sin_datos` · `I` `prueba_panel_muestra_indicadores_del_modelo` · `prueba_reportes_sin_datos` |
| Persistencia: cerrar y abrir conserva las reservas; matrices = tabla | `R` `prueba_reconstruccion_coincide_con_la_tabla` · `prueba_transiciones_igual_a_reconstruir` · `I` `prueba_persistencia_al_reabrir` |
| Propiedades r_ij ≤ m_ij y m_ij + p_ij ≤ 1 (O-08) | `M` `prueba_transicion_pendiente_a_confirmada` · `R` `prueba_reconstruccion_coincide_con_la_tabla` · `prueba_datos_simulados` |

Pruebas adicionales (no estaban en la lista): numeración desde 1 → desde 0, teléfono con y sin `+56`, nombre con apóstrofo (consultas con `?`), matriz de números de reserva del calendario, que las 7 páginas carguen sin errores, la página Modelo matemático (sumas y condiciones), `cumple_condiciones` y el formato chileno (`$2.610.000`, `44,2 %`).

**Total: 39 pruebas: 14 del modelo, 17 de reservas y 8 de la interfaz.** Las de reservas e interfaz usan bases de datos de prueba aparte (`datos/prueba_*.db`), que se borran al terminar; la base real no se modifica.

## 11. Ejemplos de uso

**Caso de validación (Etapa 2, pregunta 3):** s = 2 sitios, n = 3 noches.

```
t = (10.000, 15.000)
f = (1; 1,5; 1,5)
M = [[1, 0, 1],
     [0, 1, 1]]
```

Resultados esperados (los que el código debe reproducir):

| Indicador | Resultado esperado |
|---|---|
| o(j) | (0,5; 0,5; 1) |
| tᵀ · M | (10.000; 15.000; 25.000) |
| I | **70.000** |

Este caso se convierte en una prueba automática con `assert` (Fase 3).

**Ejemplo de conflicto (Etapa 2, pregunta 2):** el sitio 4 está ocupado las noches {10, 11, 12}. Una reserva que pide {12, 13} tiene intersección {12} ≠ ∅: el sistema muestra *"Conflicto en la noche 12"* y no la registra. Si pide {13, 14}, la intersección es vacía y se acepta.

**Ejemplo de clasificación (O-01):** A se crea pendiente con el teléfono X; luego B se crea confirmada con el mismo teléfono (B = nuevo); al confirmar A, ya existe otra confirmada con X, así que A = recurrente.

**Demostración en vivo:** ver [docs/guion_demo.md](docs/guion_demo.md): seis pasos (registrar, conflicto, confirmar, cancelar, reportes y persistencia) con los valores exactos que deben aparecer en pantalla.

**Capturas de pantalla** (datos simulados, estado inicial):

| Panel principal | Disponibilidad |
|---|---|
| ![Panel principal](docs/capturas/1_panel.png) | ![Disponibilidad](docs/capturas/4_disponibilidad.png) |

| Registrar reserva | Reportes |
|---|---|
| ![Registrar reserva](docs/capturas/3_registrar.png) | ![Reportes](docs/capturas/6_reportes.png) |

Más capturas (Reservas y Clientes) en [docs/capturas/](docs/capturas/).

## 12. Limitaciones y mejoras pendientes

- El cálculo del personal requerido por noche a partir de o(j) queda como mejora para una versión posterior (Etapa 2, justificación).
- Usar el RUT o el correo en lugar del teléfono para identificar mejor al cliente (Etapa 2, pregunta 1).
- El prototipo funciona con datos simulados.
- Sitios y quinchos se gestionan con la misma lógica (ver O-04). Separar los indicadores por tipo de unidad queda como mejora futura.
- Los datos se guardan en SQLite (ver O-18); en Streamlit Community Cloud el archivo `.db` se reinicia con el servidor. Para varios administradores a la vez se necesitaría una base de datos en un servidor (mejora futura).
- Las pendientes no vencen solas: el administrador las confirma o cancela a mano (ver O-02).
- No se valida la capacidad de los sitios (ver O-03).
- Solo se aceptan teléfonos chilenos de 9 dígitos (con o sin `+56`), guardados como `+56XXXXXXXXX` (ver O-21).
- La app está pensada para un solo administrador y una sola pestaña abierta (ver O-22).
- Mejoras futuras que aparecen en los mockups pero quedan fuera del alcance (O-26): inicio de sesión y perfil, notificaciones, actividad reciente y movimientos del día, exportar CSV o reportes, ticket promedio e indicadores separados por tipo de unidad.
- «Total estimado» por reserva (aparece en el mockup de Registrar reserva): tendría base en el modelo, porque es el aporte de esa reserva a I (tᵢ · Σ f_j sobre sus noches). Pero debería mostrarse **solo en las confirmadas**: en una pendiente se confundiría con un ingreso, y el dueño del camping dijo que las pendientes no las cuenta como ingreso.
- La fecha de inicio de la temporada no debe cambiarse con reservas cargadas (ver O-19).
- Las observaciones de la sección 4 (O-01 a O-28) quedan pendientes para la retrospectiva de la Etapa 3.
