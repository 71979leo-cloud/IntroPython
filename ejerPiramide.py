'''
"Piramide.py" Realizar un programa que le pida al usuario
un numero, el programa debera imprimir la piramide de asteriscos
segun el numero capturado

'''

num = int(input("Ingresa un número: "))

for i in range(1, num + 1):
    print("*" * i)