inventario =[
    ["Croquetas", 15, 20, 0],
    ["Juguete", 10, 5, 0],
    ["Champú", 5, 10, 0],
]

def mostrar_producto():
    print("\n>>>> PRODUCTOS DISPONIBLES <<<<")
    for producto in inventario:
        nombre, stock, precio = producto
        print(f"{nombre} | Stock: {stock} | Precio: ${precio}")

def vender_productos():
    nombre = input ("Ingrese el nombre del producto: ")

    for producto in inventario: 
        if producto [0].lower() == nombre.lower():
            while True:
                cantidad = int(input("Cantidad a vender: "))
                if cantidad > producto [1]:
                    print(f"[ERROR] Solo tenemos disponible: {producto [1]} en inventario. Intente de nuevo. ")
                else:
                    producto [1] -= cantidad 
                    print (f"¡Venta exitosa! Quedan tanto {producto[1]} {producto[0]} en los estantes. ")
                    return 
    print("[ERROR] Producto no encontrado. ")

def agregar_producto():
    nombre = input("Ingrese el nombre del nuevo producto: ")
    cantidad = int(input("Ingrese la cantidad inicial: "))
    precio = float(input("Ingrese el precio unitario: "))

    inventario.append([nombre, cantidad, precio])

    valor_total = cantidad * precio
    print(f"¡Éxito! El producto {nombre} ha sido agregado con exito. ")
    print(f"Valor total del producto es: ${valor_total}")

def eliminar_producto():
    nombre = input("Ingrese el nombre del producto que desea eliminar: ")

    for producto in inventario:
        if producto[0].lower() == nombre.lower():
            inventario.remove(producto)
            print(f"¡Confirmado! El Producto {nombre} ha sido elimado")
            return

        print(f"[ERROR] El producto {nombre} no se encuentra en el inventario. ")

def resumen_inventario():
    print("\n>>>>>RESUMEN DE INVENTARIO<<<<<")
    total = 0

    for producto in inventario:
        nombre, stock, precio = producto 
        valor = stock * precio 
        total += valor 
        print(f"Producto: {nombre} | Valor Estantes ${valor}")
    
    print(f"\nVALOR TOTAL DE INVENTARIO ES: ${total}")

while True:
    mostrar_productos()

    opcion = input("\n¿Que decea hacer? (Vender / Agregar / Eliminar Salir): ").lower()

    if opcion == "vender":
        vender_producto()
    elif opcion == "agregar":
        agregar_producto()
    elif opcion == "eliminar":
        eliminar_producto()
    elif opcion == "salir":
        resumen_inventario
        print("Saliendo del Sistema de Inventario....")
        break
    else:
        print("Opcion no valida, intente de nuevo.")