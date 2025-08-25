n1=int(input('Digite um número:'))
n2=int(input('Digite mais um número:'))
s=n1+n2
number=s
if (number % 2)==0:
    print('A soma vale {}, e é um número par.'.format(s))
    exit()
else:
    print(f'A soma vale {s}, e é um número ímpar.')