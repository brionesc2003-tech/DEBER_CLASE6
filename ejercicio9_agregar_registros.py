#Crear un programa que:
#pida al usuario un nombre de producto,
#abra un archivo en modo agregar,
#guarde el producto en una nueva línea.
#Repite el proceso al menos 3 veces.

for i in range(3):
    producto = input("Ingrese el nombre del producto: ")
    
    with open('mini_proyecto.txt', 'a', encoding='utf-8') as archivo:
        archivo.write(producto + '\n')
print("Los productos se han guardado correctamente en 'mini_proyecto.txt'.")

