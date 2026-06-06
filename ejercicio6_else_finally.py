#Crear un programa que pida un número entero.
#El programa debe:
#usar try para intentar convertirlo,
#usar except si hay error,
#usar else para mostrar el número si todo sale bien,
#usar finally para mostrar un mensaje final como:
#Proceso terminado .
def capturar_numero():
    entrada = input("Por favor, ingrese un número entero: ")
    
    try:
        numero = int(entrada)
        
    except ValueError:
        print("Error: Lo que ingresaste no es un número entero válido.")
        
    else:
        print(f"¡Excelente! El número que ingresaste es: {numero}")
        
    finally:
        print("Proceso terminado.")

capturar_numero()