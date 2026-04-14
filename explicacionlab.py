"""
EXPLICACION DEL LABORATORIO (PASO A PASO)

1. Objetivo general del programa.
	- Leer presiones de calderas desde registros.txt.
	- Detectar cuales superan el limite de seguridad.
	- Generar un reporte en alertas.txt con las calderas criticas.

2. Clase principal: SensorPresion.
	- Representa una lectura individual de una caldera/sensor.
	- Cada objeto guarda nombre y presion.

3. Atributos de clase (compartidos por todos los objetos).
	- total_lecturas = 0
	  Cuenta cuantas lecturas/objetos se han creado en total.
	- LIMITE_PELIGRO = 200
	  Es el umbral global para definir estado de peligro.

4. Constructor (__init__).
	- Recibe dos datos: nombre y presion.
	- Guarda nombre en self.nombre (atributo publico).
	- Inicializa self.__presion = 0 (atributo privado).
	- Llama a set_presion(presion) para validar la entrada.
	- Incrementa SensorPresion.total_lecturas en +1.

5. Encapsulamiento y seguridad del dato.
	- get_presion(): retorna el valor privado __presion.
	- set_presion(nuevo_valor): controla que la presion sea valida.
	- Si nuevo_valor < 0, lanza ValueError.
	- Si el valor es valido, lo asigna a self.__presion.

6. Funcion leer_registros(nombre_archivo).
	- Crea una lista vacia llamada sensores.
	- Abre registros.txt en modo lectura con UTF-8.
	- Usa while True para leer el archivo por bloques de 2 lineas.

7. Formato esperado en registros.txt.
	- Linea 1: nombre de caldera.
	- Linea 2: presion (numero entero).
	- Se repite el patron hasta terminar archivo.
	- Ejemplo:
	  Caldera Norte
	  185
	  Caldera Sur
	  236

8. Condiciones de corte durante la lectura.
	- Si nombre viene vacio, se hace break (fin de datos).
	- Si valor_texto viene vacio, tambien se hace break.
	- Esto evita crear registros incompletos.

9. Conversion y creacion de objetos.
	- Convierte valor_texto a entero con int(valor_texto).
	- Crea sensor = SensorPresion(nombre, presion).
	- Agrega el objeto a la lista sensores.
	- Al final retorna la lista completa.

10. Funcion generar_alertas(sensores, nombre_archivo_salida).
	- Crea lista vacia sensores_en_peligro.
	- Imprime encabezados de monitoreo en consola.
	- Recorre cada objeto sensor para evaluar su estado.

11. Regla de clasificacion de riesgo.
	- Si sensor.get_presion() > LIMITE_PELIGRO:
	  estado = "¡PELIGRO!" y guarda el nombre en la lista critica.
	- En caso contrario:
	  estado = "Seguro".
	- Siempre imprime: Analizando: nombre | Estado: estado.

12. Escritura de alertas.txt.
	- Abre el archivo de salida en modo escritura.
	- Escribe titulo y linea separadora del reporte.
	- Recorre sensores_en_peligro con enumerate(start=1).
	- Guarda cada caldera critica numerada (1, 2, 3...).

13. Mensajes finales del proceso.
	- Imprime confirmacion de auditoria al generar alertas.txt.
	- Imprime resumen con SensorPresion.total_lecturas.
	- Muestra separador final para cerrar la salida.

14. Flujo principal en main().
	- Primero llama leer_registros("registros.txt").
	- Luego llama generar_alertas(sensores, "alertas.txt").
	- Si el archivo no existe: captura FileNotFoundError.
	- Si hay dato invalido (ejemplo, negativo o no numerico): captura ValueError.

15. Punto de entrada.
	- if __name__ == "__main__":
	  Ejecuta main() solo cuando se corre este script directamente.

16. Resultado esperado al ejecutar.
	- Consola: muestra estado de cada caldera (Seguro o ¡PELIGRO!).
	- Archivo de salida: contiene solo las calderas en peligro.
	- Resumen: total de lecturas procesadas durante la corrida.
"""

