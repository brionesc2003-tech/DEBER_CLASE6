#Crear un programa que pida dos números y realice una división.
#El programa debe:
#controlar que no haya división para cero,
#mostrar el resultado si todo está correcto,
#mostrar un mensaje si ocurre un error.

numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))

if numero2 == 0:
    print("Error: No se puede dividir entre cero.")
else:
    resultado = numero1 / numero2
    print(f"El resultado de la división es: {resultado}")
    