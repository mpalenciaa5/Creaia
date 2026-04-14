class RegistroAcademico:
    def __init__(self, nombre_alumno, nota_inicial):
        self.nombre = nombre_alumno
        self.__nota = nota_inicial
        self.cuenta_activa = True

    def get_nota(self):
        return self.__nota

    def bloquear_cuenta(self):
        self.cuenta_activa = False

    def set_nota(self, nueva_nota):
        if not self.cuenta_activa:
            return -2
        if 0 <= nueva_nota <= 100:
            self.__nota = nueva_nota
            return 1
        else:
            return -1


def main():
    alumno = RegistroAcademico("Laura", 85)
    intentos_permitidos = 3

    while intentos_permitidos > 0:
        nueva_nota = int(input("Ingrese la nueva nota para Laura: "))

        resultado = alumno.set_nota(nueva_nota)

        if resultado == 1:
            print(f"Éxito para {alumno.nombre}. Nota actual: {alumno.get_nota()}")
            break

        intentos_permitidos -= 1
        print(f"Dato inválido. Intentos restantes: {intentos_permitidos}")

    if intentos_permitidos == 0:
        alumno.bloquear_cuenta()
        print("Cuenta bloqueada.")

main()
    