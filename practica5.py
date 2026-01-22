suma_total = 0

while True:
    
    numero = int(input("Ingresa un numero (0 para terminar): "))
    
    
    if numero == 0:
        break
    

    suma_total += numero


print(f"La suma total de los numeros ingresados es: {suma_total}")