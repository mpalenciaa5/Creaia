# # def saludo():
# #     print("Hola buenos dias!")

# # def despedida():
# #     print("adios, que tengas un buen dia!")

# # def menu():
# #     print("1. Saludar")
# #     print("2. Despedirse")
# #     print("3. Salir")

# #     opcion = input("Seleccione una opcion: ")

# #     while True:
# #         match opcion:
# #             case "1":
# #                 saludo()

# #             case "2":
# #                 despedida()
        
# #             case "3":
# #                 print("saliendo....")

# #             case _:
# #                 print("Opcion no valida")

# #         opcion = input("Seleccione una opcion: ")

# # menu()
    







# # def saludo(nombre):
# #     print(f"como estas, {nombre}")


# # def despedida(nombre):
# #     print("adios, que tengas un buen dia!")
# #     print(f"Hata Luego,{nombre}")

# # def menu():
# #     print("1. Saludar")
# #     print("2. Despedirse")
# #     print("3. Salir")

# #     opcion = input("Seleccione una opcion: ")

# #     nombre = input("Ingrese su nombre: ")

# #     while True:
# #         match opcion:
# #             case "1":
# #                 saludo(nombre)

# #             case "2":
# #                 despedida(nombre)  

# #             case "3":
# #                 print("saliendo....")
        
# #             case _:
# #                 print("Opcion no valida")

# #         opcion = input("Seleccione una opcion: ")

# # menu()
    


# def calculo_impuestos(precio):
#     impuesto = precio  * 0.15
#     total = precio + impuesto 

#     return total

# def despedida(nombre):
#     print("adios, que tengas un buen dia!")
#     print(f"Hata Luego,{nombre}")

# def menu():
#     print("1. Saludar")
#     print("2. Despedirse")
#     print("3. Salir")
#     print("4. Calculo impuesto")

#     opcion = input("Seleccione una opcion: ")

#     nombre = input("Ingrese su nombre: ")

#     while True:
#         match opcion:|
#             case "1":
#                 saludo(nombre)

#             case "2":
#                 despedida(nombre)  

#             case "3":
#                 print("saliendo....")
            
#             case "4":
#                 precio = float(input("Ingrese el precio: "))
#                 precio_total = 
        
#             case _:
#                 print("Opcion no valida")

#         opcion = input("Seleccione una opcion: ")

# menu()
    



# Función para calcular la cantidad de fichas y el vuelto
def calcular_fichas(dinero, precio_ficha=500):
    cantidad = dinero // precio_ficha
    vuelto = dinero % precio_ficha
    return cantidad, vuelto

# Programa principal
def sala_videojuegos():
    while True:
        print("\n--- Sala de Videojuegos ---")
        print("1 - Comprar fichas")
        print("2 - Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            nombre = input("Ingrese su nombre: ")
            dinero = int(input("Ingrese cuánto dinero tiene: "))
            
            cantidad, vuelto = calcular_fichas(dinero)
            
            if cantidad == 0:
                print(f"{nombre}, no tiene suficiente dinero para comprar una ficha.")
            else:
                print(f"{nombre}, puede comprar {cantidad} fichas.")
                print(f"Su dinero de vuelto es: {vuelto} colones.")
        
        elif opcion == "2":
            print("Gracias por visitar la sala de videojuegos. ¡Hasta pronto!")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# Ejecutar el programa
sala_videojuegos()