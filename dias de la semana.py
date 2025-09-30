semana=["lunes","martes","miercoles","jueves","viernes","sabado","domingo"]
dia=(input("Digite que dia de la semana fue 1 "))
dia_actual=int(input("Digite que fecha es hoy "))
cont=0
cont2=False
while cont<=dia_actual:
    for i in range (0,7):
        if semana[i]==dia and cont2==False:
            cont2=True
            i=0
            cont=0
        cont=1+cont
        if cont==dia_actual:
            print("respuesta ",semana[i])

