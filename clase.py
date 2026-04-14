class Empleado:
	def __init__(self):
		self.__salario = 300

	@property
	def salario(self):
		return self.__salario

	@salario.setter
	def salario(self, nuevo_salario):
		if nuevo_salario > 300:
			self.__salario = nuevo_salario



empleado = Empleado()
print("Salario inicial:", empleado.salario)

nuevo_salario = int(input("Ingresa el nuevo salario: "))
decision = input("Quieres cambiar el salario? (s/n): ").strip().lower()

if decision == "s":
	empleado.salario = nuevo_salario
	print("Salario actualizado:", empleado.salario)
else:
	print("No se cambio el salario. Sigue en:", empleado.salario)
