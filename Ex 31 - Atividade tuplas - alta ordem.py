
def aplicar_operacao(operacao):

'''
Função de alta ordem que recebe dois valores e
uma função chamada de operação. Aplica a função e
retorna o resultado dela.

'''
    # return operacao()
'''
1° Explica a função.
2º Explica os parametros.
3º Explica os retornos.

'''
# print(opcao)
# print(type(opcao))

    # return operacao()

def adicao()
    return valor_1 + valor_2

def subtracao()
    return valor_1 - valor_2

def divisao()
    if valor_2 != 0:
        return valor_1 / valor_2
    else:
        return 'Erro de divisão por zero'

def multiplicacao()
    return valor_1 * valor_2

def menu():
    print('\n                           MENU:')
    print('\n\n0 - sair')
    print('1 - somar')
    print('2 - subtrair')
    print('3 - dividir')
    print('4 - multiplicação')

    opcao = int(input('\n\n\n                  Qual você dseja?\n\n                         '))

    return opcao

while True:
    opcao = menu()

    if opcao == '0':
        print('Saindo do sistema...')
        break

    try:
        valor_1 = float(input('\nDigite o primeiro valor:\n'))
        valor_2 = float(input('\nDigite o segundo valor:\n'))

    except ValueError:
        print('Não é um número válido. Tente novamente.')
        continue

    operacoes = {
        '1': adicao,
        '2': subtracao,
        '3': divisao,
        '4': multiplicacao,

    }

if opcao in operacoes:
    funcao_escolhida = operacoes[opcao]

    resultado = aplicar_operacao(funcao_escolhida)
    
    print('Resultado da opraçao', resultado)
else:
    print('Opção inválida. Tente novamente.')





# def adicao(valor_1, valor_2):
#     resultado = valor_1 + valor_2
#     return resultado

# def subtracao(valor_1, valor_2):
#     resultado = valor_1 - valor_2
#     return resultado

# def divisao(valor_1, valor_2):
#     if valor_2 != 0:
#         return valor_1 / valor_2
#     else:
#         return 'Erro de divisão por zero'

# def multiplicacao(valor_1, valor_2):
#     resultado = valor_1 * valor_2
#     return resultado

# while True:

#     print('\n                           MENU:')
#     print('\n\n0 - sair')
#     print('1 - somar')
#     print('2 - subtrair')
#     print('3 - dividir')
#     print('4 - multiplicação')

#     opcao = int(input('\n\n\n                  Qual você dseja?\n\n                         '))


#     if opcao == 0:
#         exit()

#     elif opcao == 1:
#         valor_1 = float(input('\nDigite o primeiro valor:\n'))
#         valor_2 = float(input('\nDigite o segundo valor:\n'))
#         resultado = adicao(valor_1, valor_2)
#         print(f'\nO valor de {valor_1} + {valor_2} é igual a: {resultado}')

#     elif opcao == 2:
#         valor_1 = float(input('\nDigite o primeiro valor:\n'))
#         valor_2 = float(input('\nDigite o segundo valor:\n'))
#         resultado = subtracao(valor_1, valor_2)
#         print(f'\nO valor de {valor_1} - {valor_2} é igual a: {resultado}')

#     elif opcao == 3:
#         valor_1 = float(input('\nDigite o primeiro valor:\n'))
#         valor_2 = float(input('\nDigite o segundo valor:\n'))
#         resultado = divisao(valor_1, valor_2)
#         print(f'\nO valor de {valor_1} / {valor_2} é igual a: {resultado}')

#     elif opcao == 4:
#         valor_1 = float(input('\nDigite o primeiro valor:\n'))
#         valor_2 = float(input('\nDigite o segundo valor:\n'))
#         resultado = multiplicacao(valor_1, valor_2)
#         print(f'\nO valor de {valor_1} * {valor_2} é igual a: {resultado}')

#     else:
#         print('\nVocê ta querendo caçar pelo em ovo? Digita certo ai vey\n\n\n')
#         break