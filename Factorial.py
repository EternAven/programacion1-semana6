"""
    
    1. Implementar la función recursiva factorial(n) según la definición matemática: 
○ 0! = 1 
○ n! = n * (n-1)! si n > 0. 
2. Mostrar con print cómo se van resolviendo las llamadas (ejemplo: 
factorial(3)). 
3. Implementar también la versión iterativa y comparar resultados. 
    
    """
    
def factorial(n):
    
    if n == 0:
        return 1
    elif n > 0:
        fact = 0
        fact = n * (factorial(n-1))
        return fact
        


def factorialRecursivo(n):
    if n == 0:
        return 0
    elif n > 0:
        fact = 1
        for n in range(n, 1):
            fact = fact + (n * factorialRecursivo(n-1))
            return fact

print(factorialRecursivo(1))