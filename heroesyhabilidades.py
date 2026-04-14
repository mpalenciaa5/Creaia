class PersonajeBase:

    def caminar(self):
        print("El personaje está avanzando por el mapa.")

    def descansar(self):
        print("El personaje está recuperando energía.")

class Mago(PersonajeBase):

    def lanzar_hechizo(self):
        print("¡El Mago lanza una bola de fuego!")

class Guerrero(PersonajeBase):

    def bloquear_ataque(self):
        print("¡El Guerrero levanta su escudo de metal!")

mi_mago = Mago()
mi_guerrero = Guerrero()

print("--- Acciones del Mago ---")
mi_mago.caminar()
mi_mago.lanzar_hechizo()

print("\n--- Acciones del Guerrero ---")
mi_guerrero.descansar()
mi_guerrero.bloquear_ataque()

print("\n--- Prueba de error ---")
try:
    mi_guerrero.lanzar_hechizo()
except AttributeError:
    print("Error: El guerrero no puede lanzar hechizos. No está en su ADN.")