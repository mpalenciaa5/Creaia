# edad = int(input("digite su edad: "))
# precio_entrada = 1000

# if edad <= 12:
#     print("si el cliente es niño, no tiene el descuento del 40%")
#     total = precio_entrada * 0.4

# elif edad >= 35:
#     print("el cliente es un adulto mayo, tiene un descuento de 25%")
#     total = precio_entrada * 0.75
    
# else:
#     print("el cliente es un adulto, no tiene el descuento")
#     total = precio_entrada

# print("El precio total de la entrada es: ", total)


cantidad = int(input("cantidad de cajas de leche:"))
if cantidad >= 20:
    print("Inventario saludable")

elif cantidad >= 1:
    print("Alerta Hacer pedido al provedor")

else: 
    print("Urgente: Producto Agotado")



