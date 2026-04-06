opcao = int(input("""
1 - Opção 1
2 - Opção 2
3 - Opção 3
4 - Sair
Digite uma opção: """))

# Verifica qual opção foi digitada e exibe a mensagem correspondente
if opcao == 1:
    print("Você selecionou a opção 1")
elif opcao == 2:
    print("Você selecionou a opção 2")
elif opcao == 3:
    print("Você selecionou a opção 3")
elif opcao == 4:
    print("Você selecionou sair")
else:
    print("Opção inválida!!!")

# Sempre exibe no final, independente da opção escolhida
print("Fim do programa!")