products = {
    1: {'name': 'Fertilizante', 'lots': 0, 'total': 0},
    2: {'name': 'Insecticida', 'lots': 0, 'total': 0},
    3: {'name': 'Herbicida', 'lots': 0, 'total': 0}
}

while True:
    line = input().strip()
    if line == 'FIN':
        break
    if len(line) != 5 or line[0] not in '123':
        print(f"dato invalido {line}")
        continue
    product = int(line[0])
    quantity = int(line[1:4])
    delivered = int(line[4])
    products[product]['lots'] += 1
    products[product]['total'] += quantity

# Compute averages and categories
for p in products.values():
    if p['lots'] > 0:
        p['avg'] = p['total'] / p['lots']
        if p['avg'] < 100:
            p['category'] = 'Insuficiente'
        elif p['avg'] < 300:
            p['category'] = 'Regular'
        elif p['avg'] < 600:
            p['category'] = 'Idoneo'
        else:
            p['category'] = 'Sobreproduccion'
    else:
        p['avg'] = 0
        p['category'] = 'N/A'

# Print table
print("       Producto           Lotes  Total unidades  Prom. por lote       Categoria")
for key in [1,2,3]:
    p = products[key]
    print(f"{p['name']:>15} {p['lots']:>15} {p['total']:>15} {p['avg']:>18.2f} {p['category']:>20}")

# Find product with most units
max_total = max(products.values(), key=lambda x: x['total'])
print(f"\nProducto mayor cantidades: {max_total['name']}")

# Product with most lots
max_lots = max(products.values(), key=lambda x: x['lots'])
print(f"Producto con mas lotes: {max_lots['name']}")

# Overall average of averages
avgs = [p['avg'] for p in products.values() if p['lots'] > 0]
if avgs:
    overall_avg = sum(avgs) / len(avgs)
    print(f"Promedio de productos producidos: {overall_avg:.2f}")
else:
    print("Promedio de productos producidos: 0.00")