año=int(input("Digite su año de nacimiento "))
if año!=0:
    mes_nacimiento=int(input("Digite su mes de nacimiento "))
if mes_nacimiento!=0:
    dia=int(input("Digite su dia de nacimiento "))
if dia!=0:
    añoa=int(input("Digite año actual "))
if añoa!=0:
    mes_actual=int(input("Digite mes actual "))
if mes_actual!=0:
    diaa=int(input("Digite su dia actual "))
if diaa!=0:
    edad_años=añoa-año
    if mes_actual<mes_nacimiento:
        edad_años=edad_años-1
        mes_resultado= mes_nacimiento-mes_actual
        mes_meses=12-mes_resultado
    if mes_actual>mes_nacimiento:
        mes_meses=mes_actual-mes_nacimiento
    dia_dias=diaa-dia
print("Su edad es ",edad_años," años", mes_meses," meses", dia_dias,"dias")

