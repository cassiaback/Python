comida=['macarrão', 'arroz', 'carne', 'ovo', 'batata', 'pão']
comprar_comida = input ('Qual comida é para comprar?')
for i, comida in enumerate(comida):
    if comida == comprar_comida:
        posicao_comprar_comida=i
        break

print(f'A comida que você quer comprar está na posição de índice {posicao_comprar_comida}')
    