'''
docstring for if else
La sentencia if else es una estructura de control que permite
ejecutar diferentes bloques de codigo en funcion de una condicion.
'''

num1=3
num2=5

if num1>num2:
    print("El numero {} es mayor que el numero {}".format(num1,num2))
    #El else es para cuando es falso
else:
    print("El numero {} es menor que el numero {}".format(num1,num2))

#Ejercicio edades

Edad_1 =int(input("Ingrese la primera edad: "))
Edad_2 =int(input("Ingrese la segunda edad: "))

if Edad_1 > Edad_2:
    print("La primera persona es mayor")
elif Edad_2 > Edad_1:
    print("la segunda persona es mayor")
else:
    print("Las dos personas tienen la misma edad")