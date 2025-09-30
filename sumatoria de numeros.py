variable1=int(input("Digite variable #1 "))
variable2=int(input("Digite variable #2 "))
variable3=int(input("Digite variable #3 "))
if variable1==variable2+variable3:
    print("Variable 1 esla sumatoria de Variable 2 y 3")
if variable2==variable1+variable3:
    print("Variable 2 esla sumatoria de Variable 1 y 3")
if variable3==variable2+variable1:
    print("Variable 3 esla sumatoria de Variable 2 y 1")
else:
    print("Ninguno es la sumatoria")