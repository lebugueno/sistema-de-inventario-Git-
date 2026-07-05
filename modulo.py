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
# ---OPCION 1----
def stock_categoria(categoria, productos, inventario):
    total_stock = 0
    for cod, datos in productos.items():
        if datos[1].lower() == categoria.lower():
            total_stock += inventario[cod][0]
    return total_stock


# ---OPCION 2----
def buscar_precio(precio_min, precio_max, productos, inventario):
    encontrados = []
    for cod, datos in productos.items():
        precio = datos[2]
        stock = inventario[cod][0]
        if precio_min <= precio <= precio_max and stock > 0:
            encontrados.append(f"{datos[0]} -- {cod}")

    encontrados.sort()
    return encontrados


# ---OPCION 3 parte 1----
def buscar_codigo(codigo, productos):
    cod = codigo.upper()
    return cod in productos
