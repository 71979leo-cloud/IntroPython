import os
os.system("cls")
s= int(input("Ingrese sueldo: "))
if s > 0 and s < 1000:
    print("Su sueldo esta libre de impuesto")
elif s >= 1000 and s <= 2000:
    imp = s*1.10
    print("Su sueldo es: ", imp)
elif s > 2000:
    imp = s*1.20
    print("Su sueldo es: ", imp)
else:
    print("Sueldo invalido")