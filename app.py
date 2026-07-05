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
