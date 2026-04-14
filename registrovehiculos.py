class Vehiculo:
	def __init__(self, placa, marca, modelo, kilometraje=0):
		if kilometraje < 0:
			raise ValueError("El kilometraje inicial no puede ser negativo.")

		self.placa = placa.upper().strip()
		self.marca = marca.strip().title()
		self.modelo = modelo.strip().title()
		self.kilometraje = kilometraje
		self.disponible = True
		self.km_salida = 0

	def iniciar_alquiler(self):
		if not self.disponible:
			raise ValueError(f"El vehiculo {self.placa} no esta disponible.")
		self.disponible = False
		self.km_salida = self.kilometraje

	def finalizar_alquiler(self, kilometraje_final):
		if self.disponible:
			raise ValueError(f"El vehiculo {self.placa} no esta en alquiler.")
		if kilometraje_final < self.km_salida:
			raise ValueError("El kilometraje final no puede ser menor al de salida.")

		recorrido = kilometraje_final - self.km_salida
		self.kilometraje = kilometraje_final
		self.disponible = True
		self.km_salida = 0
		return recorrido

	def __str__(self):
		estado = "Disponible" if self.disponible else "Alquilado"
		return f"{self.placa} | {self.marca} {self.modelo} | Km: {self.kilometraje} | Estado: {estado}"


class FlotaAlquiler:
	def __init__(self):
		self.vehiculos = {}
		self.tarifa_diaria = 250

	def registrar_vehiculo(self, placa, marca, modelo, kilometraje=0):
		placa = placa.upper().strip()
		if placa in self.vehiculos:
			raise ValueError(f"Ya existe un vehiculo con la placa {placa}.")
		self.vehiculos[placa] = Vehiculo(placa, marca, modelo, kilometraje)

	def contar_disponibles(self):
		contador = 0
		for vehiculo in self.vehiculos.values():
			if vehiculo.disponible:
				contador += 1
		return contador

	def listar_vehiculos(self):
		if not self.vehiculos:
			print("No hay vehiculos registrados.")
			return
		for vehiculo in self.vehiculos.values():
			print(vehiculo)

	def buscar_vehiculo(self, placa):
		placa = placa.upper().strip()
		if placa not in self.vehiculos:
			raise ValueError(f"No existe un vehiculo con la placa {placa}.")
		return self.vehiculos[placa]

	def alquilar_vehiculo(self, placa):
		vehiculo = self.buscar_vehiculo(placa)
		vehiculo.iniciar_alquiler()
		return vehiculo

	def devolver_vehiculo(self, placa, kilometraje_final, dias):
		if dias <= 0:
			raise ValueError("La cantidad de dias debe ser mayor que cero.")

		vehiculo = self.buscar_vehiculo(placa)
		recorrido = vehiculo.finalizar_alquiler(kilometraje_final)
		costo = dias * self.tarifa_diaria

		print(f"Vehiculo devuelto: {vehiculo.placa} | Km recorridos: {recorrido} | Costo total: ${costo:.2f}")
		return costo

	def actualizar_tarifa_diaria(self, nueva_tarifa):
		if nueva_tarifa <= 0:
			raise ValueError("La tarifa diaria debe ser mayor que cero.")
		self.tarifa_diaria = nueva_tarifa
if __name__ == "__main__":
	flota = FlotaAlquiler()

	flota.registrar_vehiculo("ABC123", "Toyota", "Corolla", 15000)
	flota.registrar_vehiculo("XYZ789", "Nissan", "Versa", 8200)

	print("Flota inicial")
	flota.listar_vehiculos()
	print(f"Vehiculos disponibles: {flota.contar_disponibles()}")

	print("\nAlquiler de ABC123")
	flota.alquilar_vehiculo("ABC123")
	print(flota.vehiculos["ABC123"])

	print("\nDevolucion de ABC123")
	flota.devolver_vehiculo("ABC123", kilometraje_final=15120, dias=3)

	print("\nActualizacion de tarifa")
	flota.actualizar_tarifa_diaria(320)
	print(f"Nueva tarifa diaria vigente: ${flota.tarifa_diaria:.2f}")

	print("\nEstado final de la flota")
	flota.listar_vehiculos()
