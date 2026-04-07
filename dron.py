class Drone:
    def __init__(self, nombre):
        self.nombre = nombre
        self.x = 0
        self.y = 0
        self.z = 0
        self.encendido = False
        print(f"Drone {self.nombre} creado en posición (0, 0, 0)")

    def encender(self):
        if not self.encendido:
            self.encendido = True
            print(f"{self.nombre} encendido.")
        else:
            print(f"{self.nombre} ya está encendido.")

    def apagar(self):
        if self.encendido:
            self.encendido = False
            print(f"{self.nombre} apagado.")
        else:
            print(f"{self.nombre} ya está apagado.")

    def despegar(self):
        if self.encendido and self.z == 0:
            self.z = 10
            print(f"{self.nombre} ha despegado a altura {self.z}.")
        elif not self.encendido:
            print(f"{self.nombre} debe estar encendido para despegar.")
        else:
            print(f"{self.nombre} ya está en el aire.")

    def aterrizar(self):
        if self.encendido and self.z > 0:
            self.z = 0
            print(f"{self.nombre} ha aterrizado.")
        elif not self.encendido:
            print(f"{self.nombre} debe estar encendido para aterrizar.")
        else:
            print(f"{self.nombre} ya está en tierra.")

    def mover(self, direccion, distancia):
        if not self.encendido or self.z == 0:
            print(f"{self.nombre} debe estar encendido y en el aire para moverse.")
            return
        if direccion == 'adelante':
            self.y += distancia
        elif direccion == 'atras':
            self.y -= distancia
        elif direccion == 'izquierda':
            self.x -= distancia
        elif direccion == 'derecha':
            self.x += distancia
        elif direccion == 'arriba':
            self.z += distancia
        elif direccion == 'abajo':
            self.z -= distancia
            if self.z < 0:
                self.z = 0
        print(f"{self.nombre} se movió {direccion} {distancia} unidades. Posición: ({self.x}, {self.y}, {self.z})")

    def posicion(self):
        print(f"Posición actual de {self.nombre}: ({self.x}, {self.y}, {self.z})")

    def patrullar(self, distancia=10):
        if not self.encendido or self.z == 0:
            print(f"{self.nombre} debe estar encendido y en el aire para patrullar.")
            return
        print(f"{self.nombre} iniciando patrulla...")
        self.mover('adelante', distancia)
        self.mover('derecha', distancia)
        self.mover('atras', distancia)
        self.mover('izquierda', distancia)
        print(f"{self.nombre} patrulla completada.")


class SkyWatch:
    def __init__(self):
        self.drones = {}
        print("Centro de Control SkyWatch inicializado.")

    def agregar_drone(self, nombre):
        if nombre not in self.drones:
            self.drones[nombre] = Drone(nombre)
            print(f"Drone {nombre} agregado al centro de control.")
        else:
            print(f"El drone {nombre} ya existe.")

    def controlar_drone(self, nombre, comando, *args):
        if nombre in self.drones:
            drone = self.drones[nombre]
            if comando == 'encender':
                drone.encender()
            elif comando == 'apagar':
                drone.apagar()
            elif comando == 'despegar':
                drone.despegar()
            elif comando == 'aterrizar':
                drone.aterrizar()
            elif comando == 'mover':
                if len(args) == 2:
                    try:
                        distancia = int(args[1])
                        drone.mover(args[0], distancia)
                    except ValueError:
                        print("Distancia debe ser un número entero.")
                else:
                    print("Comando mover requiere dirección y distancia.")
            elif comando == 'posicion':
                drone.posicion()
            elif comando == 'patrullar':
                distancia = int(args[0]) if args else 10
                drone.patrullar(distancia)
            else:
                print(f"Comando {comando} no reconocido.")
        else:
            print(f"Drone {nombre} no encontrado.")

    def listar_drones(self):
        if self.drones:
            print("Drones en el centro de control:")
            for nombre in self.drones:
                print(f"- {nombre}")
        else:
            print("No hay drones en el centro de control.")


if __name__ == "__main__":
    skywatch = SkyWatch()
    while True:
        print("\n--- Centro de Control SkyWatch ---")
        print("1. Agregar dron")
        print("2. Controlar dron")
        print("3. Listar drones")
        print("4. Salir")
        opcion = input("Elige una opción: ")
        
        if opcion == "1":
            nombre = input("Nombre del dron: ")
            skywatch.agregar_drone(nombre)
        elif opcion == "2":
            if not skywatch.drones:
                print("No hay drones para controlar.")
                continue
            nombre = input("Nombre del dron: ")
            if nombre not in skywatch.drones:
                print(f"Drone {nombre} no encontrado.")
                continue
            print("Comandos: encender, apagar, despegar, aterrizar, mover <direccion> <distancia>, posicion, patrullar <distancia>")
            comando_input = input("Comando: ").split()
            comando = comando_input[0]
            args = comando_input[1:] if len(comando_input) > 1 else []
            skywatch.controlar_drone(nombre, comando, *args)
        elif opcion == "3":
            skywatch.listar_drones()
        elif opcion == "4":
            print("Saliendo del centro de control.")
            break
        else:
            print("Opción no válida.")
