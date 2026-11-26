# ASISCAMP · Guion corto para la presentación (4 minutos)

Versión corta de la demostración, **organizada por principio del modelo**. La versión completa (con cancelación y persistencia) está en [guion_demo.md](guion_demo.md).

Todas las cifras se verificaron ejecutando estos mismos pasos sobre los datos simulados. Si algo no coincide, la base no partió desde cero.

## Antes de presentar (no cuenta en los 4 minutos)

```bash
venv\Scripts\activate
del datos\asiscamp.db
python datos_simulados.py          # "Se cargaron 36 reservas simuladas..."
streamlit run app.py
```

- Dejar abierto el **Panel principal**: debe mostrar **44,2 %** y **$2.610.000**.
- **Matrices:** en la página *Modelo matemático* la tabla muestra solo hasta la noche 18. **Antes de cada paso que use una matriz, deslizar la tabla hacia la derecha hasta la noche 22** (las celdas que cambian están en las noches 22, 23 y 24).
- Tener a mano los datos del formulario (tabla de abajo) para no escribir de memoria.

| Campo | Paso 1 (Camila) | Paso 4 (Pedro) |
|---|---|---|
| Nombre | `Camila Rojas Fuentes` | `Pedro Soto` |
| Teléfono | `+56 9 1234 5601` | `987654321` |
| Unidad | `S-05` | `S-05` |
| Fecha de llegada | `22/01/2027` | `23/01/2027` |
| Noches | `2` | `2` |
| Estado | `Confirmada` | `Pendiente` |

---

## Guion

| # | Principio | Acción en la app | Qué decir | Tiempo |
|---|---|---|---|---|
| 1 | **Matriz M** (ocupación confirmada) | *Registrar reserva* → datos de Camila → aparece «S-05 disponible…» → *Guardar*: «Reserva N° 37 registrada…». Ir a *Modelo matemático* → pestaña **M** → **deslizar hasta la noche 22**. | «M tiene una fila por unidad y una columna por noche. Al confirmar la reserva, las celdas (S-05, noche 22) y (S-05, noche 23) pasaron de 0 a 1. *Celdas con 1*: de 137 a **139**. En NumPy son `M[4, 21]` y `M[4, 22]`, porque NumPy cuenta desde 0.» | 0:40 |
| 2 | **Ingreso I = tᵀ · M · f** | *Panel principal* → tarjeta *Ingreso estimado*. | «Pasó de $2.610.000 a **$2.655.000**: **+45.000**. La tarifa de S-05 es 15.000 y el 22 y el 23 son viernes y sábado, con f = 1,5: 15.000 × 1,5 + 15.000 × 1,5 = 45.000. I solo cuenta reservas confirmadas.» | 0:20 |
| 3 | **Matriz R** (clientes recurrentes) | *Modelo matemático* → pestaña **R** → **deslizar hasta la noche 22**. | «En R, las mismas dos celdas también pasaron a 1: Camila es **recurrente**, porque su teléfono ya tenía otra reserva confirmada. El sistema lo decide solo, al confirmar. *Celdas con 1*: de 43 a **45**. Abajo, r_ij ≤ m_ij sigue en verde.» | 0:25 |
| 4 | **Conjuntos: N_solicitadas ∩ N_ocupadas = ∅** | *Registrar reserva* → datos de Pedro → aparece «Conflicto: S-05 ya está reservada o retenida en: noche 23 (23-01-2027).» → *Guardar*: «No se guardó la reserva…». | «Pedro pide las noches {23, 24}. S-05 ya está ocupada las noches {22, 23}. La intersección es {23}, no es vacía: hay conflicto y el sistema evita la doble reserva, que era el problema del cuaderno y el celular.» | 0:30 |
| 5 | **Matriz P** (pendientes) y transición pendiente → confirmada | *Reservas* → elegir «N° 26 · Benjamín Rojas Tapia · S-01 · 22-01-2027 al 25-01-2027 · pendiente» → *Confirmar reserva*: «Reserva N° 26 confirmada. Cliente nuevo.» *Modelo matemático* → pestaña **P** → **deslizar hasta la noche 22**; luego pestaña **M** (deslizar de nuevo). | «Una pendiente bloquea la unidad pero no es ocupación ni ingreso. Al confirmarla, en **P** las celdas de S-01, noches 22 a 24, pasaron de 1 a 0 (*celdas con 1*: 9 → **6**), y en **M** de 0 a 1 (139 → **142**). Es la transición de la Etapa 2: p = 0, m = 1, r = c. El ingreso sube a **$2.715.000**.» | 0:40 |
| 6 | **Ocupación diaria o(j) y por sitio u(i)** | *Disponibilidad* → deslizar el calendario hasta la noche 22: fila **o(j)** y columna **u(i)**. | «o(j) = (1/s) Σᵢ m_ij. La noche 22 tenía 4 de 10 unidades confirmadas: **40 % → 50 % → 60 %**. Con Camila, 5 de 10 = 50 %; con Benjamín, **6 de 10 = 60 %**. u(i) = (1/n) Σⱼ m_ij: S-05 pasó de 7 a 9 noches de 31 (23 % → **29 %**) y S-01 de 15 a 18 (48 % → **58 %**).» | 0:30 |
| 7 | **Proporción p(j) y clientes nuevos M − R** | *Reportes* → gráfico «Clientes recurrentes y nuevos por noche» → pasar el mouse sobre la barra **22** → mostrar el aviso **Sin datos**. Opcional: *Modelo matemático* → pestaña **M − R** (*celdas con 1*: **97**). | «p(j) = recurrentes / ocupados. En la noche 22: **75 % → 80 % → 66,7 %**. Al inicio, 3 de 4 = 75 %. Con Camila, que es **recurrente**, sube a 4 de 5 = 80 %: aumentan el numerador y el denominador. Con Benjamín, que es **nuevo**, baja a **4 de 6 = 66,7 %**: solo aumenta el denominador. Nuevos: 1 − p = 33,3 %. Las **noches 19 y 20** no tienen ocupación: p(j) = 0/0 no está definida, así que se muestra *Sin datos* y no se grafica. Mostrar 0 diría “100 % nuevos” en una noche vacía. M − R marca los clientes nuevos: 142 − 45 = 97.» | 0:35 |
| | | | **Total** | **4:00** |

---

## Si algo falla en vivo

- **Una cifra no coincide:** decir «partimos de un estado distinto» y mostrar la captura correspondiente en [capturas/](capturas/).
- **La app no abre:** usar las capturas y explicar el paso con la tabla de arriba.
- **No se ve la noche 22 en la matriz:** deslizar la tabla hacia la derecha (con la rueda del mouse + Shift, o arrastrando la barra inferior).

## Al terminar

Volver al estado inicial para la siguiente presentación: borrar `datos\asiscamp.db` y ejecutar `python datos_simulados.py`.
