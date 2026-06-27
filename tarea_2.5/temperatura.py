#Fecha:26/06/2026
#Autor:Bryan Adriano Nazareno Quinonez
#Tema:La temperatura en Celsius (°C) se puede convertir a Fahrenheit (°F) con esta fórmula: °F = (°C x 9/5) + 32. 
# Escribe una función que permita convertir la temperatura Celsius en Fahrenheit.

def celsius_a_fahrenheit(celsius: float) -> float:
    """
    Recibe una temperatura en grados Celsius y la convierte a Fahrenheit.
    """
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit

print(celsius_a_fahrenheit(0))