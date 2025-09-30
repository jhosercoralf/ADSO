def calculadora_puntaje(x1,x2,x3):
    puntaje=(x1*4+x2*5+x3*6)/15
    return puntaje

print("Reconocimiento Etnico\n\n" 
"SIN RECONOCIMIENTO ETNICO\n" \
"AFRODESCENDIENTE\n" \
"INDIGENA\n" \
"RAIZAL\n" \
"PALENQUERO\n" \
"GITANO\n")
recet=input("Digite el grupo netnico al que pertenece ")
recetmay=recet.upper()
if recetmay == "SIN RECONOCIMIENTO ETNICO":
    puntaje1=0
elif recetmay == "AFRODESCENDIENTE":
    puntaje1=12
elif recetmay == "INDIGENA":
    puntaje1=15
elif recetmay == "RAIZAL":
    puntaje1=18
elif recetmay == "PALENQUERO":
    puntaje1=21
elif recetmay == "GITANO":
    puntaje1=24
else:
    print("Se presenta un error")
estrato=int(input("Digite Su Estrato Socioeconomico "))
if estrato==1:
    puntaje2=30
elif estrato==2:
    puntaje2=24
elif estrato==3:
    puntaje2=18
elif estrato==4:
    puntaje2=16 
elif estrato==5 or estrato==6:
    puntaje2=0
else:
    print("Se presenta un error")
ingresos=int(input("Digite ingreso de su nucleo familiar sin puntos "))
if ingresos<908526:
    puntaje3=45
elif ingresos>=908526 and ingresos <1817052:
    puntaje3=27
elif ingresos>=1817052 and ingresos<=2725578:
    puntaje3=21
elif ingresos>2725578 and ingresos<=3634104:
    puntaje3=12
elif ingresos>=4542630:
    puntaje3=0
else:
    print("Se presenta un error")
total=calculadora_puntaje(puntaje1,puntaje2,puntaje3)
if total<20:
    print("El candidato no continua el proceso de seleccion")
if total>=20:
    print("El candidato continua el proceso de seleccion")
print(total)