print("Bienvenidos al laboratorio")

nombre = input("Ingrese su nombre: ")
edad = int(input("Edad: "))
autorizacion = input("Tiene autorizacion del profesor: ")
saldo = float(input("Saldo disponible es: "))
costo = float(input("Costo del paquete es: "))

if edad >= 15 and autorizacion.lower() == "si":
    print("Ingreso concedido para", nombre)

    paquete = 0

    while saldo >= costo:
        Respuesta = input("Desea compra mas paquetes (si/no): ")

        if Respuesta.lower() == "si":
            saldo = saldo - costo
            paquete = paquete + 1
            print("Compra exitosa")
        else:
            break

    print("\nNombre del estudiant:", nombre)
    print("Paquete comprados es de: ", paquete)
    print("Saldo restante:", saldo)




