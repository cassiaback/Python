contatos = []
def menu():
   """
   Exibe o menu principal e retorna a opção escolhida pelo usuário.
   
   """
   print("\n" + "-" * 30)
   print("Menu de opções:")
   print("-" * 30)
   print("0 - Sair")
   print("1 - Cadastrar novo contato")
   print("2 - Editar um contato")
   print("3 - Deletar um contato")
   print("4 - Mostrar todos os contatos cadastrados")
   while True:
       opcao = input("\nEscolha uma opção: ").strip()
       if opcao in {"0", "1", "2", "3", "4"}:
           return opcao
       else:
           print("\nOpção inválida. Tente novamente.")

def adicionar_contato():
   """
   Adiciona um novo contato à lista de contatos.
   """
   print("\n--- Cadastrar Contato ---")
   nome = input("Digite o nome: ").strip()
   email = input("Digite o email: ").strip()
   telefone = input("Digite o telefone: ").strip()
   contato = {
       "codigo": len(contatos),
       "nome": nome,
       "email": email,
       "telefone": telefone
   }
   contatos.append(contato)
   print("\nContato adicionado com sucesso!")

def editar_contato():
   """
   Edita um contato existente com base no código informado.
   """
   print("\n--- Editar Contato ---")
   if not contatos:
       print("\nNenhum contato para editar.")
       return
   try:
       codigo = int(input("Digite o código do contato: "))
       if 0 <= codigo < len(contatos):
           contato = contatos[codigo]
           print(f"Contato atual: {contato}")
           nome = input("Novo nome (enter para manter): ").strip()
           email = input("Novo email (enter para manter): ").strip()
           telefone = input("Novo telefone (enter para manter): ").strip()
           if nome:
               contato["nome"] = nome
           if email:
               contato["email"] = email
           if telefone:
               contato["telefone"] = telefone
           print("\nContato atualizado com sucesso!")
       else:
           print("\nCódigo inválido.")
   except ValueError:
       print("\nDigite um número válido.")

def deletar_contato():
   """
   Remove um contato da lista com base no código informado.
   """
   print("\n--- Deletar Contato ---")
   if not contatos:
       print("\nNenhum contato para deletar.")
       return
   try:
       codigo = int(input("\nDigite o código do contato: "))
       if 0 <= codigo < len(contatos):
           contatos.pop(codigo)
           # Atualiza os códigos
           for i, contato in enumerate(contatos):
               contato["codigo"] = i
           print("\nContato deletado com sucesso!")
       else:
           print("\nCódigo inválido.")
   except ValueError:
       print("\nDigite um número válido.")

def listar_contatos():
   """
   Exibe todos os contatos cadastrados.
   """
   print("\n--- Lista de Contatos ---")
   if not contatos:
       print("\nNenhum contato cadastrado.")
   else:
       for contato in contatos:
           print("-" * 30)
           print(f"Código  : {contato['codigo']}")
           print(f"Nome    : {contato['nome']}")
           print(f"Email   : {contato['email']}")
           print(f"Telefone: {contato['telefone']}")
       print("-" * 30)

def main():
   """
   Função principal que controla o programa.
   """
   while True:
       opcao = menu()
       if opcao == "0":
           print("\nSaindo do programa... Até logo!")
           break
       elif opcao == "1":
           adicionar_contato()
       elif opcao == "2":
           editar_contato()
       elif opcao == "3":
           deletar_contato()
       elif opcao == "4":
           listar_contatos()

if __name__ == "__main__":
   main()