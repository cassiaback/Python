
def maior_numero(a, b):
    """
    Retorna o maior entre dois números fornecidos.

    Parâmetros:
    a (int ou float): O primeiro número.
    b (int ou float): O segundo número.

    Retorna:
    int ou float: O maior número entre 'a' e 'b'.
    """
    
    if a > b:
        return a
    else:
        return b

def numero_no_intervalo(a, b, c):
    """
    Verifica se o número 'a' está dentro do intervalo fechado entre 'b' e 'c'.

    Parâmetros:
    a (int ou float): Número a ser verificado.
    b (int ou float): Limite inferior do intervalo.
    c (int ou float): Limite superior do intervalo.

    Imprime:
    str: Uma mensagem indicando se 'a' está ou não dentro do intervalo.
    """

    if a >= b and a <= c:
        print(f"{a} está no intervalo entre {b} e {c}")
    else:
        print(f"Número está fora do intervalo.")

def menu():
    """
    Exibe um menu com opções disponíveis para o usuário e retorna a escolha feita.

    Retorna:
    str: A opção escolhida pelo usuário.
    """
    print("\nMENU\n")
    print("1 - Descobrir maior número")
    print("2 - Verificar se o número está no intervalo desejado\n")

    opcao = input("Digite a opção desejada:\n")
    return opcao

while True:
    opcao = menu()

    if opcao == "0":
        print("\n\nSaindo do sistema...")
        break
    
    elif opcao == "1":
        try:
            numero_1 = float(input("\nDigite o primeiro número:\n"))
            numero_2 = float(input("Digite o segundo número:\n"))
        except ValueError:
            print("\nErro, valor digitado não é um número válido.")
            continue

        if numero_1 == numero_2:
            print("\nNumeros são iguais!")
        else:
            print("\n\nMaior número é:", maior_numero(numero_1, numero_2))
    
    elif opcao == "2":
        print("Digite três números, o primeiro será para verificar se está no intervalo do segundo e terceiro números digitados.")
        numero_verificar = float(input("Digite o número a ser verificado: "))
        numero_1_intervalo = float(input("Digite o número inferior do intervalo: "))
        numero_2_intervalo = float(input("Digite o número superior do intervalo: "))
        numero_no_intervalo(numero_verificar, numero_1_intervalo, numero_2_intervalo)
    else:
        print("Opção inválida, tente novamente.")
        continue
    