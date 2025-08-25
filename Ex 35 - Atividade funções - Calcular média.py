
alunos = {}
limite_notas = 5  # Limite de notas por aluno

def menu():
    """
    Exibe o menu principal e retorna a opção escolhida pelo usuário.
    """
    print("\n" + "-" * 30)
    print("Menu de opções:")
    print("-" * 30)
    print("\n0 - Sair")
    print("1 - Verificar alunos e notas")
    print("2 - Calcular média de um aluno")
    print("3 - Adicionar aluno e notas")

    while True:
        opcao = input("\nEscolha uma opção: ").strip()
        if opcao in {"0", "1", "2", "3"}:
            return opcao
        else:
            print("\nOpção inválida. Tente novamente.")

def adicionar_aluno():
    """
    Função para adicionar um aluno e suas notas, com um limite de notas.
    """
    nome = input("\nDigite o nome do aluno: ").strip().capitalize()
    if nome in alunos:
        print("\nAluno já cadastrado. Você pode adicionar mais notas ao aluno.")
    else:
        alunos[nome] = []

    # Verifica o número máximo de notas permitidas
    if len(alunos[nome]) >= limite_notas:
        print(f"\nO aluno {nome} já atingiu o limite de {limite_notas} notas.")
        return

    while True:
        try:
            qtd_de_notas = int(input(f'\nQuantas notas deseja adicionar para o aluno {nome} (máximo {limite_notas}): '))
            if qtd_de_notas > limite_notas:
                print(f"\nO máximo de notas permitidas é {limite_notas}. Tente novamente.")
            else:
                break
        except ValueError:
            print("\nPor favor, digite um número válido.")

    for i in range(qtd_de_notas):
        while True:
            try:
                nota = float(input(f"\nDigite a {i+1}ª nota (entre 0 e 10) para o aluno {nome}: ").strip())
                if 0 <= nota <= 10:  # Verifica se a nota está entre 0 e 10
                    alunos[nome].append(nota)
                    print("\nNota adicionada com sucesso!")
                    break
                else:
                    print("\nNota inválida! A nota deve estar entre 0 e 10.")
            except ValueError:
                print("\nPor favor, digite um número válido para a nota.")

def verificar_alunos():
    """
    Função para verificar todos os alunos cadastrados e suas notas.
    """
    if alunos:
        print("\nAlunos e suas notas:")
        for nome, notas in alunos.items():
            print(f"\nAluno: {nome}")
            for i, nota in enumerate(notas, 1):
                print(f"  {i}ª Nota: {nota}")
    else:
        print("\nNenhum aluno cadastrado.")

def calcular_media(nome):
    """
    Função para calcular e mostrar a média de um aluno específico.
    """
    if nome not in alunos:
        print(f"\nAluno {nome} não encontrado!")
        return

    notas = alunos[nome]

    if not notas:
        print(f"\nO aluno {nome} não tem notas cadastradas.")
        return

    media = round(sum(notas) / len(notas), 2)

    if media >= 7:
        print(f'\nO aluno {nome} está com média {media}, notas: {notas} \n                   APROVADO')
    elif media >= 4:
        print(f'\nO aluno {nome} está com média {media}, notas: {notas} \n                  RECUPERAÇÃO')
    else:
        print(f'\nO aluno {nome} está com média {media}, notas: {notas} \n                    REPROVADO\n\n')

def main():
    """
    Função principal que controla o programa.
    """
    while True:
        opcao = menu()

        if opcao == "0":
            print("\nSaindo do programa... Até logo!\n\n")
            break
        elif opcao == "1":
            verificar_alunos()
        elif opcao == "2":
            nome = input("\nDigite o nome do aluno para calcular a média: ").strip()
            calcular_media(nome)
        elif opcao == "3":
            adicionar_aluno()

if __name__ == "__main__":
    main()

