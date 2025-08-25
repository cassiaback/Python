lista = []

numero = int(input("\nDigite um número até acertar:"))

while True:

    if numero == 0:
        print(' ')
        print('\n          Acertou!')
        break

    else:
        lista.append(numero)
        numero=int(input('Você errou, tente novamente:'))
    
print(f'\nVocê tentou {len(lista)} vezes até acertar e a soma de todos os números é {sum(lista)}, números: {lista}.')
print(' ')