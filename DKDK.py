# Crea un diccionario llamado Cliente con nombre, edad y ciudad
cliente = {
    'Nombre': 'Diego Pacay',
    'Edad': 25,   
    'Ciudad': 'Chicacao'
}

# Imprimir cada valor con sintaxis correcta
print('Nombre:', cliente['Nombre'])
print('Edad:', cliente['Edad'])
print('Ciudad:', cliente['Ciudad'])

# Modificar el diccionario cliente
cliente['Ciudad'] = 'Suchitepéquez'
cliente['Edad'] = cliente['Edad'] + 1

# Imprimir cada valor nuevamente
print('\n--- Después de actualización ---')
print('Nombre:', cliente['Nombre'])
print('Edad:', cliente['Edad'])
print('Ciudad:', cliente['Ciudad'])
