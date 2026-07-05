import os
import modulo as mo

productos = {}
inventario = {}


def leer_opcion():
    while True:
        try:
            op = int(input("Ingrese opción (1-7): "))
            if 1 <= op <= 7:
                return op
            else:
                print(">> ERROR: La opción debe estar entre 1 y 7.")
        except ValueError:
            print(">> ERROR: Debe ingresar un número entero, no letras.")


while True:
    os.system("cls")
    print("""
    ===== SISTEMA DE INVENTARIO =====
    1. Stock por categoría
    2. Buscar por rango de precio
    3. Actualizar precio
    4. Agregar producto
    5. Eliminar producto
    6. Mostrar productos
    7. Salir
    =================================
    """)
    op = leer_opcion()

    match op:
        case 1:
            os.system("cls")
            print("=== STOCK POR CATEGORÍA ===")
            cat = input("Ingrese categoría a buscar: ").strip()
            total = mo.stock_categoria(cat, productos, inventario)
            print(f"""El stock total en "{cat}" es: {total}""")
            os.system("pause")
        case 2:
            os.system("cls")
            print("=== BUSCAR POR RANGO DE PRECIO ===")
            try:
                p_min = int(input("Precio mínimo: "))
                p_max = int(input("Precio máximo: "))
                lista = mo.buscar_precio(p_min, p_max, productos, inventario)
                if len(lista) > 0:
                    print("\n=== Productos encontrados ===")
                    for prod in lista:
                        print(prod)
                else:
                    print("No se encontraron productos en el rango ingresado")
            except ValueError:
                print("ERROR, los precios deben ser números enteros")
            os.system("pause")
