i=3
sumatoria=0
inicio=input("desea inicar serie ")
if inicio=="si":
    for i in range(1,34):
        sumatoria=i*3+sumatoria
        print(i*3)
print("la sumatoria es ",sumatoria)