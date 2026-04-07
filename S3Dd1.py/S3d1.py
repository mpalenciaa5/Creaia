#Instruccions. El gerente necesita que la computadora entienda tres conceptos nuevos que antes no conocia en la sucrusal.
#1. Un "Cajero".
#2. Un "Inventario".
#3. Un "VehiculoReparto".

# Paso 1: Tu tarea es crear el "Plano Arquitectonico" (Clase) de cada uno usando la palabra pass.
# Paso 2: Fabrica dos objetos reales a apartir de la clase Cajero. Imprimelos en pantalla.
# Paso 3: Una tienda normalmente tiene un solo registro central. Fabrica un (1) solo objeto de clases Inventario y guárdalo en la variable inventario_principal. Imprímelo en pantalla.
# Paso 4: Finalmente, fabrica una flota entera de tres vehículos. 

# class Cajero:
#     pass

# class Inventario:
#     pass

# class VehiculoReparto:
#     pass

# cajero1 = Cajero()
# cajero2 = Cajero()
# print(cajero1)
# print(cajero2)

# inventario_principal = Inventario()
# print(inventario_principal)

# vehiculo1 = VehiculoReparto()
# vehiculo2 = VehiculoReparto()
# vehiculo3 = VehiculoReparto()
# print(vehiculo1)
# print(vehiculo2)
# print(vehiculo3)


#Instrucción:
# 1. Crea una clase llamada FacturaEmitida usando pass. 
# 2. Crea una segunda clase llamada TerminalDePago usando pass. 
# 3. Fabrica dos objetos de la clase Factura Emitida y guárdalos en las variables factura_001 y factura_002.
# 4. Fabrica un objeto de la clase TerminalDePago llamado terminal_principal.
# 5.  Usa la función type() dentro de un print() para que Python te diga qué tipo de molde se usó para fabricar terminal_principal.
# 6. Usa la función id() para imprimir el número de cédula (dirección de memoria) de factura_001 y luego el de factura_002.
# 7. Evaluar si el id de factura_001 es igual al id de factura_002. e imprimir el resultado.

class FacturaEmitida:
    pass

class TerminalDePago:
    pass

factura_001 = FacturaEmitida()
factura_002 = FacturaEmitida()  

terminal_principal = TerminalDePago()

print(type(terminal_principal))

print(id(factura_001))
print(id(factura_002))
print(id(factura_001) == id(factura_002))

