cont=0
numero=[0,1,2]
numeroComparar=[0,1,2]
numeromyor=1
while cont < 3:
    numero [cont]=int (input("Digite numero "))
    cont=cont+1
numeroComparar=numero
for i in range(0,3):  
    for b in range(0,3):  
        if numero[i]>numeroComparar[b] and numero[i]>numeromyor:
            numeromyor=numero[i]   
print("El numero mayor es ",numeromyor)