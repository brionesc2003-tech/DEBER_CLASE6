#Crear un programa que:
#abra un archivo de texto en modo escritura,
#escriba al menos dos líneas,
#cierre el archivo correctamente.


with open('archivo.txt', 'w', encoding='utf-8') as archivo:
    
    archivo.write('Esta es la primera línea de texto.')
    archivo.write('Esta es la segunda línea de texto, ¡objetivo cumplido!')

print('El archivo se ha creado, escrito y cerrado correctamente.')