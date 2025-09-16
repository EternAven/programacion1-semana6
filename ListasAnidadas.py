filas = []
columnas = []
for i in range (2):
    num = input("Ingrese números columna 1: ")
    filas.append(num)
    
    
for j in range (2):
    num2 = input("Ingrese 1 número de la columna 2: ")
    columnas.append(filas)
    filas.append(num2)
    
    
    #mostrar en forma de tabla
for i in columnas:
    print(i)
    
#UNA LISTA NIDAD DES UNA LISTA DE LISTAS (CADA ELEMENTODE LA LISTA ES OTRA LISTA) uan matriz
#