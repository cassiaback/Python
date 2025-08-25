# n1=int(input('Digite um número:'))
# n2=int(input('Digite mais um número:'))
# s=n1+n2
# number=s
# if (number % 2)==0:
#     print('A soma vale {}, e é um número par.'.format(s))
#     exit()
# else:
#     print(f'A soma vale {s}, e é um número ímpar.')
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for numero in numeros:
    if numero % 2 == 0:
        print(f'O número {numero} é par')
    else:
        print(f'O número {numero} é ímpar')