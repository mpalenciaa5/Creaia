class Mascota:
    
    def __init__(self, nombre):
        self.nombre = nombre
        self.energia = 100
        print(f"¡Ha nacido {self.nombre}! Energía inicial: {self.energia}")

    
    def alimentar(self):
        if self.energia >= 100:
            print(f"{self.nombre} ya está lleno. Energía: {self.energia}")
        else:
            self.energia += 20
            if self.energia > 100: 
                self.energia = 100
            print(f"Le diste de comer a {self.nombre}. Energía actual: {self.energia}")

   
    def jugar(self):
        if self.energia >= 30:
            self.energia -= 30
            print(f"Jugaste con {self.nombre}. ¡Se divirtió mucho! Energía restante: {self.energia}")
        else:
            print(f"{self.nombre} está muy cansado para jugar. Energía actual: {self.energia}")




nombre_usuario = input("¿Qué nombre le pondrás a tu mascota?: ")
mi_mascota = Mascota(nombre_usuario)


while mi_mascota.energia > 0:
    print("\n--- MENÚ DE ACCIONES ---")
    print("1. Alimentar")
    print("2. Jugar")
    print("3. Salir")
    
    
    opcion = input("Elige una opción: ")

    
    if opcion == "1":
        mi_mascota.alimentar()
    elif opcion == "2":
        mi_mascota.jugar()
    elif opcion == "3":
        print("¡Adiós! Gracias por cuidar a tu mascota.")
        break
    else:
        print("Opción no válida, intenta de nuevo.")

    
    if mi_mascota.energia <= 0:
        print(f"\n{mi_mascota.nombre} se ha quedado sin energía y se fue a dormir profundamente.")