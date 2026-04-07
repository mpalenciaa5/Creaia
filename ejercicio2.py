# Ejercicio 2 - Ajuste de precios por inflación
# Si el producto cuesta menos de 50, subir precio en 10%

precios_pasillos = [
    [10.0, 55.0, 20.0],
    [45.0, 80.0, 12.0],
    [100.0, 30.0, 48.0]
]

# Declarar en una variable el 10 porciento de incremento
incremento = 0.10

# Recorrer la matriz y aplicar la condición
for i in range(len(precios_pasillos)):
    for k in range(len(precios_pasillos[i])):
        precio = precios_pasillos[i][k]
        if precio < 50:
            # Aplicar el incremento y guardar el nuevo valor en la matriz
            precios_pasillos[i][k] = round(precio * (1 + incremento), 2)

# Mostrar la matriz ya modificada
print("Precios finales:")
for fila in precios_pasillos:
    print(fila)
