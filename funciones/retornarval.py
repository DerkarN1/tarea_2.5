#fech
#autor
#Tema: 

def cuadrado(num):
  total = num * num #tambien: num**2
  return total

#def cuadrado(num):
  return  num * num #tambien: num**2

def saludos(nombre):
  cad = f""" Hola {nombre}, bienvenido a la PUCESE
    sede ESMERALDAS  """


def area_circulop(radio):
  area = 3.1416 * radio**2
  return area

#llamamos a la funcion
x = cuadrado(10)
x = x + 10
print(f"El cuadrado de 10 + 10 es {x}") 
print("El cuadrado de 11 es ",cuadrado(11))
print("El cuadrado de 9 es ",cuadrado(9))

print(saludos("Ana Zambrano"))
print(saludos("Carlos Arevalo"))
print(saludos("Juan Perez"))

res = area_circulop(10)
print(f"El area del circulo de radio 10 es {res}")
print(f"El area del circulo de radio 5 es {area_circulop(5)}")

#es correcta esta llamda? si es correcta cual seria el resultado 
# El resultado es 81 
total = cuadrado(cuadrado(3))
print(total)
#es corecta esra llamada? si es correcta cual es el resultado ?
#R: 31416.0 
total = area_circulop(cuadrado(10))
print(total)

#es corecta esra llamada? si es correcta cual es el resultado ?
#R:530.93
total = area_circulop(45/9 + 8)
print(total)
#es corecta esra llamada? si es correcta cual es el resultado ?
#R:
total= cuadrado(cuadrado(cuadrado(2)))
print(total)

