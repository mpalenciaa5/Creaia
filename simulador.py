class CajaRegistradora:

    
    def cobrar_producto(self):
        
        precio = float(input("Ingrese el precio del producto: "))
        
        
        self.dinero_accumulado += precio
        
        
        print(f"Cobro exitoso. Llevamos acumulado: {self.dinero_accumulado}")

   
    def imprimir_cierre_turno(self):
        print("--- REPORTE DE CIERRE ---")
        print(f"Cajero encargado: {self.cajero_asignado}")
        print(f"Total recaudado en el día: {self.dinero_accumulado}")
        print("-------------------------")


if __name__ == "__main__":
    
    caja_express = CajaRegistradora()

    
    caja_express.cajero_asignado = "Miguel"  
    caja_express.dinero_accumulado = 0

    
    caja_express.cobrar_producto()
    caja_express.cobrar_producto()

    
    caja_express.imprimir_cierre_turno()