figura=input("Digite a para triangulo y b para cuadrado ")
tamaño=int(input("digite el tamaño de la figura "))
matriz=[]
for i in range(tamaño):
    fila=[]
    for n in range (tamaño):
        fila.append("*")
    matriz.append(fila)    
if figura=="b":
    for m in range(tamaño):
        print(*matriz[m])
if figura=="a":
    triangul=matriz
    for a in range(tamaño):
        for b in range(tamaño):
            if b >a:    
                triangul[a][b]=" "
    for v in range(tamaño):

        print(*triangul[v])