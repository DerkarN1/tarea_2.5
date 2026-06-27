#Fecha:26/06/2026
#Autor:Bryan Adriano Nazareno Quinonez
#Tema:Diseñe la función que determina la cantidad de cifras que tiene un número entero - este entero pasa como parámetro. Por ejemplo:
#si el número es 12 tiene 2 cifras
#si el número es 157 tiene 3 cifras
#si el número es 999 tiene 3 cifras
#si el número es 15000 tiene 5 cifras. 
#si el número es -145 tiene 3 cifras
#Debe usar un bucle while. 

def contar_cifras(numero: int) -> int:
    """
    Determina la cantidad de cifras de un número entero
    utilizando un bucle while.
    """
   
    numero = abs(numero)
    
   
    if numero == 0:
        return 1
        
    contador_cifras = 0

    while numero > 0:
        numero = numero // 10  
        contador_cifras += 1  
    return contador_cifras

print(f"Cifras de 12: {contar_cifras(12)}")   