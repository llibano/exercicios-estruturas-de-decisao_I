nota1 = float(input("Digite a 1ª nota: "))
nota2 = float(input("Digite a 2ª nota: "))
nota3 = float(input("Digite a 3ª nota: "))
nota4 = float(input("Digite a 4ª nota: "))

# Calcula a média das quatro notas
media = (nota1 + nota2 + nota3 + nota4) / 4

# Define o conceito conforme a faixa da média
if media >= 9.0:
    conceito = "A"
elif media >= 7.5:
    conceito = "B"
elif media >= 6.0:
    conceito = "C"
elif media >= 4.0:
    conceito = "D"
else:
    conceito = "E"

# Define aprovado ou reprovado baseado no conceito
if conceito in ["A", "B", "C"]:
    situacao = "APROVADO"
else:
    situacao = "REPROVADO"

print(f"\nNotas    : {nota1} | {nota2} | {nota3} | {nota4}")
print(f"Média    : {media:.2f}")
print(f"Conceito : {conceito}")
print(f"Situação : {situacao}")