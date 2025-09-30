valorc=0
numero_conferencista=int(input("Digite numero de conferencitas "))
if numero_conferencista<=5:
    print("El valor de la conferencias es de 10 millones")
else:
    numero_conferencista=numero_conferencista-5
    valorc=numero_conferencista*2
    print("El valor de la conferencia es de ",valorc," millones")
def conferencistas(numero_conferencista):
    """
    Calcula el costo total de las conferencias según la cantidad de conferencistas.

    - Si hay 5 o menos conferencistas, el costo es fijo de 10,000,000 (diez millones).
    - Si hay más de 5 conferencistas, se cobra un valor adicional de 2,000,000 
      por cada conferencista extra, además del valor base.

    Parameters:
    numero_conferencista (int): Número total de conferencistas.

    Returns:
    int: Valor total de la conferencia en pesos.
    """
    if numero_conferencista <= 5:
        valorc = 10_000_000
        return valorc
    else:
        adicionales = numero_conferencista - 5
        valorc = 10_000_000 + (adicionales * 2_000_000)
        return valorc