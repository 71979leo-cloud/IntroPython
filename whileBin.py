import os
os.system ("cls")
#Realizar un programa que pida al usuario un numero comprendido entre el 1 y 100

i = int(input("Ingrese un numero entre el 1 y 100: "))

while i < 1 or i > 100:
    print("Numero fuera de rango")
    i = int(input("Ingrese el numero correcto: "))

binario = ""

while i > 0:
    residuo = i % 2
    binario = str(residuo) + binario
    i = i // 2

print("El numero en binario es:", binario)