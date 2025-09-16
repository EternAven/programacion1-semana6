lista = []

for i in range (5):
    num = input("Ingrese 5 números: ")
    lista.append(num)
    
print(lista)    
    
maximo = max(lista)
minimo = min(lista)
print(maximo)
print(minimo)
    

   
    
#con append lo que hacemos en insertarlo al final, pero con insert podemos elegir donde queremos colocar el elemento, por ejemplo:
#tengo la lista animales inserte en la posición uno perro 
# animales.insert(1, "perro")
#con el método remove tengo que tener cuidado de no pasarle un índice mayor al largo de la lista
#al pasarle un número muy grande con insert lo agrega al final si no hay indices
#el método pop elimina una posición especificada y si no le paasmos ningú parametro va a eliminar el ultimo elenmento
#remove("banana") quita banana de la lista
#append("uva") agrega uva la final de la lista

lista[::-1]#escribir una palabra o lista al revés sin usar la función reverse
