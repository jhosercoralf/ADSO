validador=True
equipos=["e1","e2","e3"]
puntos=[20,30,32]
contador=0
diccionario={}
menu=5
while menu !=4:
    menu=int(input("Presione 1 para Diccionario \n" 
    "Presione 2 para 3 listas \n"))
    if menu==1:
        while validador==True:
            equipos1=input("Nombre de equipo ")
            if equipos1=="F" or equipos1=="f":
                break
            puntos1=int(input("Puntaje "))
            equipos.append(equipos1)
            puntos.append(puntos1)
            print("inquese  F en Nombre equipo para finaizar")
            for i in range(len(equipos)):
                diccionario[equipos[i]]=puntos[i]
    if menu==2:
        print("hola")
        buenos=[[equipo,punto] for equipo,punto in zip(equipos,puntos) if punto>=30  ]
        regulares=[[equipo,punto] for equipo,punto in zip(equipos,puntos) if punto<30 and punto>=15 ]
        malos=[[equipo,punto] for equipo,punto in zip(equipos,puntos) if punto<15  ]
        print("Altos =",*buenos," Medios =",*regulares," Malos=",*malos)