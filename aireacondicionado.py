class AireAcondicionado:
    def __init__(self):
        
        self.temperatura = 24

    def bajar_temperatura(self, grados):
        
        temperatura_nueva = self.temperatura - grados

        
        if temperatura_nueva < 16:
            print(f"Error: No es posible bajar la temperatura a {temperatura_nueva}°C")
            print("La temperatura mínima permitida es 16°C")
        else:
            self.temperatura = temperatura_nueva
            print(f"Temperatura actualizada correctamente a {self.temperatura}°C")

    def obtener_temperatura(self):
        return self.temperatura


ac = AireAcondicionado()
print("Aire acondicionado inicializado en 24°C")
print(f"Temperatura actual: {ac.obtener_temperatura()}°C")

try:
    grados = float(input("¿Cuántos grados deseas bajar? "))
    if grados < 0:
        print("Por favor, ingresa un número positivo")
    else:
        ac.bajar_temperatura(grados)
except ValueError:
    print("Por favor, ingresa un número válido")
