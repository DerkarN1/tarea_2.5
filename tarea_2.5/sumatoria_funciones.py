#Fecha:26/06/2026
#Autor:Bryan Adriano Nazareno Quinonez
#Tema:  Escriba la función que recibe como parámetro 3 números reales y 
# devuelve el promedio de estos números, y  la sumatoria de los mismos.


def calcular_promedio_y_suma(num1: float, num2: float, num3: float) -> tuple:
    """
    Recibe tres números reales (float) y devuelve 
    el promedio y la sumatoria de los mismos.
    """
    sumatoria = num1 + num2 + num3
    promedio = sumatoria / 3
    
    return promedio, sumatoria

prom, suma = calcular_promedio_y_suma(12.5, 14.0, 18.5)

print(f"La sumatoria es: {suma}")
print(f"El promedio es: {prom}")


