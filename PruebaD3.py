#===============================================
#               Ejercicio No. 1
#===============================================

nombre = input("Ingrese el nombre del participante: ")
edad = int(input("Ingrese la edad: "))
confirmacion = input("¿Tiene inscripción confirmada? (si/no): ")
if edad >= 15 and confirmacion == "si":
    print(f"¡Bienvenido/a! Puedes entrar al torneo.")
else:
    print(f"Lo siento, no cumples con los requisitos para entrar.")


#===============================================
#               Ejercicio No. 2
#===============================================

bateria = int(input("Ingrese el porcentaje de batería: "))
if bateria <= 20:
    print("Debe cargar el celular")
else:
    print("La batería es suficiente")



#===============================================
#               Ejercicio No. 3
#===============================================

peso = float(input("Peso del paquete: "))

if peso < 1:
    print("Paquete liviano")
elif peso <= 5:
    print("Paquete estándar")
else:
    print("Paquete pesado")


#===============================================
#               Ejercicio No. 4
#===============================================

color = input("Ingrese el color del semáforo (verde/amarillo/rojo): ")

if color == "verde":
    print("Avanzar")

elif color == "amarillo":
    print("Precaución")

else:
    print("Detenerse")


#===============================================
#               Ejercicio No. 5
#===============================================


nombre = input("Nombre del cliente: ")
edad = int(input("Edad: "))
tipo_entrada = input("Tipo de entrada (general/vip): ").lower()
dinero = float(input("Dinero disponible: "))
precio_bebida = float(input("Precio de la bebida especial: "))

if tipo_entrada == "vip" and edad >= 18:
    print(f"Acceso VIP aprobado para {nombre}")
    
    desea_bebida = input("¿Desea comprar bebida especial? (si/no): ").lower()
    
    if desea_bebida == "si":
        if dinero >= precio_bebida:
            cambio = dinero - precio_bebida
            print("Compra de bebida aprobada")
            print(f"Cambio: {cambio}")
        else:
            print("No tiene suficiente dinero para comprar la bebida especial")
    else:
        print("No se realizó compra de bebida especial")
else:
    print("No puede ingresar al área VIP")



#===============================================
#               Ejercicio No. 6
#===============================================A

nombre = input("Nombre del estudiante: ")
promedio = float(input("Promedio final: "))
ingreso_familiar = float(input("Ingreso familiar mensual: "))
materias_aprobadas = int(input("Cantidad de materias aprobadas: "))

resultado = "Sin beca"
monto = 0

if promedio < 70:
    resultado = "Sin beca"
    monto = 0
elif 70 <= promedio <= 84:
    if ingreso_familiar <= 400000:
        resultado = "Beca parcial"
        monto = 50000
    else:
        resultado = "Sin beca"
        monto = 0
elif promedio >= 85:
    if materias_aprobadas >= 5 and ingreso_familiar <= 400000:
        resultado = "Beca completa"
        monto = 100000
    else:
        resultado = "Beca parcial"
        monto = 50000

print(f"\nEstudiante: {nombre}")
print(f"Resultado: {resultado}")
print(f"Monto asignado: {monto}")


#===============================================
#               Ejercicio No. 7
#===============================================

nombre = input("Nombre del cliente: ")
temporada = input("Temporada (alta, media, baja): ").lower()
noches = int(input("Cantidad de noches: "))
precio_base = float(input("Precio base por noche: "))
membresia = input("¿Tiene membresía? (si/no): ").lower()

subtotal = precio_base * noches

match temporada:
    case "alta":
        subtotal = subtotal * 1.20
    case "media":
        subtotal = subtotal * 1.10
    case "baja":
        subtotal = subtotal
    case _:
        print("Temporada inválida")

descuento = 0
if membresia == "si" and noches >= 3:
    descuento = subtotal * 0.15
elif membresia == "si" or noches == 2:
    descuento = subtotal * 0.05

total_final = subtotal - descuento

print(f"\nCliente: {nombre}")
print(f"Subtotal con recargo: {subtotal}")
print(f"Descuento aplicado: {descuento}")
print(f"Total final: {total_final}")

#===============================================
#               Ejercicio No. 8
#===============================================


opcion = input("Opción (1/matricular, 2/notas, 3/certificado, 4/salir): ").lower()
tipo_usuario = input("Tipo de usuario (admin, profesor, estudiante): ").lower()
promedio = float(input("Promedio del estudiante: "))

match opcion:
    case "1" | "matricular":
        match tipo_usuario:
            case "admin":
                print("Matrícula realizada correctamente")
            case "profesor":
                print("Matrícula realizada correctamente")
            case _:
                print("Permiso denegado: solo admin o profesor pueden matricular.")

    case "2" | "notas":
        match tipo_usuario:
            case "profesor":
                print("Acceso a notas concedido")
            case "estudiante":
                print("Acceso a notas concedido")
            case _:
                print("Permiso denegado: solo profesor o estudiante pueden ver notas.")

    case "3" | "certificado":
        match tipo_usuario:
            case "estudiante":
                if promedio >= 70:
                    print("Certificado generado correctamente")
                else:
                    print("No cumple requisitos: promedio insuficiente.")
            case _:
                print("Permiso denegado: solo estudiantes pueden generar certificado.")

    case "4" | "salir":
        print("Programa terminado.")

    case _:
        print("Error: opción inválida.")


#===============================================
#               Ejercicio No. 9
#===============================================

nombre = input("Nombre del cliente: ")
producto = input("Nombre del producto: ")
precio_unitario = float(input("Precio unitario: "))
cantidad_deseada = int(input("Cantidad deseada: "))
cantidad_stock = int(input("Cantidad en stock: "))
membresia = input("¿Tiene membresía gamer? (si/no): ").lower()

if cantidad_deseada > cantidad_stock:
    print("No se puede hacer la venta: stock insuficiente.")
else:
    subtotal = precio_unitario * cantidad_deseada
    descuento = 0

    if subtotal > 50000 and membresia == "si":
        descuento = subtotal * 0.20
    elif subtotal > 30000 or membresia == "si":
        descuento = subtotal * 0.10
    else:
        descuento = 0

    total_final = subtotal - descuento

    print("\nVenta aprobada")
    print(f"Subtotal: {subtotal}")
    print(f"Descuento: {descuento}")
    print(f"Total final: {total_final}")

#===============================================
#               Ejercicio No. 10
#===============================================

nombre = input("Nombre del jugador: ")
clase = input("Clase del jugador (guerrero, mago, arquero): ").lower()
print("Menú de misiones:")
print("1 - bosque")
print("2 - castillo")
print("3 - dragón")
print("4 - salir")
opcion = input("Opción: ").lower()
nivel = int(input("Nivel del jugador: "))
enemigos = int(input("Cantidad de enemigos derrotados: "))

recompensa_base = 0
bono = 0
misión = ""

match opcion:
    case "1" | "bosque":
        if nivel >= 1:
            misión = "bosque"
            recompensa_base = enemigos * 10
        else:
            print("No cumple requisitos: nivel insuficiente.")

    case "2" | "castillo":
        if nivel >= 5:
            misión = "castillo"
            recompensa_base = enemigos * 20
            match clase:
                case "guerrero":
                    bono = 50
                case "mago":
                    bono = 50
        else:
            print("No cumple requisitos: nivel insuficiente.")

    case "3" | "dragón":
        if nivel >= 10:
            match clase:
                case "guerrero":
                    misión = "dragón"
                    recompensa_base = enemigos * 50
                    if enemigos > 3:
                        bono = 100
                case "arquero":
                    misión = "dragón"
                    recompensa_base = enemigos * 50
                    if enemigos > 3:
                        bono = 100
                case _:
                    print("No cumple requisitos: clase incorrecta.")
        else:
            print("No cumple requisitos: nivel insuficiente.")

    case "4" | "salir":
        print("Has salido del panel de misiones.")

    case _:
        print("Opción inválida.")

if misión != "":
    print(f"\nMisión {misión} completada")
    print(f"Recompensa base: {recompensa_base}")
    if bono > 0:
        print(f"Bono adicional: {bono}")
    print(f"Recompensa total: {recompensa_base + bono}")