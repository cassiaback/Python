# contatos = []
 
# inicio = int(input("\n\nQual Ação deseja realizar?\n\n1. Adicionar um contato \n2. Editar um contato \n3. Excluir um contato \n4. Sair \n\nR:"))
 
# id = 0

# while inicio != 4:
#     if inicio == 1:
 
#         nome = input("\nQual o nome do contato? \n\n R:")
       
#         email = input("\nDigite o email? \n\n R:")
   
#         telefone = input("\nDigite o telefone? \n\n R:")
 
#         contato_full = {

#             "id": id,
#             "nome": nome,
#             "email": email,
#             "telefone": telefone,
           
#         }
#         print(f'\n{nome} adicionada a sua lista.')
#         contatos.append(contato_full)
 
#         id+=1
 
#         inicio = int(input("\n\nQual Ação deseja realizar?\n1. Adicionar um contato \n2. Editar um contato \n3. Excluir um contato \n4. Sair"))
 
           
# print(contatos)

# elif opcao == '3':
#     codigo = int(input('Digite o código do contato que deseja remover:\n\nR:'))

#     if codigo >= 0 and codigo < len(contatos):
#         contato.pop(codigo)

#         for i in range (len(contatos)):
#             contatos[i]['codigo'] = i

#         print ('Contato deletado com suceso!')

#     else:
#         print('Código inválido.')

# elif opcao == '4':
#     codigo = int(input('Digite o código do contato que deseja remover:\n\nR:'))

# if

contatos = []
while True:
    
    print("\nMenu de opções:")
    print("""
          0 - Sair
          1 - Cadastrar novo contato
          2 - Editar um contato
          3 - Deletar um contato
          4 - Mostrar todos os contatos cadastrados  
          """)
    
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # Cadastrar novo contato
        contato = {}

        contato["codigo"] = len(contatos)
        contato["nome"] = input("Digite o nome: ")
        contato["email"] = input("Digite o email: ")
        contato["telefone"] = input("Digite o telefone: ")

        contatos.append(contato)

    elif opcao == "2":
        codigo = int(input("Digite o código do contato que deseja editar: "))
        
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

    elif opcao == "3":
        codigo = int(input("Digite o código do contato que deseja deletar: "))
        
        if codigo >= 0 and codigo < len(contatos):
            contatos.pop(codigo)

            for i in range(len(contatos)):
                contatos[i]["codigo"] = i

            print("Contato deletado com sucesso!")
        else:
             print("Código inválido.")

    elif opcao == "4":
        if contatos:
            print("\n")
            print("Lista de contatos:")
            for contato in contatos:
                print(contato)
        else:
            print("Nenhum contato cadastrado.")