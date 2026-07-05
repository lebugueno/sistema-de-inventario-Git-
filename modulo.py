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
# FUNCIONES DE TRANSACCION
def pedir_opcion():
    try:
        op = int(input("Ingrese opción (1-7): "))
        return op
    except ValueError:
        return -1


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


# ---OPCION 3 parte 2----
def actualizar_precio(codigo, nuevo_precio, productos):
    cod = codigo.upper()
    if cod in productos:
        productos[cod][2] = nuevo_precio
        return True
    return False


# ---OPCION 4----
def agregar_producto(
    codigo,
    nombre,
    categoria,
    precio,
    disponible,
    stock,
    vendidos,
    productos,
    inventario,
):
    cod = codigo.upper()

    if cod in productos:
        return False

    if disponible.lower() == "s":
        disp = True
    else:
        disp = False

    productos[cod] = [nombre, categoria, precio, disp]
    inventario[cod] = [stock, vendidos]
    return True


# ---OPCION 5----
def eliminar_producto(codigo, productos, inventario):
    cod = codigo.upper()
    if cod in productos:
        del productos[cod]
        del inventario[cod]
        return True
    return False


# ---OPCION 6----
def mostrar_productos(productos, inventario):
    lista_ordenada = []
    for cod, datos in productos.items():
        info = [
            cod,
            datos[0],
            datos[1],
            datos[2],
            datos[3],
            inventario[cod][0],
            inventario[cod][1],
        ]
        lista_ordenada.append(info)
    return lista_ordenada
