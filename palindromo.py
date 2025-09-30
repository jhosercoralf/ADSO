palabra=input("digite una palabra ")
cadena=list(palabra)
print(cadena)
cadena2=cadena[::-1]
print(cadena2)
if cadena==cadena2:
    print("ES PALINDROMO")
else:
    print("NO ES PALINDROMO")
    