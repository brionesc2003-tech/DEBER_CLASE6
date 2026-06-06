#Crear un programa que:
#abra un archivo de texto en modo lectura,
#lea su contenido,
#lo muestre en pantalla,
#cierre el archivo.


with open('archivo.txt', "r", encoding='utf-8') as archivo:
    
    contenido = archivo.read()
    

print('--- Contenido del archivo ---')
print(contenido)
print('----------------------------')