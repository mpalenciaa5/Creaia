print("Iniciando Inventario")

estante = [
    {"Pizza", "Pollo Frito", "arroz chino"},
    {"Pizza", "red bull", "cocacola", "agua"}
]

# Recorrer el estante, encontrar el agua y reemplazarlo por "vacio", luego detener el ciclo
agua_encontrada = False
for fila in estante:
    if agua_encontrada:
        break
    nueva_fila = set()
    for producto in fila:
        if producto == "agua":
            nueva_fila.add("vacio")
            agua_encontrada = True
            break
        else:
            nueva_fila.add(producto)
    if agua_encontrada:
        estante[estante.index(fila)] = nueva_fila
        break

for fila in estante:
    for producto in fila:
        print("Inventario:", producto)




