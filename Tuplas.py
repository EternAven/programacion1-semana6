Tupla = (1, 2, 3, 4, 5)
sumaTotal = 0
print(Tupla[0]) #imprimir el primer valor
print(Tupla[4]) #imprimir el último valor

Notas = [8, 6, 9, 7]

tuplaNotas = tuple(Notas)

for i in tuplaNotas:
    num = i
    sumaTotal = sumaTotal + num
    print (f"""El promedio de la tupla es : """, {float(sumaTotal/len(tuplaNotas))})

"""
Colores = (Rojo, Verde, Azul)

colorR = Colores[0]
colorV = Colores[1]
colorA = Colores[2]
"""