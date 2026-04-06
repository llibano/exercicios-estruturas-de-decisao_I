# Exibe o menu de opcao
operacao = int(input("""
1 - Adição
2 - Subtração
3 - Multiplicação
4 - Divisão
5 - Potência
6 - Raiz quadrada
7 - Número par
8 - Número ímpar
Escolha uma operação: """))
if operacao in [6, 7, 8]:
    num1 = float(input("Digite um número: "))
else:
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

# Realiza o cálculo conforme a operação escolhida
if operacao == 1:
    resultado = num1 + num2
    print(f"Resultado: {resultado}")
elif operacao == 2:
    resultado = num1 - num2
    print(f"Resultado: {resultado}")
elif operacao == 3:
    resultado = num1 * num2
    print(f"Resultado: {resultado}")
elif operacao == 4:
    # Divisão por zero não é permitida matematicamente
    if num2 == 0:
        print("Erro: divisão por zero!")
    else:
        resultado = num1 / num2
        print(f"Resultado: {resultado}")
elif operacao == 5:
    resultado = num1 ** num2
    print(f"Resultado: {resultado}")
elif operacao == 6:
    resultado = num1 ** 0.5  # Raiz quadrada = elevar a 0.5
    print(f"Raiz quadrada de {num1}: {resultado:.2f}")
elif operacao == 7:
    # Número par: resto da divisão por 2 é zero
    if num1 % 2 == 0:
        print(f"{num1} é par")
    else:
        print(f"{num1} não é par")
elif operacao == 8:
    # Número ímpar: resto da divisão por 2 é diferente de zero
    if num1 % 2 != 0:
        print(f"{num1} é ímpar")
    else:
        print(f"{num1} não é ímpar")
else:
    print("Opção inválida!")