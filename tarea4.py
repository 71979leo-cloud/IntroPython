import os
os.system("cls")
Calif=int(input("ingrese la primer calificacion: "))

if Calif >= 7:
    if Calif >= 9:
        print ("Excelente")
    else:
        print ("Aprobado")
else:
    print("Reprobado")