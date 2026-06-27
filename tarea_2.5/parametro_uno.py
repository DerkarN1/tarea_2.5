#Fecha:26/06/2026
#Autor:Bryan Adriano Nazareno Quinonez
#Tema:Escriba la función que recibe como parámetro 1 entero y devuelve el cubo del mismo.

def calcular_cubo(numero: int) -> int:
    """
    Recibe un número entero y devuelve su cubo.
    """
    return numero ** 3

resultado = calcular_cubo(4)
print(f"El cubo de 4 es: {resultado}") 