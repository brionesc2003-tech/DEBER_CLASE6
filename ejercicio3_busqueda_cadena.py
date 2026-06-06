#Crear una variable con una frase.
#Luego el programa debe:
#mostrar la posición donde aparece una palabra usando find() ,
#mostrar cuántas veces aparece una letra usando count() ,
#indicar si la frase empieza con una palabra usando startswith() ,
#indicar si termina con una palabra usando endswith() .

variable = "Python es un lenguaje de programación muy popular."
palabra = "lenguaje"
letra = "o"
posicion = variable.find(palabra)
cantidad_letra = variable.count(letra)
empieza_con = variable.startswith("Python")
termina_con = variable.endswith("popular.")

print(f'La palabra "{palabra}" aparece en la posición: {posicion}')
print(f'La letra "{letra}" aparece {cantidad_letra} veces en la frase)')
print(f'La frase empieza con "Python": {empieza_con}')
print(f'La frase termina con "popular.": {termina_con}')

