numero =int(input("Digite un numero "))
if numero %2==0:
    print("el numero es par")
    if numero % 5==0:
        print("Es Mupltiplo de 5",numero)
    else:
       print("No es multiplo de 5")
else :
    print("el numero es impar")
    if numero % 3==0:
     print("Es Mupltiplo de 3")
    else:
       print("No es multipllo de 3")