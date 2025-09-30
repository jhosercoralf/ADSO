hora=int(input("Digite la hora "))
minuto=int(input("Digite la minuto "))
segundo=int(input("Digite la segundo "))
segundo=segundo+1
if (segundo >0 and segundo<=60) and(minuto>0 and minuto<=60) and (hora>0 and hora<=24):
    if segundo == 60:
        segundo=0
        minuto=minuto +1
        if minuto == 60:
            minuto=0
            hora=hora+1
            if hora >23:
                hora=0
        print("Son las ",hora," horas ", minuto," minutos ", segundo," segundos")
    else:
        print("Son las ",hora," horas ", minuto," minutos ", segundo," segundos")