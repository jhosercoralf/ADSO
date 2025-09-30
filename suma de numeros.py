valor=int(input("Digite el numero a evaluar "))
divisores=[]
suma=0
if valor <=0:
    print("El valor debe ser mayor a 0")
else:
    for i  in range(valor):
          if i>0:
            dato=valor%i
            if dato==0:
                divisores.append(i)
    for b in range(len(divisores)):
         suma+=divisores[b]
if suma == valor:
     print("El numero es un numero perfecto")
     for l in range(len(divisores)):
          if l < len(divisores)-1:
            print(divisores[l],"+",end=" ")
          elif l < len(divisores):
            print(divisores[l],end=" ")
     print("= ",suma)
else:
     print("El numero no  es un numero perfecto")