"""
    
    1. Suma de dígitos 
a. Implementar una función recursiva suma_digitos(n) que devuelva la 
suma de los dígitos de un número entero positivo. 
○ Caso base: si el número tiene un solo dígito (n < 10), devolver n. 
○ Caso recursivo: sumar el último dígito (n % 10) con la suma de los 
dígitos del resto (n // 10). 
2. Potencia 
a. Implementar una función recursiva potencia(base, exp) que calcule 
base^exp sin usar el operador **. 
○ Caso base: cualquier número elevado a 0 vale 1. 
○ Caso recursivo: base^exp = base * base^(exp-1). 
3. Contar cifras 
a. Implementar una función recursiva contar_cifras(n) que devuelva 
cuántas cifras tiene un número. 
○ Caso base: si el número tiene un solo dígito (n < 10), devolver 1. 
○ Caso recursivo: devolver 1 + contar_cifras(n // 10). 
    
    """
    
    
def suma_digitos(n):
    
    if n < 10:
        return n
    elif n > 9:   
        return n % (10 * (len(str(n))-1))  + n // (10 * (len(str(n))-1))

print(suma_digitos(111))

def potencia(base, exp):
    if exp == 0:
        return 1
    elif base^exp = base * base^(exp-1)