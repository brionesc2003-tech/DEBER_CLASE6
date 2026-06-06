#Crear un programa que pida la edad del usuario.
#El programa debe:
#intentar convertir la entrada a número entero,
#mostrar la edad si la entrada es válida,
#mostrar un mensaje de error si el usuario escribe letras u otro valor no válido.


def pedir_edad():
    entrada = input("Por favor, ingrese su edad: ")
    
    try:
        edad = int(entrada)
        
        print(f"Entrada válida. Tu edad es: {edad} años.")
        
    except ValueError:
        print("Error: El valor ingresado no es válido. Debe introducir un número entero.")

pedir_edad()