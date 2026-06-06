#Crear un programa que permita registrar estudiantes en un archivo de texto.
#Por cada estudiante se debe pedir:
#nombre
#edad
#ciudad
#El programa debe:
#1. validar que la edad sea numérica usando excepciones,
#2. formatear bien el registro,
#3. guardar cada estudiante en un archivo,
#4. al final leer el archivo y mostrar todos los registros guardados.


def registrar_estudiante():
    nombre = input('ingrese un nombre: ')
    edad = input('ingrese su edad: ')
    ciudad = input('ingrese la ciudad: ')
    try:
        edad = int(edad)
    except ValueError:
        print('Error: La edad debe ser un número entero.')
        return
    registro = f'Nombre: {nombre}, Edad: {edad}, Ciudad: {ciudad}\n'
    with open('estudiantes.txt', 'a', encoding='utf-8') as archivo:
        archivo.write(registro) 
    print('Estudiante registrado correctamente.')
    
while True:
    print('--- MENU DE REGISTRO ---')
    print('1. Registrar un nuevo estudiante')
    print('2. Salir')
    
    opcion = input('Seleccione una opción: ')
    
    if opcion == '1':
        registrar_estudiante()
    elif opcion == '2':
        print('¡Hasta luego!')
        break
    else:
        print('Opción no válida. Intente de nuevo.')