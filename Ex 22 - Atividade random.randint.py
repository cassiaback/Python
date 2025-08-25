# randon.randint é utilizado para gerar números inteiros aleatórios

import random

numero_secreto = random.randint(1, 10)
print('___________________________________________')
palpite = int(input('\nDigite um número:'))
print('___________________________________________')

while palpite != numero_secreto:
    if palpite == numero_secreto +1 or palpite == numero_secreto -1:
        print('\nEstá quente em, tente de novo!')
    else:
        print('\nVish, passou longe.')
    # print('\nVocê errou')
    palpite = int(input('\n                       Digite outro número:'))
print('\nAcertou!')
print("                                           ")