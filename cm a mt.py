cifra=float(input("digite la medida en centimetro "))
cifram=cifra/100
print("la medida en metros es ",cifram,"mts")
def convertirmt(cifra):
    """
    Convierte una medida ingresada en centímetros a metros.

    Solicita al usuario que ingrese una medida en centímetros,
    la convierte a metros dividiendo entre 100, y retorna el resultado.

    Parameters:
    cifra (float): Este parámetro no se usa, ya que la función solicita 
                   el valor directamente por consola.

    Returns:
    float: La medida equivalente en metros.
    """
    cifra = float(input("digite la medida en centimetro: "))
    cifram = cifra / 100
    return cifram