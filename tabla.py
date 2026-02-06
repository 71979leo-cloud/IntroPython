'''



 Crear un programa que pida un número al usuario,
 una vez que el usuario ingrese el número se deberá imprimir la tabla 
 de multiplicar del 1 al 10.



'''

import os, math

os.system("cls")

print("------Tabla------")

numero=int(input ("Ingrese un numero: ",))

v=range (1, 11)
for i in range(1, 11):
 tabla = numero * i
 print("() * () = ()".format(numero,i,tabla))