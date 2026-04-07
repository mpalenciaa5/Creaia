def categoria(prom):
    if prom < 100:
        return 'Insuficiente'
    elif prom < 300:
        return 'Regular'
    elif prom < 600:
        return 'Idoneo'
    else:
        return 'Sobreproduccion'


def imprimir_resultados(nombres, lotes, unidades):
    total_lotes = sum(lotes)
    total_unidades = sum(unidades)

    prom_lotes = [unidades[i] / lotes[i] if lotes[i] > 0 else 0.0 for i in range(len(nombres))]

    print(f"{'Producto':<15} {'Lotes':<15} {'Total unidades':<15} {'Prom. por lote':<15} {'Categoria':<15}")

    for i in range(len(nombres)):
        cat = categoria(prom_lotes[i])
        print(f"{nombres[i]:<15} {lotes[i]:<15} {unidades[i]:<15} {prom_lotes[i]:<15.2f} {cat:<15}")

    if total_lotes > 0:
        prom_general = total_unidades / total_lotes
    else:
        prom_general = 0.0

    max_unidades_idx = 0
    for i in range(1, len(nombres)):
        if unidades[i] > unidades[max_unidades_idx]:
            max_unidades_idx = i

    max_lotes_idx = 0
    for i in range(1, len(nombres)):
        if lotes[i] > lotes[max_lotes_idx]:
            max_lotes_idx = i

    print(f"\nProducto mayor cantidades: {nombres[max_unidades_idx]}")
    print(f"Producto con mas lotes: {nombres[max_lotes_idx]}")
    print(f"Promedio de productos producidos: {prom_general:.2f}")


def main():
    nombres = ['Fertilizante', 'Insecticida', 'Herbicida']
    lotes = [0, 0, 0]
    unidades = [0, 0, 0]

    while True:
        try:
            linea = input()
        except EOFError:
            break

        if linea == 'FIN':
            break

        if len(linea) != 5:
            print(f"dato invalido {linea}")
            continue

        es_numero = True
        for c in linea:
            if c < '0' or c > '9':
                es_numero = False
                break

        if not es_numero:
            print(f"dato invalido {linea}")
            continue

        codigo = int(linea[0])
        if codigo < 1 or codigo > 3:
            print(f"dato invalido {linea}")
            continue

        cantidad = int(linea[1:4])
        lotes[codigo - 1] += 1
        unidades[codigo - 1] += cantidad

    imprimir_resultados(nombres, lotes, unidades)


main()