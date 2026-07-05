# CODIGO PRINCIPAL(MODULO)
# -------------------------
# FUNCIONES DE VALIDACION
def validar_codigo(codigo, productos):
    # Retorna True si el input es mayor a 0 y el código NO existe
    return len(codigo.strip()) > 0 and codigo.upper() not in productos


def validar_nombre(nombre):
    # Retorna True si el texto tiene caracteres al quitar espacios
    return len(nombre.strip()) > 0


def validar_categoria(categoria):
    return len(categoria.strip()) > 0


def validar_precio(precio):
    return precio > 0


def validar_disponible(opcion):
    # Retorna True validando S o N
    return opcion.lower() in ("s", "n")


def validar_stock(stock):
    return stock >= 0


def validar_vendidos(vendidos):
    return vendidos >= 0


# ----------------------------------------------
# FUNCIONES DE VALIDACION
