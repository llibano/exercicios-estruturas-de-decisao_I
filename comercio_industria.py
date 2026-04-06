consumo = float(input("Digite o consumo de agua em (m3):"))
if consumo <= 10:
    valor = 44.95
elif consumo <= 20:
    valor = consumo * 8.75
elif consumo <= 50:
    valor = consumo * 16.76
elif consumo > 50:
    valor = consumo * 17.46 
print(f" o valor da connta é R$: {valor:.2f}")