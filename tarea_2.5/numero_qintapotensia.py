#Fecha:26/06/2026
#Autor:Bryan Adriano Nazareno Quinonez
#Tema: Una función recibe 2 enteros como parámetros, 
#el primero es el número base, mientras que el segundo indica el exponente al que se va elevar el número base. Por ejemplo,
#si el primer número es 2 y el segundo número es 5, el proceso a realizar sería 2 x 2 x 2 x 2 x 2 = 32 (en otras palabras 2 elevado a la quinta potencia).

def calcular_potencia(base: int, exponente: int) -> int:
    """
    Recibe una base y un exponente enteros,
    y devuelve el resultado de elevar la base al exponente.
    """
    return base ** exponente

resultado = calcular_potencia(2, 5)
print(f"El resultado de 2 elevado a la 5 es: {resultado}")  