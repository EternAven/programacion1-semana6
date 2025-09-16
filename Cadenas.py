palabra = input("Ingresa una palabra: ")

print(palabra.upper())
print(palabra.lower())
print(palabra.capitalize())

frase = input("Ingresa una frase con palabras esparados por espacios: ")

print("palabras que contiene la frase: ") #usar len y split 

#split transforma una frase en una lista de palabras
#por defecto el split toma como delimitador por defecto el espacio " "
#le podemos pasar parámetros(separador y maxsplit)
#separador puede ser un caracter vacio, un cardinal, una coma, y max split es la máxima cantidad de elementos que va a separar
#si no le pasamos ningún parámetro usa automáticamente el caracter vacío
#podríamos pasarle la separación para hacerla según un caracter en específico

print(1 + frase.count(" "))

vocales = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]

palabra.replace(palabra, "*")
    
for i in vocales:
    print(palabra.replace(str(palabra.find(i)), "*"))
    
    
""" 
def reemplazar_vocales(palabra, reemplazo="*")
vocales = "aeiouAEIOUáéíóúÁÉÍÓÚ"
nueva = ""

for letra in palabra:
    if letra in vocales:
        nueva += reemplazo
    else:
        nueva += letra
return nueva
"""       