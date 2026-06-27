



#Incrementa el valor de x en 1, pero dentro de la funcion
#en el paso de parametros por valor se pasa una copia de la variable.
#cualquier cambio que la funsion haga sobre la variable, no se ve 
#reflejado en la variable original
def incremetar(x):
  x +=1 # es lo mismo : x= x+ 1
  print("el valor de x dentro de la funsion es ", x)

#llamada a la funcion 
x = 5
incremetar (x)
print("el valor iniciao de x es ",x)
#imprimir 5 o 6 ?
print("El valor de x fuera de la funsion es:",x)
