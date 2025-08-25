frase = 'Bolo de chocolate com morango é o melhor!'
vogais = 'AEIOUaeiou'
contador = 0

for letra in frase:
    if letra in vogais:
        contador +=1
print('Número de vogais:', contador)
