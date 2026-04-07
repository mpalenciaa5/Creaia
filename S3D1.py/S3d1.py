# def mensaje_bienvenida():
#     print("Bienvenido al sistema de ventas")
#     print("Esperando que tengas una excelente compra")

# mensaje_bienvenida()



# def saludar_cliente(nombre):
#     print(f"Hola {nombre} Bienvenido al gimnasio")

# nombre = input("Ingrese su nombre: ")

# saludar_cliente(nombre)


# def calcular_total(precio, cantidad):
#     total = precio * cantidad
#     return total 


# precio = float (input("ingrese el precio del producto: "))
# cantidad = int(input("cantidad de producto: "))

# total = calcular_total(precio, cantidad)
# print(f"El total a pagar es: {total}")



def calcular_fichas(dinero, precio):
    cantidad_fichas = dinero // precio
    vuelto = dinero % precio
    return cantidad_fichas, vuelto 

opcion = 0

def sala_videojuegos():
    while True:
        print("-----Sala de Video Juego-----")
        print("1. Compra de fichas")
        print("2. Salir del video juego")

        opcion = input("Elija una opcion: ")
        
        if opcion == "1":
            nombre = input("Ingrese su nombre: ")
            dinero = int(input("Ingrese cuanto dinero tiene: "))
            
            cantidad, vuelto = calcular_fichas(dinero)

            if cantidad == 0
                print(f"{nombre}, no tiene suficiente dinero para comprar una ficha")

            else:
                print(f"{nombre}, puede comprar {cantidad} fichas.")
                print(f"su vuelto es: {vuelto} ")

        elif opcion == "2":
            print("Gracias por visitar la sala de videojuego, Nos vemos pronto")
            break
        else:
            print("Opcion invalidad intente de nuevo. ")


sala_videojuegos()




## 4. ejercicio integrador
# Una sala de videojuegos vende fichas para poder jugar en las máquinas.
# Cada ficha cuesta 500 colones.

# El sistema debe permitir que varios clientes compren fichas durante el día.
# El programa debe:

# 1. Mostrar un menú con las siguientes opciones:
# ```
# 1 - Comprar fichas
# 2 - Salir
# ```

# 2. Si el cliente desea comprar fichas:
# * pedir el nombre del cliente
# * pedir cuánto dinero tiene
# * calcular cuántas fichas puede comprar
# * calcular cuánto dinero le sobra

# 3. Reglas del sistema:
# * si el cliente no tiene dinero suficiente para al menos una ficha, el sistema debe indicarlo
# * si tiene suficiente dinero, se debe mostrar:
# ```
# Cantidad de fichas que puede comprar
# Dinero de vuelto
# ```

# 4. El programa debe repetirse usando un ciclo while hasta que el usuario elija salir.
# 5. El cálculo de fichas debe realizarse mediante una función con parámetros y retorno.

