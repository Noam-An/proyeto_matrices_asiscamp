# ASISCAMP · Guion de demostración en vivo

Duración aproximada: 8 a 10 minutos. Cada paso indica **qué hacer**, **qué debe aparecer** y **qué explicar** (la relación con el modelo).
Todos los valores fueron calculados con los datos simulados; si algo no coincide, revisar que se partió desde cero.

## Antes de empezar (partir siempre del mismo estado)

```bash
venv\Scripts\activate
del datos\asiscamp.db              # (macOS/Linux: rm datos/asiscamp.db)
python datos_simulados.py          # "Se cargaron 36 reservas simuladas..."
streamlit run app.py
```

---

## Paso 0 · Panel principal (estado inicial)

**Mostrar:** Reservas confirmadas **30**, pendientes **3**, ocupación de la temporada **44,2 %**, ingreso estimado **$2.610.000**.

**Explicar:**
- La ocupación es el promedio de todos los valores de M: 137 celdas con 1 de 310 (10 unidades × 31 noches).
- I = tᵀ · M · f cuenta **solo confirmadas**. Las 3 pendientes bloquean unidades, pero no suman ingreso (lo dijo el dueño del camping en la entrevista).
- El selector de noche muestra Σᵢ m_ij (ocupadas), Σᵢ p_ij (retenidas) y s − Σᵢ m_ij − Σᵢ p_ij (disponibles).

## Paso 1 · Registrar una reserva válida (cliente recurrente)

**Hacer:** *Registrar reserva* →
- Nombre: `Camila Rojas Fuentes`
- Teléfono: `+56 9 1234 5601` (como aparece en WhatsApp)
- Unidad: `S-05`
- Fecha de llegada: `22/01/2027` · Noches: `2` · Personas: `4` · Estado: `Confirmada`

**Debe aparecer (antes de guardar):** «S-05 disponible: sin cruces del 22-01-2027 al 24-01-2027.» y, en el resumen, la salida calculada *dom 24-01-2027*.

**Guardar →** «Reserva N° 37 registrada como confirmada: S-05, del 22-01-2027 al 24-01-2027.»

**Mostrar los cambios:**
| Dónde | Antes | Después |
|---|---|---|
| Panel · Ingreso estimado | $2.610.000 | **$2.655.000** (+45.000 = 15.000 × (1,5 + 1,5): viernes y sábado) |
| Panel · Ocupación | 44,2 % | **44,8 %** (139/310) |
| Disponibilidad | S-05 noches 22 y 23 en verde | **rojo, con el número 37** |
| Clientes · Camila Rojas | 2 reservas | **3 reservas**; la N° 37 como **Recurrente** |
| Modelo matemático · pestaña M | (S-05, noche 22) y (S-05, noche 23) = **0** · celdas con 1: 137 | **1** y **1** · celdas con 1: **139** |
| Modelo matemático · pestaña R | (S-05, noches 22 y 23) = **0** · celdas con 1: 43 | **1** y **1** · celdas con 1: **45** |

**Ir a *Modelo matemático* → pestaña M:** las celdas (S-05, noche 22) y (S-05, noche 23) pasaron de 0 a 1. En la pestaña R también, porque Camila es recurrente. Las dos condiciones siguen en verde.

**Explicar:**
- El teléfono se guardó como `+56912345601`, igual que sus otras reservas: por eso c = 1 (ya tenía otra confirmada).
- En las matrices: m₅,₂₂ = m₅,₂₃ = 1 y r₅,₂₂ = r₅,₂₃ = 1. En NumPy son `M[4, 21]` y `M[4, 22]` (se resta 1 en `numero_a_indice`).
- El viernes y el sábado tienen f = 1,5: por eso esta reserva de 2 noches suma 45.000 y no 30.000.

## Paso 2 · Provocar un conflicto (doble reserva)

**Hacer:** *Registrar reserva* → Nombre `Pedro Soto`, teléfono `987654321`, unidad `S-05`, llegada `23/01/2027`, `2` noches, `Pendiente`.

**Debe aparecer:** «Conflicto: S-05 ya está reservada o retenida en: noche 23 (23-01-2027).» Al presionar *Guardar*: «No se guardó la reserva…». Nada cambia en el panel.

**Explicar:** N_solicitadas = {23, 24}; N_ocupadas de S-05 incluye {22, 23}. La intersección es {23} ≠ ∅, así que se rechaza. Es exactamente el problema del cuaderno y el celular que el sistema evita.

## Paso 3 · Confirmar una pendiente

**Hacer:** *Reservas* → filtro *Pendientes (3)* para mostrarlas → en «Confirmar o cancelar», elegir «N° 26 · Benjamín Rojas Tapia · S-01 · 22-01-2027 al 25-01-2027 · pendiente» → *Confirmar reserva*.

**Debe aparecer:** «Reserva N° 26 confirmada. Cliente nuevo.»

**Mostrar los cambios:**
| Dónde | Antes | Después |
|---|---|---|
| Panel · Ingreso estimado | $2.655.000 | **$2.715.000** (+60.000 = 15.000 × (1,5 + 1,5 + 1)) |
| Panel · Ocupación | 44,8 % | **45,8 %** (142/310) |
| Panel · Reservas pendientes | 3 | **2** |
| Disponibilidad · S-01 noches 22–24 | amarillo | **rojo** |
| Modelo matemático · pestaña P | S-01, noches 22 a 24 = **1** · celdas con 1: 9 | **0** · celdas con 1: **6** |
| Modelo matemático · pestaña M | S-01, noches 22 a 24 = **0** · celdas con 1: 139 | **1** · celdas con 1: **142** |

**Ir a *Modelo matemático*:** en P, las celdas de S-01, noches 22 a 24, pasan de 1 a 0; en M, de 0 a 1. En R no cambian (c = 0, cliente nuevo), así que en M − R sí aparecen como 1.

**Explicar:** transición pendiente → confirmada de la Etapa 2: p_ij = 0, m_ij = 1 y r_ij = c. Antes de confirmar, el sistema revisó que siguiera pendiente y que sus noches no chocaran con otra reserva. c = 0 porque Benjamín no tenía otra reserva confirmada.

## Paso 4 · Cancelar una reserva confirmada

**Hacer:** *Reservas* → elegir la «N° 37 · Camila Rojas Fuentes · S-05 …» → marcar «Sí, quiero cancelar esta reserva» → *Cancelar reserva*.

**Debe aparecer:** «Reserva N° 37 cancelada. Las noches quedaron libres.» (Mostrar que el botón está deshabilitado hasta marcar la casilla.)

**Mostrar los cambios:**
| Dónde | Antes | Después |
|---|---|---|
| Panel · Ingreso estimado | $2.715.000 | **$2.670.000** (−45.000) |
| Panel · Ocupación | 45,8 % | **45,2 %** (140/310) |
| Disponibilidad · S-05 noches 22–23 | rojo «37» | **verde** |
| Reservas · filtro *Canceladas* | 3 | **4**: la N° 37 sigue en la tabla |

**Explicar:** confirmada → cancelada: m_ij = 0 y r_ij = 0. La fila **no se borra** (no se usa DELETE): queda con estado «cancelada» para conservar el historial del cliente.

## Paso 5 · Reportes

**Mostrar:**
- Barras de o(j) y u(i).
- Barras apiladas de recurrentes p(j) y nuevos 1 − p(j).
- El aviso **«Sin datos: noche 19 (mar 19-01-2027), noche 20 (mié 20-01-2027)»**.

**Explicar:** en las noches 19 y 20, Σᵢ m_ij = 0, así que p(j) = 0/0 no está definida. No se muestra 0, porque entonces 1 − p(j) = 100 % diría que todos los clientes fueron nuevos en una noche sin clientes (O-20).

## Paso 6 · Persistencia (cerrar y abrir)

**Hacer:** en la terminal, `Ctrl + C`; luego otra vez `streamlit run app.py`.

**Debe aparecer:** el panel sigue con **$2.670.000** y **45,2 %**.

**Explicar:** las matrices no se guardan. Al abrir, la app lee la tabla `reservas` de SQLite y **reconstruye** M, P y R (`reservas.cargar_matrices`). Como la tabla es la única fuente de verdad, las matrices siempre coinciden con las reservas.

---

## Extra (si hay tiempo)

- *Disponibilidad* → filtro **Quinchos**: se ven solo Q-01 y Q-02, pero la fila o(j) no cambia, porque siempre se calcula con las 10 unidades (O-04).
- *Clientes* → Martina Soto Bravo: aparece como **Nuevo** aunque su segunda reserva fue recurrente y se canceló. Es el caso abierto de la O-01 que se lleva a la retrospectiva.
- Terminal: `python -m pruebas.todas` → todas las pruebas en verde, incluido el caso de la Etapa 2 (I = 70.000).

## Al terminar

Volver a los datos iniciales para la próxima presentación: borrar `datos/asiscamp.db` y ejecutar `python datos_simulados.py`.
