# Lista principal de invitados
lista_invitados = []

# Función para agregar un invitado
def agregar_invitado(nombre):
	lista_invitados.append(nombre)

# Función para mostrar la lista de invitados
def mostrar_lista():
	print("Lista de invitados:")
	for invitado in lista_invitados:
		print(invitado)

# Función para buscar un invitado
def buscar_invitado(nombre):
	if nombre in lista_invitados:
		return "El invitado ya está en la lista"
	else:
		return "Nombre disponible"

# Función para eliminar un invitado
def eliminar_invitado(nombre):
	if nombre in lista_invitados:
		lista_invitados.remove(nombre)
		print(f"{nombre} ha sido eliminado de la lista.")
	else:
		print("Ese nombre no está en la lista.")

# Menú de usuario
def menu():
	while True:
		print("\n--- Gestor de Invitados VIP ---")
		print("2. Registrar nuevo invitado")
		print("3. Ver lista completa")
		print("4. Eliminar a alguien")
		print("5. Salir")
		opcion = input("Elige una opción: ")
		if opcion == "2":
			nombre = input("Nombre del invitado: ")
			resultado = buscar_invitado(nombre)
			if resultado == "Nombre disponible":
				agregar_invitado(nombre)
				print(f"{nombre} ha sido agregado.")
			else:
				print(resultado)
		elif opcion == "3":
			mostrar_lista()
		elif opcion == "4":
			nombre = input("Nombre a eliminar: ")
			eliminar_invitado(nombre)
		elif opcion == "5":
			print("¡Hasta luego!")
			break
		else:
			print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
	menu()
