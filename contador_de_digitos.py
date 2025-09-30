numero=int(input("Digite un numero "))
cont=1
numero2=10
if numero < 0:
     numero=numero*-1
if numero>=10:
     while numero>=10:
          cont=cont+1
          numero=numero/10
print("El numero tiene ",cont," cifras")
def contadorCifras(numero):
    """
    Cuenta la cantidad de cifras (dígitos) de un número entero positivo o negativo.

    Convierte el número a positivo si es negativo y luego divide sucesivamente
    entre 10 hasta que sea menor que 10, contando las veces que se realiza la operación.

    Parameters:
    numero (int): Número entero del cual se desea conocer la cantidad de cifras.

    Returns:
    int: Cantidad de cifras del número.
    """
    cont = 1
    if numero < 0:
        numero = -numero
    if numero >= 10:
        while numero >= 10:
            cont += 1
            numero /= 10
    return cont
numero2=int(input("digite otro numero"))
numero2=contadorCifras(numero2)
print(numero2)