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

        case 3:
            os.system("cls")
            print("=== ACTUALIZAR PRECIO ===")
            cod = input("Ingrese el código del producto: ").strip()
            if mo.buscar_codigo(cod, productos):
                try:
                    nuevo_p = int(input("Ingrese el nuevo precio: "))
                    if mo.validar_precio(nuevo_p):
                        mo.actualizar_precio(cod, nuevo_p, productos)
                        print("¡Precio actualizado con éxito!")
                    else:
                        print("ERROR, El precio debe ser mayor a 0")
                except ValueError:
                    print("ERROR, el precio debe ser un número entero")
            else:
                print("ERROR, el producto no existe en sistema")
            os.system("pause")

        case 4:
            os.system("cls")
            print("=== AGREGAR PRODUCTO ===")
            while True:
                cod = input("Código: ").strip()
                if mo.validar_codigo(cod, productos):
                    break
                print(
                    "Error, el código no puede estar vacío o ya se encuentra registrado"
                )
            while True:
                nom = input("Nombre: ").strip()
                if mo.validar_nombre(nom):
                    break
                print("Error, el nombre no puede estar vacío")
            while True:
                cat = input("Categoría: ").strip()
                if mo.validar_categoria(cat):
                    break
                print("Error, la categoria no puede estar vacía")
            while True:
                try:
                    prec = int(input("Precio: "))
                    if mo.validar_precio(prec):
                        break
                    print("Error, el precio debe ser mayor a 0")
                except ValueError:
                    print("Error, debe ingresar números enteros")
            while True:
                disp = input("Disponible (s/n): ").strip()
                if mo.validar_disponible(disp):
                    break
                print(""" Error, Solo se permite "s" o "n" """)
            while True:
                try:
                    stk = int(input("Stock inicial: "))
                    if mo.validar_stock(stk):
                        break
                    print("Error, stock no puede ser negativo")
                except ValueError:
                    print("Error, debe ingresar números enteros")
            while True:
                try:
                    ven = int(input("Vendidos: "))
                    if mo.validar_vendidos(ven):
                        break
                    print("Error, la cantidad de ventas no puede ser negativa")
                except ValueError:
                    print("Error, debe ingresar números enteros")
            if mo.agregar_producto(
                cod, nom, cat, prec, disp, stk, ven, productos, inventario
            ):
                print(f"""{cod.upper()} fue agregado exitosamente!""")
            else:
                print("Error al ingresar producto")
            os.system("pause")

        case 5:
            os.system("cls")
            print("=== ELIMINAR PRODUCTO ===")
            cod = input("Ingrese el código del producto a eliminar: ").strip()
            if mo.eliminar_producto(cod, productos, inventario):
                print(f"¡Producto '{cod.upper()}' fue eliminado exitosamente!")
            else:
                print("ERROR, sin registro")
            os.system("pause")

        case 6:
            os.system("cls")
            print("=== LISTADO GENERAL DE PRODUCTOS ===")
            lista = mo.mostrar_productos(productos, inventario)
            if len(lista) == 0:
                print("No hay registros en este momento")
            else:
                for info in lista:
                    estado = "Sí" if info[4] else "No"
                    print(f"""
                        [{info[0]}] {info[1]} 
                        Categoría:  {info[2]} 
                        Precio:     ${info[3]}
                        Disponible: {estado}
                        Stock:      {info[5]}
                        Vendidos:   {info[6]}
                        """)
            os.system("pause")

        case 7:
            os.system("cls")
            print("""
                Saliendo del sistema
                ¡Hasta pronto!""")
            os.system("pause")
            break
