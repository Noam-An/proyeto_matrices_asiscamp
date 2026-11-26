# clientes.py
# Clientes: el teléfono x identifica al cliente (Etapa 2, pregunta 1).
#
# Las funciones reciben la lista de reservas (diccionarios leídos de la tabla),
# no la base de datos. Así se pueden probar con listas escritas a mano.

def normalizar_telefono(texto):
    """Deja el teléfono en un formato único (O-21): "+56" + 9 dígitos.

    Quita espacios, guiones y cualquier símbolo, y se queda solo con los dígitos.
    Si quedan 11 dígitos que empiezan con 56 (el número se copió con el código de país,
    como lo muestra WhatsApp: "+56 9 1234 5678"), se quita el 56.
    Recibe: el texto que escribió el administrador, por ejemplo "9 1234 5678".
    Devuelve: "+56912345678", o None si no quedan exactamente 9 dígitos.
    """
    digitos = ""
    for caracter in texto:
        if caracter.isdigit():          # isdigit() es True para "0" a "9"
            digitos = digitos + caracter
    if len(digitos) == 11 and digitos.startswith("56"):
        digitos = digitos[2:]           # [2:] = desde la posición 2 hasta el final (quita "56")
    if len(digitos) != 9:
        return None
    return "+56" + digitos


def calcular_tipo_cliente(telefono, lista_reservas, id_excluir=None):
    """Calcula c en el momento de confirmar (decisión del equipo sobre O-01).

    c = 1 (recurrente) si existe OTRA reserva con el mismo teléfono y estado "confirmada".
    c = 0 (nuevo) si no. No se comparan fechas.

    Recibe: el teléfono (ya normalizado), la lista de reservas de la tabla y,
            si la reserva ya está en la tabla, su id para no contarla a sí misma.
    Devuelve: 1 o 0.
    """
    for reserva in lista_reservas:
        es_otra = reserva["id"] != id_excluir
        if es_otra and reserva["telefono"] == telefono and reserva["estado"] == "confirmada":
            return 1
    return 0


def historial_cliente(telefono, lista_reservas):
    """Devuelve todas las reservas (de cualquier estado) con ese teléfono."""
    historial = []
    for reserva in lista_reservas:
        if reserva["telefono"] == telefono:
            historial.append(reserva)
    return historial


def clasificacion_cliente(historial):
    """Clasificación que se muestra en la página Clientes, según el tipo_cliente GUARDADO.

    - "Recurrente": alguna reserva confirmada tiene tipo_cliente = 1.
    - "Nuevo": tiene reservas confirmadas, todas con tipo_cliente = 0.
    - "Sin reservas confirmadas": solo tiene pendientes o canceladas.
    Qué pasa con la clasificación al cancelar sigue abierto (O-01): no se recalcula nada.
    """
    tiene_confirmadas = False
    for reserva in historial:
        if reserva["estado"] == "confirmada":
            tiene_confirmadas = True
            if reserva["tipo_cliente"] == 1:
                return "Recurrente"
    if tiene_confirmadas:
        return "Nuevo"
    return "Sin reservas confirmadas"


def listar_clientes(lista_reservas):
    """Agrupa las reservas por teléfono: una fila por cliente.

    Usa un diccionario cuya clave es el teléfono.
    Devuelve: una lista de diccionarios con nombre, teléfono, cantidad de reservas y clasificación.
    """
    por_telefono = {}
    for reserva in lista_reservas:
        telefono = reserva["telefono"]
        if telefono not in por_telefono:
            por_telefono[telefono] = []
        por_telefono[telefono].append(reserva)

    clientes = []
    for telefono in por_telefono:
        historial = por_telefono[telefono]
        clientes.append({
            # historial[-1] es el ÚLTIMO elemento de la lista (índice −1): su reserva más reciente.
            "nombre": historial[-1]["nombre"],
            "telefono": telefono,
            "reservas": len(historial),
            "clasificacion": clasificacion_cliente(historial),
        })
    return clientes
