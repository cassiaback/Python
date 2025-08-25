numero = int(input('Digite um número para fazer a tabuada dele:'))

# if numero in [1,2,3,4,5] and numero >3:
#     print('Numero esta no intervalo de 1 a 5, e ele é maior que 3')
for i in range(1, 11):
    resultado = numero * i
    print(f'{numero} x {i} = {resultado}')