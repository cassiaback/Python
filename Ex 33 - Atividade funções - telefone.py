contatos = []

def menu():
    """
    Exibe um menu com opções disponíveis para o usuário e retorna a escolha feita.

    Retorna:
    str: A opção escolhida pelo usuário.

    """
    print("\nMenu de opções:")
    print("""
          0 - Sair
          1 - Cadastrar novo contato
          2 - Editar um contato
          3 - Deletar um contato
          4 - Mostrar todos os contatos cadastrados  
          """)
    
    opcao = input("Escolha uma opção: ")
    return opcao

def adicionar_contatos():
    """
    Adiciona os contatos que o usuário passar a lista de contatos.

    """
    contato = {}

    contato["codigo"] = len(contatos)
    contato["nome"] = input("Digite o nome: ")
    contato["email"] = input("Digite o email: ")
    contato["telefone"] = input("Digite o telefone: ")

    contatos.append(contato)

def editar_contato(codigo):
    """
    Edita para o usuário os contatos que ele escolher.

    Espera receber o código do usuário na lista.

    """
    if codigo >= 0 and codigo < len(contatos):
        print("Contato atual:", contatos[codigo])
        nome = input("Digite o novo nome (ou deixe em branco para manter o mesmo): ")
        email = input("Digite o novo email (ou deixe em branco para manter o mesmo): ")
        telefone = input("Digite o novo telefone (ou deixe em branco para manter o mesmo): ")

        if nome:
            contatos[codigo]["nome"] = nome
        if email:
            contatos[codigo]["email"] = email
        if telefone:
            contatos[codigo]["telefone"] = telefone

        print("Contato atualizado com sucesso!")

    else:
        print("Código inválido.")

def deletar_contato(codigo):


    if codigo >= 0 and codigo < len(contatos):
        contatos.pop(codigo)

        for i in range(len(contatos)):
            contatos[i]["codigo"] = i

        print("Contato deletado com sucesso!")
    else:
        print("Código inválido.")

def lista_contatos():
    if contatos:
            print("\n")
            print("Lista de contatos:")
            for contato in contatos:
                print(contato)
    else:
        print("Nenhum contato cadastrado.")


while True:
    opcao = menu()

    if opcao == "1":
        adicionar_contatos()

    elif opcao == "2":
        codigo = int(input("Digite o código do contato que deseja editar: "))
        editar_contato(codigo)

    elif opcao == "3":
        codigo = int(input("Digite o código do contato que deseja deletar: "))
        deletar_contato(codigo)

    elif opcao == "4":
        lista_contatos()