import os
os.system("cls")
NUM1 =int(input("ingrese el primer numero: "))
NUM2 =int(input("ingrese el segundo numero: "))

suma= NUM1 + NUM2
print("la suma de {} con {} es {}".format(NUM1, NUM2, suma))

resta = NUM1 - NUM2
print("la resta de {} con {} es {}".format(NUM1, NUM2, resta))

multiplicacion = NUM1 * NUM2
print("la multiplicacion de {} con {} es {}".format(NUM1, NUM2, multiplicacion))

division= NUM1 / NUM2
print("la division de {} con {} es {}".format(NUM1, NUM2, division))

potencia= NUM1 ** NUM2
print("la potencia de {} con {} es {}".format(NUM1, NUM2, potencia))

print("operaciones basicas:\n1.- suma\n2.- resta\n3.- multiplicacion\n4.- division\n")

opcion=input("ingrese la opcion a realizar (1/2/3/4): ")

val1=3
val2=5

temp = val1>val2 #false
temp = val1<val2 #true
temp = val1>=val2 #false
temp = val1<=val2 #true
temp = val1!=val2 #true
temp = val1==val2 #false
print("El valor de la operacion es : ",temp)