cantidad = int(input("cantidad de cajas de leche:"))
if cantidad >= 20:
    print("Inventario saludable")

elif cantidad >= 1 and cantidad <= 20:
    print("Alerta Hacer pedido al provedor")

elif cantidad == 0:
    print("Urgente: Producto Agotado")



#print("===BIENVENIDOS AL CINE===")

#edad = int(input("ingrese su edad:"))
#boleta = input("tiene boleta (si/no)")

#if edad >= 18 and Boleta == "si":
    #print("Si puede entrar a ver la pelicula.")

#if edad <= 17 and Boleta == "no":
    #print("No puedes entrar")


print("====BIENVENIDOS AL CINE====")

edad = int(input("ingrese su edad:"))
entrada_comprada = input("si tiene entrada (si/no):")

if edad >= 18 and entrada_comprada == "si":
        print("Puede ingresar a ver la pelicula")

else:
    print("No puede entrar al cine")



