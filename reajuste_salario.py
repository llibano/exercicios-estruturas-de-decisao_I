salario = float(input("Digite o salário (R$): "))

# Define o percentual de aumento conforme a faixa salarial
if salario <= 1000:
    percentual = 0.20       # 20%
elif salario <= 1700:
    percentual = 0.15       # 15%
elif salario <= 2300:
    percentual = 0.10       # 10%
else:
    percentual = 0.05       # 5%

# Calcula o valor do aumento e o novo salário
valor_aumento  = salario * percentual
novo_salario   = salario + valor_aumento

print(f"\nSalário antes  : R$ {salario:.2f}")
print(f"Percentual     : {percentual*100:.0f}%")
print(f"Valor do aumento: R$ {valor_aumento:.2f}")
print(f"Novo salário   : R$ {novo_salario:.2f}")