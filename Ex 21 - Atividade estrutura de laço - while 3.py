notas=[7.30, 8.4, 9.0, 10.0]

while True:
    print('\nMENU:')
    print('\n1 - Verificar notas')
    print('2 - Ver média')
    print('3 - Sair')

    opção = input('\nEscolha uma opção:')

    if opção == '1':
        print('\n _______________________________')
        print(f'\nSuas notas são {notas}')
        print('\n _______________________________')
    elif opção == '2':
        for media in notas:
            media = (notas[0] + notas[1] + notas[2] + notas[3]) /len(notas)
        print('\n _______________________________')
        print(f'\nSua media é: {round(media, 2)}.')
        print('\n _______________________________')
    elif opção == '3':
        print('\n _______________________________')
        print ('\nSaindo do siatema...')
        print('\n _______________________________')
        break
    else:
        print('\nOpçaõ inválida, tente novamente.')
