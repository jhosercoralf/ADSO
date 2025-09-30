duracion=float(input("Digite duracion de llamada con segundos"))
if duracion<=3.0:
    print("La duracion de la llamada es 10$")
else:
    duracion=duracion-3.0
    valor=(duracion*0.833333333333333)+10
    print("El valor de la llamada es ",valor,"$")

def duracionllamada(duracion):
    """
    Calcula el costo de una llamada telefónica según su duración en minutos.

    - Las llamadas de hasta 3 minutos tienen un costo fijo de $10.
    - A partir del minuto 4, se cobra $0.83 por cada minuto adicional (aproximadamente),
      sumado al costo base de $10.

    Args:
        duracion (float): Duración total de la llamada en minutos.

    Returns:
        float: Costo total de la llamada en dólares.
    """
    if duracion <= 3.0:
        valor = 10
        return valor,"$"
    else:
        duracion = duracion - 3.0
        valor = (duracion * 0.833333333333333) + 10
        return valor,"$"