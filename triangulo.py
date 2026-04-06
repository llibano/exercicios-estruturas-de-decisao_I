lado_a = float(input("Digite o lado A: "))
lado_b = float(input("Digite o lado B: "))
lado_c = float(input("Digite o lado C: "))

# Verifica se os três lados formam um triângulo
if lado_a + lado_b > lado_c and lado_a + lado_c > lado_b and lado_b + lado_c > lado_a:

    # Verifica o tipo do triângulo
    if lado_a == lado_b == lado_c:
        tipo = "Equilátero"        # Três lados iguais
    elif lado_a == lado_b or lado_a == lado_c or lado_b == lado_c:
        tipo = "Isósceles"         # Dois lados iguais
    else:
        tipo = "Escaleno"          # Todos os lados diferentes

    print(f"Os lados formam um triângulo {tipo}!")

else:
    print("Os lados NÃO formam um triângulo!")