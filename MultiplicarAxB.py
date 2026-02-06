''' 
"MultiplicarAxB" cear un programa que me permita
realizar la multiplicacion de a por b sin usar
multipiplicaciones, utilizando while y pidiendo dos numeros 
    
'''

n1= int(input("Ingrese el primer numero: "))
n2= int(input("Ingresa el segundo numero: "))
i=0
Result=0

while i < n2:
    Result=Result+n1
    i+=1
    print("+",Result, end=" ,")

print("el resultado de {} y {} es".format(n1,n2),Result)

'''
end="\n" -> comportamiento normal (nueva línea)

end="" -> sin salto de línea

end=" " -> mismo renglón con espacio

end=" | " -> separador personalizado'''