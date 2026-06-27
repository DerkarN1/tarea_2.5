#Fecha:26/06/2026
#Autor:Bryan Adriano Nazareno Quinonez
#Tema: Escriba la función que recibe como parámetro 3 
# números reales(float)  y devuelve el promedio de estos números.

def calcular_promedio(num1: float, num2: float, num3: float) -> float:
    """
    Recibe tres números reales (float) y devuelve su promedio.
    """
    promedio = (num1 + num2 + num3) / 3
    return promedio


resultado = calcular_promedio(10.5, 8.0, 15.3)

print(f"El promedio es: {resultado}")