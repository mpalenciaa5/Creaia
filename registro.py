limite_peligro = 200
sensores_procesados = 0
calderas_en_peligro = []

with open('registros.txt', 'r', encoding='utf-8') as archivo:
    while True:
        nombre = archivo.readline().strip()

        if not nombre:
            break

        valor_texto = archivo.readline().strip()

        if not valor_texto:
            break

        presion = int(valor_texto)
        sensores_procesados += 1

        if presion > limite_peligro:
            calderas_en_peligro.append(nombre)

with open('alertas.txt', 'w', encoding='utf-8') as archivo_salida:
    archivo_salida.write('REPORTE DE INCIDENCIAS - CALDERAS CRITICAS\n')
    archivo_salida.write('-----------------------------------------\n')

    for indice, nombre in enumerate(calderas_en_peligro, start=1):
        archivo_salida.write(f'{indice}. {nombre}\n')

print('[AUDITORIA] Se genero el archivo alertas.txt')
print(f'[RESUMEN] Total de sensores procesados: {sensores_procesados}')

