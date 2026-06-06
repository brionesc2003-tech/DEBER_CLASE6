#Crear un programa que guarde en variables:
#nombre
#edad
#ciudad
#Después mostrar un mensaje usando format() con este estilo:
#Hola Ana, tienes 20 años y vives en Quito.

def main():
    nombre = 'Ana'
    edad = 20
    ciudad = 'Quito'

    mensaje = 'Hola {a}, tienes {b} años y vives en {c}.'.format(a=nombre, b=edad, c= ciudad)
    print(mensaje)