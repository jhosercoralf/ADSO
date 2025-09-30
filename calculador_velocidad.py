minutos=int(input("Digite minutos "))
segundos=int(input("Digite segundos "))
segundosM=minutos*60
sum_seg=segundos+segundosM
velocidad=1500/segundosM
print("Su velocidad media fue ",velocidad,"mts/seg recorrio 1500 mts en",minutos ," minutos",segundos,
      " segundos")
def calculadoravel(minutos, segundos):
    """
    Calcula la velocidad media en metros por segundo al recorrer 1500 metros,
    dado un tiempo expresado en minutos y segundos.

    Convierte los minutos a segundos, suma los segundos totales, y luego 
    divide la distancia fija (1500 metros) entre el tiempo total en segundos 
    para obtener la velocidad media.

    Args:
        minutos (int): Cantidad de minutos transcurridos.
        segundos (int): Cantidad de segundos transcurridos.

    Returns:
        float: Velocidad media en metros por segundo.
    """
    segundosminutos = minutos * 60
    sum_seg = segundos + segundosminutos
    velocidad = 1500 / sum_seg
    return velocidad