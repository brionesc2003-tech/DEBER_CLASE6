#Crear un programa que use with para:
#escribir un archivo,
#luego leer el mismo archivo,
#y mostrar su contenido.

with open('archivo.txt', 'w') as f:
    f.write("Hola, este es un archivo de prueba.\n")
    f.write("Estamos usando with para manejar archivos.\n")

with open('archivo.txt', 'r') as f:
    contenido = f.read()
    print(contenido)