valor_produto=float(input('Qual o valor original da sua compra?'))
valor_compra=float(input('Qual valor você pagou na sua compra?'))
if valor_compra <500:
    print('O desconto em sua compra foi de 20%')
elif valor_compra >200 and valor_compra >499:
    print('O desconto em sua compra foi de 10%')
elif valor_compra >100 and valor_compra <199:
    print('O desconto em sua compra foi de 5%')
else:
    print('Sua compra não teve desconto')
