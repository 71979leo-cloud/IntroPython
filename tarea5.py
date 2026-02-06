import os
os.system("cls")

suma=0
cont=1

while cont <= 5:
    cal= int(input("Ingrese la calificacion {}: ".format(cont)))
    suma= suma+cal
    cont=cont+1


prom= suma/5
print("El promedio de las calificaciones es {}".format(prom))