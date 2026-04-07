class TarjetaVIP:
    
   
    def mostrar_puntos(self):
        print(f"Sus puntos acumulados son: {self.puntos}")

    
    def sumar_puntos(self):
        self.puntos += 50
        print("Se han sumado 50 puntos por su compra")


tarjeta_miguel = TarjetaVIP()


tarjeta_miguel.puntos = 100

tarjeta_miguel.mostrar_puntos()  
tarjeta_miguel.sumar_puntos()    
tarjeta_miguel.mostrar_puntos()  