#palabras=["hola","ola","indi"]
#lista=[x for x in palabras if (len(x))>3]
#lista=[ x.upper()  for x in lista]
#print(lista)
matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
matrix2=[[row[i] for row in matrix] for i in range(4)]
print(matrix2)