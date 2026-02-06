import os
os.system("cls")
NUM1 =int(input("ingrese el primer numero: "))
NUM2 =int(input("ingrese el segundo numero: "))

print("1.- +")
print("2.- -")
print("3.- *")
print("4.- /")
op =int(input("Ingrese la opcion: "))

if op==1:
    s=(NUM1+NUM2)
    print("La suma de los dos numeros es: ",s)
elif op == 2:
    r=(NUM1-NUM2)
    print("La resta de los dos numeros es: ",r)
elif op == 3:
    m=(NUM1*NUM2)
    print("La multiplicacion de los dos numeros es: ",m)
elif op == 4:
    d=(NUM1/NUM2)
    print("La division de los dos numeros es: ",d)
else:
    (op!=1 or op!=2 or op!=3 or op!=4)
    print("Opcion invalida")