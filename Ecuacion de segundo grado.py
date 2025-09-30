b=False
while b==False:
    valor_a=int(input("Digite el valor de A"))
    valor_b=int(input("Digite el valor de B"))
    valor_c=int(input("Digite el valor de C"))
    b=True

d=valor_b**2-(4*(valor_a*valor_c))

if d<0:
    print("Error")
