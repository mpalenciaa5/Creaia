class SensorPresion:
	total_lecturas = 0
	LIMITE_PELIGRO = 200

	def __init__(self, nombre, presion):
		self.nombre = nombre
		self.__presion = 0
		self.set_presion(presion)
		SensorPresion.total_lecturas += 1

	def get_presion(self):
		return self.__presion

	def set_presion(self, nuevo_valor):
		# PASO: validar dato antes de guardarlo
		if nuevo_valor < 0:
			raise ValueError("La presion no puede ser negativa")
		self.__presion = nuevo_valor


def leer_registros(nombre_archivo):
	sensores = []

	# PASO: abrir el archivo y leerlo en pares (nombre + presion)
	with open(nombre_archivo, "r", encoding="utf-8") as archivo:
		while True:
			# PASO: leer nombre del sensor/caldera
			nombre = archivo.readline().strip()

			if not nombre:
				break

			# PASO: leer valor de presion asociado al nombre anterior
			valor_texto = archivo.readline().strip()

			if not valor_texto:
				break

			presion = int(valor_texto)
			# PASO: crear objeto y agregarlo a la lista de trabajo
			sensor = SensorPresion(nombre, presion)
			sensores.append(sensor)

	return sensores


def generar_alertas(sensores, nombre_archivo_salida):
	sensores_en_peligro = []

	print("--- SISTEMA DE MONITOREO INDUSTRIAL ---")
	print("Leyendo registros de presion...")

	# PASO: recorrer cada lectura y clasificar su estado
	for sensor in sensores:
		if sensor.get_presion() > SensorPresion.LIMITE_PELIGRO:
			estado = "¡PELIGRO!"
			sensores_en_peligro.append(sensor.nombre)
		else:
			estado = "Seguro"

		print(f"Analizando: {sensor.nombre} | Estado: {estado}")

	# PASO: guardar reporte final solo con calderas en peligro
	with open(nombre_archivo_salida, "w", encoding="utf-8") as archivo_salida:
		archivo_salida.write("REPORTE DE INCIDENCIAS - CALDERAS CRITICAS\n")
		archivo_salida.write("-----------------------------------------\n")

		for indice, nombre in enumerate(sensores_en_peligro, start=1):
			archivo_salida.write(f"{indice}. {nombre}\n")

	print("[AUDITORIA] Se han generado alertas en el archivo 'alertas.txt'")
	print(f"[RESUMEN] Total de sensores procesados: {SensorPresion.total_lecturas}.")
	print("--------------------------------------")


def main():
	try:
		# INICIO: leer entradas y generar salida
		sensores = leer_registros("registros.txt")
		generar_alertas(sensores, "alertas.txt")
	except FileNotFoundError:
		print("Error: no se encontro el archivo 'registros.txt'.")
	except ValueError as error:
		print(f"Error en los datos: {error}")


if __name__ == "__main__":
	main()
