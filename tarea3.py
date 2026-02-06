import math,os

os.system ("cls")


print("Figuras: \n1.- Triangulo\n2.- cuadrado\n3.- Circulo\n4.- Pentagono\n Salir")
f = int(input("Ingrese el numero correspondiente: "))
if f==1:
    b = int(input("Ingrese base del triangulo: "))
    h = int(input("Ingrese altura del triangulo: "))
    a = (b*h)/2
    print("El area es: ", a)
elif f==2:
    b = int(input("Ingrese base del cuadrado: "))
    h = int(input("Ingrese altura del cuadrado: "))
    a = (b*h)
    print("El area es: ", a)
elif f==3:
    b = int(input("Ingrese radio del circulo: "))
    a = (3.1416*b**2)
elif f==4:
    b = int(input("Ingrese perimetro del pentagono: "))
    h = int(input("Ingrese apotema del pentagono: "))
    a = (b*h)/2
else:
    print("Numero incorrecto")