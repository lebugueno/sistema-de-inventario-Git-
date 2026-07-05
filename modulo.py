# CODIGO PRINCIPAL(MODULO)
# -------------------------
# FUNCIONES DE VALIDACIN


def validar_codigo(codigo, productos):
    # Retorna True si el input es mayor a 0 y el código NO existe
    return len(codigo.strip()) > 0 and codigo.upper() not in productos


def validar_nombre(nombre):
    # Retorna True si el texto tiene caracteres después de quitar espacios
    return len(nombre.strip()) > 0


def validar_categoria(categoria):
    return len(categoria.strip()) > 0
