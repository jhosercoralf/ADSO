def aggpeli(titulo,genero,duracion,año,calificacion):
    dic_peli={'titulo': titulo,'genero':genero,'duracion':duracion, 'año':año,'calificacion': calificacion }
    return dic_peli
menu=4
titulo="peli1"
genero="terror"
duracion=61
año=2025
calificacion=5
pelis=[]
pelis.append(aggpeli(titulo,genero,duracion,año,calificacion))
menu=4
titulo="peli2"
genero="terror"
duracion=91
año=2025
calificacion=5
pelis.append(aggpeli(titulo,genero,duracion,año,calificacion))
while menu!=5:
    menu=int(input("seleccione 1 para agregar pelicula \n" \
    "2 para gestionar "))
    if menu==1:
        titulo=input("Titulo pelicula ")
        genero=input("Genero ")
        duracion=input("Duracion en minutoa ")
        año=input("Año ")
        calificacion=input("Calificacion ")
        pelis.append(aggpeli(titulo,genero,duracion,año,calificacion))
    if menu==2:
        pelis2h=[x for x in pelis if x.get('duracion')>=120]
        pelis_cal4=[x for x in pelis if x.get('calificacion')>=4]
        generop=input("Genero que desea buscar")
        pelisxgenero=[x for x in pelis if x.get('genero')>=generop]
        print(pelis2h)
    if menu==3:
        pelisdur=list(filter(lambda x: x.get('duracion') >= 60 and x.get('duracion') <= 90, pelis))
        print(pelisdur)