"""
1. Implementar una función recursiva saludar(n) que imprima "Hola" n veces. 
○ Caso base: cuando n == 0. 
○ Caso recursivo: imprimir y volver a llamar con n-1. 
2. Probar con distintos valores de n. 
3. Comparar con una solución iterativa usando un for.
"""

def saludar(n):

    if n == 0:
        return 0

    else:
        for n in range(1, n):
            print("Hola")


def saludarRecursiva(n):
    
    if n == 0:
        return 0
    elif n == 1:
        print("Hola")
    elif n >= 2:
        print("Hola")
        saludarRecursiva(n-1)
         
print(saludar(8))