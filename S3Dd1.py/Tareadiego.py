class Camion:
    pass

class CentroLogistico:
    pass

camion = Camion()
camion2 = Camion()
camion3 = Camion()
camion4 = Camion()
camion5 = Camion()

garaje_principal = [camion, camion2, camion3, camion4, camion5]

total_camiones = len(garaje_principal)
print(f"Total de camiones: {total_camiones}")


impuesto_total = total_camiones * 500
print(f"Impuesto total de circulación: Q. {impuesto_total}")

print("\nDirecciones de memoria de los camiones:")
for camion_obj in garaje_principal:
    print(f"ID del camión: {id(camion_obj)}")

print("\nVerificación de capacidad:")
if total_camiones > 4:
    print("¡Capacidad excedida! Debes mover camiones a otra sucursal")
else:
    print("Capacidad óptima")
