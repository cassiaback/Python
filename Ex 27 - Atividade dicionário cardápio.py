pratos_salgados = {
     
     1: {"Nome": "Feijoada", "Valor": 54.90},
     2: {"Nome": "Frango a milanesa", "Valor": 45.50},
     3: {"Nome": "Franfo grelhado", "Valor": 40.90},
     4: {"Nome": "Alcatra com fritas", "Valor": 60.99}

}


menu = {

    '1. Feijoada':  54.90,
    '2. Frango a milanesa': 45.50,
    '3. Franfo grelhado': 40.90,
    '4. Alcatra com fritas': 60.99,

    # 'Petit gâteau': 25.50,
    # 'Brownie': 15.0,
    # 'Brownie com sorvete': 25.0,
    # 'Sorvete (Duas bolas)': 20.50,

    # 'Suco de uva': 7.0,
    # 'Suco de laranja': 8.0,
    # 'Suco de morango': 8.0,
    # 'Suco verde': 8.0,
    # 'Coca-cola lata': 8.0,
    # 'Coca-cola 600ml': 10.50,
    # 'Agua': 5.0
}

# n1 = (input('Olá, bem vindo ao restaurante virtual, gostaria de escolher algo do nosso cardápio para saborear?'))

# if n1 == 'sim':
#     print('Segue abaixo nossas opçãoes:')

escolha = input('\nOlá, bem vindo ao restaurante virtual, gostaria de escolher algo do nosso cardápio para saborear? (Ou digite "sair" para sair)').title()

if escolha.lower() == "sair":
        exit()


pedidos = []

while True:
    print("\n")
    for prato, preco in menu.items():
         print(f'{prato} | R$ {preco} reais.')
    
    escolha = int(input('Escolha uma opção pelo número do prato, ou digite 0 para finalizar pedido:'))

    if escolha == 0:
        break

    if escolha in pratos_salgados:
        pedidos.append(pratos_salgados[escolha]["Valor"])
        print(f'{pratos_salgados[escolha]["Nome"]} adicionado ao pedido.')

    else:
        print('Prato não existe ou está indisponível')

total = sum(pedidos)
print('Total do pedido: R$', total)