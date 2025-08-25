# vogais = 'aeiouAEIOU'
# qtd_vogais = 0
# qtd_consoantes = 0

# for char in palavra:
#     if char.isalpha():
#         """
#         Se char estiver em vogais:
#             qtd_vogais +=1

#         senão:
#             qtd_consoantes += 1
#         """
#         print('É uma letra:', char)
#         print('É alguma coisa:', char)



def contar_vogais_consoantes(frase: str) -> tuple [int, int]:

    """
    Conta quantas vogais e consoantes existem em uma frase.

    parâmetros:
    frase (str): Frase informada pelo usuário.

    Retorno:
    tuple: (quantidade de vogais, quantidade de consoantes)
        

    """
    vogais = 'aeiouAEIOU'
    qtd_vogais = 0
    qtd_consoantes = 0

    for char in frase:
        if char.isalpha():
            if char in vogais:
                qtd_vogais += 1
            else:
                qtd_consoantes += 1

    return qtd_vogais, qtd_consoantes



# Entrada do usuário
frase = input('Digite uma frase:')
vogais, consoantes = contar_vogais_consoantes(frase)
print('Quantidade de vogais:', vogais)
print('Quantidade de consoantes:', consoantes)

"""
    Uma outra forma de fazer o for:

    for char in frase:
        if char.isalpha() is false:
            continue
        if char in vogais:
            qtd_vogais += 1
        else:
        qtd_consoantes += 1
"""
