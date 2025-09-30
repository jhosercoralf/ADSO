tamaño=int(input("Digite el valor maximo "))
sum=1.0
if tamaño <=0:
    print("no puedeser 0")
else:
    for i in range(tamaño):
        if i >1:
            sum=sum+1/i    
print("el valor es", sum)