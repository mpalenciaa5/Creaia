class CuentaBancaria:
	tasa_interes_global = 0.05
	total_cuentas_creadas = 0

	def __init__(self, titular, saldo_inicial=0):
		self.__saldo = 0
		self.__titular = ""
		self.titular = titular
		self.__saldo = saldo_inicial
		CuentaBancaria.total_cuentas_creadas += 1

	@property
	def saldo(self):
		return self.__saldo

	@property
	def titular(self):
		return self.__titular

	@titular.setter
	def titular(self, nuevo_titular):
		if not nuevo_titular.strip():
			print("El nombre del titular no puede estar en blanco.")
			return
		self.__titular = nuevo_titular

	def depositar(self, cantidad):
		if cantidad > 0:
			self.__saldo += cantidad
			print(f"{self.titular} depositó {cantidad}. Saldo actual: {self.saldo}")
		else:
			print("La cantidad a depositar debe ser mayor a 0.")

	def retirar(self, cantidad):
		if cantidad > 0 and cantidad <= self.__saldo:
			self.__saldo -= cantidad
			print(f"{self.titular} retiró {cantidad}. Saldo actual: {self.saldo}")
		else:
			print("No se puede realizar el retiro.")

	def proyectar_interes(self):
		ganancia = self.__saldo * CuentaBancaria.tasa_interes_global
		print(f"{self.titular} ganará {ganancia} este año con una tasa de {CuentaBancaria.tasa_interes_global * 100}%.")

	@classmethod
	def modificar_tasa_interes(cls, nueva_tasa):
		cls.tasa_interes_global = nueva_tasa
		print(f"La tasa de interés global ahora es {cls.tasa_interes_global * 100}%.")



cuentas = {}

def seleccionar_cuenta():
	if not cuentas:
		print("Error: No hay cuentas registradas.")
		return None
	print("\nCuentas:", ", ".join(cuentas.keys()))
	return input("Nombre del titular: ").strip() if input("¿Existe la cuenta? (s/n): ").lower() == 's' else None

def obtener_numero(mensaje):
	try:
		return float(input(mensaje))
	except ValueError:
		print("Error: Ingrese un número válido.")
		return None

menu = """
1. Crear cuenta | 2. Depositar | 3. Retirar | 4. Ver saldo
5. Proyectar intereses | 6. Cambiar tasa | 7. Total cuentas | 8. Salir
"""

while True:
	print(menu)
	opcion = input("Opción: ").strip()
	
	if opcion == "1":
		nombre = input("Nombre del titular: ").strip()
		if nombre and nombre not in cuentas:
			saldo = obtener_numero("Saldo inicial: ")
			if saldo is not None and saldo >= 0:
				cuentas[nombre] = CuentaBancaria(nombre, saldo)
				print(f" Cuenta creada para {nombre}")
	
	elif opcion == "2":
		print("\nCuentas:", ", ".join(cuentas.keys()))
		nombre = input("Nombre: ").strip()
		if nombre in cuentas:
			cantidad = obtener_numero("Cantidad a depositar: ")
			if cantidad and cantidad > 0:
				cuentas[nombre].depositar(cantidad)
	
	elif opcion == "3":
		print("\nCuentas:", ", ".join(cuentas.keys()))
		nombre = input("Nombre: ").strip()
		if nombre in cuentas:
			cantidad = obtener_numero("Cantidad a retirar: ")
			if cantidad and cantidad > 0:
				cuentas[nombre].retirar(cantidad)
	
	elif opcion == "4":
		print("\nCuentas:", ", ".join(cuentas.keys()))
		nombre = input("Nombre: ").strip()
		if nombre in cuentas:
			print(f"Saldo de {nombre}: ${cuentas[nombre].saldo:.2f}")
	
	elif opcion == "5":
		print("\nCuentas:", ", ".join(cuentas.keys()))
		nombre = input("Nombre: ").strip()
		if nombre in cuentas:
			cuentas[nombre].proyectar_interes()
	
	elif opcion == "6":
		tasa = obtener_numero("Nueva tasa (ej: 0.10 para 10%): ")
		if tasa is not None and tasa >= 0:
			CuentaBancaria.modificar_tasa_interes(tasa)
	
	elif opcion == "7":
		print(f"Total de cuentas: {CuentaBancaria.total_cuentas_creadas}")
	
	elif opcion == "8":
		print("¡Gracias por usar el sistema!")
		break
	
	else:
		print("Opción no válida.")
