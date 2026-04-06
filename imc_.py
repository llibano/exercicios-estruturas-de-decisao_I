peso = float(input("Digite o seu peso (kg) : "))
altura = float(input("Digite sua altura (m) :"))
imc = peso / altura ** 2 
if imc < 16:
    classificacao = ("magreza grave")
elif imc < 17: 
    classificacao = ("magreza moderada")
elif imc < 18.5:
    classificacao = ("magreza leve")
elif imc < 25:
    classificacao = ("saudavel")
elif imc < 30:
    classificacao = ("sobrepeso")
elif imc < 35:
    classificacao = ("obesidade grau I")
elif imc < 40: 
    classificacao = ("obesidade grau II")
elif imc > 40: 
    classificacao = ("obesidade grau III (severa)")
print(f"{imc} {imc}")
print(f"sua classificacao é : {classificacao}")
