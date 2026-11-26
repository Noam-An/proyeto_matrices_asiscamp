# pruebas/todas.py - Ejecuta las tres pruebas, una después de otra.
# Ejecutar desde la carpeta del proyecto:   python -m pruebas.todas
#
# Importar un archivo de pruebas lo ejecuta (las llamadas a las pruebas están al final de cada uno).
# Si alguna falla, se detiene con AssertionError y no sigue con las demás.

print("=== Modelo matemático (Fase 3) ===")
import pruebas.prueba_modelo

print()
print("=== Reservas, estados, clientes y SQLite (Fase 4) ===")
import pruebas.prueba_reservas

print()
print("=== Interfaz y formatos (Fase 5) ===")
import pruebas.prueba_interfaz
