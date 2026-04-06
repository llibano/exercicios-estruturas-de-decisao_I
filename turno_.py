# Lê a letra do turno (apenas maiúsculas conforme o enunciado)
turno = input("Digite o turno (M-Matutino, V-Vespertino, N-Noturno): ")

# Compara a letra 
if turno == "M":
    print("Bom Dia!")
elif turno == "V":
    print("Boa Tarde!")
elif turno == "N":
    print("Boa Noite!")
else:
    print("Valor Inválido!")