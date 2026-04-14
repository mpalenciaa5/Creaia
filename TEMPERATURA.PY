class Termostato:
    def __init__(self, temperatura_inicial=20):
        self.__temperatura = temperatura_inicial
    
    @property
    def temperatura(self):
        return self.__temperatura
    
    @temperatura.setter
    def temperatura(self, nueva_temp):
        # Rango de supervivencia humana: -90°C a 60°C
        if nueva_temp < -90 or nueva_temp > 60:
            print(f"⚠ No se puede cambiar a {nueva_temp}°C. Rango válido: -90°C a 60°C")
        else:
            self.__temperatura = nueva_temp
            print(f"✓ Temperatura actualizada a {self.__temperatura}°C")


# Menú interactivo
termostato = Termostato()
print(f"Temperatura inicial: {termostato.temperatura}°C")

while True:
    print("\n¿Qué deseas hacer?")
    print("1. Consultar temperatura")
    print("2. Cambiar temperatura")
    print("3. Salir")
    
    opcion = input("\nIngresa tu opción (1-3): ").strip()
    
    if opcion == "1":
        print(f"Temperatura actual: {termostato.temperatura}°C")
    
    elif opcion == "2":
        nueva_temp = float(input("Ingresa la nueva temperatura (°C): "))
        termostato.temperatura = nueva_temp
    
    elif opcion == "3":
        print("¡Adiós!")
        break
    
    else:
        print("Opción inválida. Intenta nuevamente.")
