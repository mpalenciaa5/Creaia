class Producto:
	def __init__(self, nombre, precio):
		self.nombre = nombre
		self.precio = float(precio)

	def __add__(self, otro):
		if isinstance(otro, Producto):
			return self.precio + otro.precio
		return self.precio + float(otro)

	def __sub__(self, otro):
		if isinstance(otro, Producto):
			return self.precio - otro.precio
		return self.precio - float(otro)

	def __lt__(self, otro):
		if not isinstance(otro, Producto):
			return NotImplemented
		return self.precio < otro.precio

	def __gt__(self, otro):
		if not isinstance(otro, Producto):
			return NotImplemented
		return self.precio > otro.precio

	def __eq__(self, otro):
		if not isinstance(otro, Producto):
			return NotImplemented
		return self.precio == otro.precio

	def __str__(self):
		return f"{self.nombre}: Q{self.precio:.2f}"


def total_inventario(productos):
	return sum(producto.precio for producto in productos)


def main():
	productos = [
		Producto("Laptop", 1200),
		Producto("Mouse", 25),
		Producto("Teclado", 80),
		Producto("RTX 3080", 320),
	]

	print("=== Productos ===")
	for producto in productos:
		print(producto)

	print("\n=== Operaciones con sobrecarga ===")
	print(f"Suma Laptop + RTX 3080: Q{productos[0] + productos[3]:.2f}")
	print(f"Resta Laptop - Teclado: Q{productos[0] - productos[2]:.2f}")

	if productos[0] > productos[1]:
		print(f"{productos[0].nombre} es más caro que {productos[1].nombre}.")

	if productos[1] < productos[2]:
		print(f"{productos[1].nombre} es más barato que {productos[2].nombre}.")

	productos_ordenados = sorted(productos)
	print("\n=== Clasificación por precio (menor a mayor) ===")
	for producto in productos_ordenados:
		print(producto)

	total = total_inventario(productos)
	producto_mas_caro = max(productos)

	print("\n=== Resumen final ===")
	print(f"Total en inventario: Q{total:.2f}")
	print(f"Producto con mayor precio: {producto_mas_caro}")


if __name__ == "__main__":
	main()
