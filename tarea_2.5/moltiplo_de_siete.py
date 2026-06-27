#Fecha:26/06/2026
#Autor:Bryan Adriano Nazareno Quinonez
#Tema:Escriba la función que determina si un número pasado como parámetro es múltiplo de 7

def es_multiplo_de_7(numero: int) -> bool:
    """
    Determina si un número es múltiplo de 7.
    Devuelve True si lo es, o False en caso contrario.
    """
    if numero % 7 == 0:
        return True
    else:
        return False


print(es_multiplo_de_7(14))  
