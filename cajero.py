class Cajero:
    
    def __init__(self, nombre: str, id_empleado: str):
       
        self.nombre = nombre
        self.id_empleado = id_empleado
        self.dinero_en_caja = 100

    def cobrar_articulo(self, precio: float) -> None:
        
        if precio > 0:
            self.dinero_en_caja += precio
        else:
            print(f" Error: El precio Q{precio} no es válido.")

    def mostrar_dinero_en_caja(self) -> None:
    
        repeat = "═" * 35
        print(repeat)
        print(f" ID: {self.id_empleado} | RESPONSABLE: {self.nombre.upper()}")
        print(repeat)
        print(f" TOTAL EN CAJA:    Q{self.dinero_en_caja:>10.2f}")
        print(repeat + "\n")




cajero_principal = Cajero("Miguel palencia", "EMP-001")
cajero_secundario = Cajero("jahir", "EMP-002")


cajero_principal.cobrar_articulo(150.50)
cajero_principal.cobrar_articulo(45.00)

cajero_secundario.cobrar_articulo(89.99)

cajero_principal.mostrar_dinero_en_caja()
cajero_secundario.mostrar_dinero_en_caja()