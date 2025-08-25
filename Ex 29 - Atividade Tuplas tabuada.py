# try: codigo que pode dar Error
# except: o que fazer se der erro
# ajudam a evitar que o programa trave

# try:
#     numero = int(input('Digite um número para dividi-lo por 10:'))
#     print('Resultado', 10 / numero)

# except ZeroDivisionError:
#     print('Não pode dividir por zero!.')

# except ValueError:
#     print('Valor digitado não é um número inteiro.')

# except Exception as erro:
#     print('Ops, ocorreu um erro!', erro)

def tabuada():
    for i in range(1, 11):
        resultado = numero * i
        print(f'{numero} X {i} = {resultado}')

numero = int(input('Digite um número para ver a tabuada:'))
tabuada()
