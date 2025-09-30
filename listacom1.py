def numeros(lista):
    postivo=[x for x in lista if x >0]
    cero=[x for x in lista if x ==0]
    negativo=[x for x in lista if x < 0]
    # print(postivo,cero,negativo)

lista=[0,-5,6,-54,6]
numeros(lista)
def temp(grados):
    fare=[(x*9/5)+32 for x in grados]

temp(lista)
def palabras(palabras):
    tamaño=[len(x) for x in  palabras]
    for b in range(len(palabras)):
        diccion={ palabras[b]:tamaño[b]}
        print(diccion)
palabra=["hola", "pie","papis"]
palabras(palabra)