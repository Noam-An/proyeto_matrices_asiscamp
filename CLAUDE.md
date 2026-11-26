# ASISCAMP

Prototipo académico (INACAP) de gestión de reservas y ocupación de un camping en Coquimbo.
Stack: Python + NumPy + Streamlit + SQLite. Ver `README.md` y `docs/fase1_planificacion.md`.

## Reglas generales

- El modelo matemático de la Etapa 2 (README, sección 7) manda sobre cualquier otro documento. Las fórmulas no se cambian.
- Las observaciones de la sección 4 del README no se aplican sin aprobación del equipo; las inconsistencias nuevas se registran con el siguiente ID (O-27, …).
- Código de nivel de 1.º–2.º año: funciones, listas, diccionarios, `for`/`if`, NumPy. Sin clases innecesarias, sin CSS personalizado, sin librerías extra. Pruebas con `assert`.
- Se trabaja por fases y se espera la aprobación del equipo antes de pasar a la siguiente.

## Diseño de la interfaz

Antes de crear o modificar cualquier pantalla de Streamlit:

1. Lee `docs/mockups/DISENO.md` (colores, componentes → Streamlit, pantallas y reglas de negocio).
2. Abre el PNG de la pantalla correspondiente en `docs/mockups/` (`Pantalla 1 · Dashboard.png` … `Pantalla 5 · Reportes.png`). Úsalo solo como referencia **visual** (O-26): las reglas y los números de las imágenes no valen.
3. Respeta la codificación de estados: verde = disponible, rojo = confirmada, amarillo = pendiente.
4. No agregues mapas ni planos del camping: la disponibilidad se muestra solo con tablas y matrices.
5. Verifica los cálculos con el caso de validación de la Etapa 2 (I = 70.000) y con las pruebas de `pruebas/`, no con las cifras de los mockups.
