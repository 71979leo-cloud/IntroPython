''' 
Una lista es una estructura de datos que permite almacenar varios
valores en una sola variable.
Las listas pueden contener datos del mismo o de distinto tipo
 y son mutables(se pueden modificar).


 '''

lista2= []
numeros=[1,2,3,4,5]
print (numeros)
nombres = ["ana", "luis", "carlos"]
print (nombres)
mezcla = [10, "hola", 3.5, True]
print (mezcla)
print(nombres [1])
print("--------------------------------------------------")
print(type(mezcla))
#imprimir elementos de la lista
print(nombres)
nombres[1]="pedro"
print(nombres)
nombres.append("juan")
print(nombres)
print(lista2)
lista2.append(1)
lista2.append(15)
lista2.append(7)
print(lista2)