
def adicao(valor_1, valor_2):
    resultado = valor_1 + valor_2
    return resultado

def subtracao(valor_1, valor_2):
    resultado = valor_1 - valor_2
    return resultado

def divisao(valor_1, valor_2):
    if valor_2 != 0:
        return valor_1 / valor_2
    else:
        return 'Erro de divisão por zero'

def multiplicacao(valor_1, valor_2):
    resultado = valor_1 * valor_2
    return resultado

while True:

    print('\n                           MENU:')
    print('\n\n0 - sair')
    print('1 - somar')
    print('2 - subtrair')
    print('3 - dividir')
    print('4 - multiplicação')

    opcao = int(input('\n\n\n                  Qual você dseja?\n\n                         '))


    if opcao == 0:
        exit()

    elif opcao == 1:
        valor_1 = float(input('\nDigite o primeiro valor:\n'))
        valor_2 = float(input('\nDigite o segundo valor:\n'))
        resultado = adicao(valor_1, valor_2)
        print(f'\nO valor de {valor_1} + {valor_2} é igual a: {resultado}')

    elif opcao == 2:
        valor_1 = float(input('\nDigite o primeiro valor:\n'))
        valor_2 = float(input('\nDigite o segundo valor:\n'))
        resultado = subtracao(valor_1, valor_2)
        print(f'\nO valor de {valor_1} - {valor_2} é igual a: {resultado}')

    elif opcao == 3:
        valor_1 = float(input('\nDigite o primeiro valor:\n'))
        valor_2 = float(input('\nDigite o segundo valor:\n'))
        resultado = divisao(valor_1, valor_2)
        print(f'\nO valor de {valor_1} / {valor_2} é igual a: {resultado}')

    elif opcao == 4:
        valor_1 = float(input('\nDigite o primeiro valor:\n'))
        valor_2 = float(input('\nDigite o segundo valor:\n'))
        resultado = multiplicacao(valor_1, valor_2)
        print(f'\nO valor de {valor_1} * {valor_2} é igual a: {resultado}')

    else:
        print('\nVocê ta querendo caçar pelo em ovo? Digita certo ai vey\n\n\n')
        break