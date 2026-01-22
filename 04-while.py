'''
Docstring for 04-while.py
while es una estructura de control que permite ejecutar un bloque de
 mientras en una condicion sea verdadera




'''
a=1

while a<=10:
    print("El valor de a es: {} ".format(a))
    a+=1 #a=a+1





suma_total = 0

while True:
    
    numero = int(input("Ingresa un numero (0 para terminar): "))
    
    
    if numero == 0:
        break
    

    suma_total += numero


print(f"La suma total de los numeros ingresados es: {suma_total}")