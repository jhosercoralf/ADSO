import cmath
def ecuacion(a,b,c):
    print("vamso a resolver ecuaciones de segundo grado")
    rzj = cmath.sqrt((b**2)-4*a*c)
    X1 = ((-b+rzj))/(2*a)
    X2 = ((-b-rzj))/(2*a)
    print("\nLas soluciones de la ecuación son:")
    print(f"X1 = {X1}")
    print(f"X2 = {X2}")

    if  X1.real < 0:
        print ("el resultado es negativo", X1)
    elif  X1.real > 0:
        return ("el resultado es  positivo ", X1)
    elif   X2.real < 0:
        print ("el resultado es negativo", X2)
    elif X2.real > 0:
        return ("el resultado es positivo", X2)


ecuacion(4,2,5)