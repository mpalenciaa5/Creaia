# # inventario = [
# #     [10, 4, 8],
# #     [5, 12, 3],
# #     [7, 20, 6]
# # ]

# # total = sum(
# #     fruta
# #     for estante in inventario
# #     for fruta in estante
# #     if fruta > 5 and fruta % 2 == 0
# # )

# # print(total)


# # precios_pasillos = [
# #     [10.0, 55.0, 20.0],
# #     [45.0, 80.0, 12.0],
# #     [100.0, 30.0, 48.0]
# # ]

# # for i in range(len(precios_pasillos)):
# #     for j in range(len(precios_pasillos[i])):
# #         precio = precios_pasillos[i][j]
# #         if precio < 50:
# #             precios_pasillos[i][j] = round(precio * 1.10, 2)

# # print("Precios finales:")
# # for fila in precios_pasillos:
# #     print(fila)


# precios_pasillos= [

# [10.0,55.0,20.0],
# [45.0,80.0,12.0],
# [100.0,30.0,48.0]

# ]

# for i in range(len(precios_pasillos)):
#   for j in range(len(precios_pasillos[i])):
#     precio=precios_pasillos[i][j]
#     if precio<50:
#       precios_pasillos[i][j]=round(precio*1.10,2)
# print('Precios finales:')
# for fila in precios_pasillos:
#   print(fila)

# Proyecto_Apellido_Nombre.py
# Autor: [Tu Nombre]
# Curso: Fundamentos de Programación
# Profesor: Diego Orozco
# Fecha: 20/03/2026
# Descripción: Análisis de producción de Productos Agroindustriales Comodín S.A.

# ---------------- FUNCIONES ----------------

# Clasificación según promedio de unidades por lote
def clasificar(promedio):
    if 0 <= promedio <= 99:
        return "Insuficiente"
    elif 100 <= promedio <= 299:
        return "Regular"
    elif 300 <= promedio <= 599:
        return "Idoneo"
    elif 600 <= promedio <= 999:
        return "Sobreproduccion"
    else:
        return "Dato invalido"

# Imprimir tabla con formato de 15 caracteres por columna
def imprimir_tabla(lotes, unidades):
    print(f"{'Producto':15} {'Lotes':15} {'Total unidades':15} {'Prom. por lote':15} {'Categoria':15}")
    nombres = ["Fertilizante", "Insecticida", "Herbicida"]
    for i in range(3):
        if lotes[i] > 0:
            promedio = unidades[i] / lotes[i]
        else:
            promedio = 0
        categoria = clasificar(promedio)
        print(f"{nombres[i]:15} {lotes[i]:15} {unidades[i]:15} {promedio:15.2f} {categoria:15}")

# ---------------- PROGRAMA PRINCIPAL ----------------
def main():
    lotes = [0, 0, 0]       # cantidad de lotes por producto
    unidades = [0, 0, 0]    # total de unidades por producto
    productos = [1, 2, 3]   # códigos válidos

    while True:
        entrada = input()
        if entrada == "FIN":
            break
        # Validación de longitud y dígitos
        if len(entrada) != 5 or not entrada.isdigit():
            print("dato invalido", entrada)
            continue

        codigo = int(entrada[0])
        cantidad = int(entrada[1:4])
        entregado = entrada[4]

        # Validación de código y estado de entrega
        if codigo not in productos or entregado not in ["0", "1"]:
            print("dato invalido", entrada)
            continue

        # Acumulación en listas
        idx = productos.index(codigo)
        lotes[idx] += 1
        unidades[idx] += cantidad

    # Imprimir tabla comparativa
    imprimir_tabla(lotes, unidades)

    # Resumen general
    nombres = ["Fertilizante", "Insecticida", "Herbicida"]
    mayor_unidades = nombres[unidades.index(max(unidades))]
    mayor_lotes = nombres[lotes.index(max(lotes))]
    total_lotes = sum(lotes)
    total_unidades = sum(unidades)
    promedio_general = total_unidades / total_lotes if total_lotes > 0 else 0

    print("\nProducto mayor cantidades:", mayor_unidades)
    print("Producto con mas lotes:", mayor_lotes)
    print("Promedio de productos producidos:", round(promedio_general, 2))

# Ejecutar programa
main()