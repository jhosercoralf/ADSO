peso=float(input("Digite su peso "))
altura=float(input("Digite su altura "))
imc=peso/altura**2
if imc<18.5:
    print("Estas delgado")
if imc > 18.5 and imc<24.9:
    print("Su imc es normal")
else:
    print("Estas gordo")