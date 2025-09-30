equipos=[]
equiposganadores=[]
equiposganadores2=[]
cont=0
equipo=""
cont2=0
cont3=1
while cont <8:
    equipo=input("Ingrese equipo ")      
    equipos.append(equipo)
    cont=cont+1
print(equipos)
while cont2<8:
        if cont3%2==0:
            ganador=int(input("Digite ganador 1 o 2: "))
            if ganador==1:
                equiposganadores.append(equipos[cont2-1])
            if ganador==2:
                equiposganadores.append(equipos[cont2])
        cont2=cont2+1
        cont3=cont3+1
print(equiposganadores)
cont2=0
cont3=1
while cont2<4:
        if cont3%2==0:
            ganador=int(input("Digite ganador 1 o 2 segunda ronda "))
            if ganador==1:
                equiposganadores2.append(equiposganadores[cont2-1])
            if ganador==2:
                equiposganadores2.append(equiposganadores[cont2])
        cont2=cont2+1
        cont3=cont3+1
print(equiposganadores2)
ganador=int(input("Digite ganador 1 o 2 final "))
if ganador==1:
        print("Ganador es el equipo ",equiposganadores2[0])
if ganador==2:
        print("Ganador es el equipo ",equiposganadores2[1])