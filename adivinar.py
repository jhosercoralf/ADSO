valorb=int(input("Digite el numero maximo "))
valorn=int(input("digite el numero gandor "))
validador=True
contador=0
while validador==True:
    contador+=1
    numero=int(input("Digite numero "))
    if numero == valorn:
        print("¡LO LOGRASTE! Usaste ", contador," intentos")
        validador=False
    elif numero <valorn:
        print("¡Ups! Estás por debajo")
    elif numero > valorn:
        print("¡Ups! Te pasaste")
    elif numero > valorb and numero < 0:
        contador=contador-1
        print("¡Te saliste del intervalo!")
