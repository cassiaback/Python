valor_compra=float(input('Qual valor você pagou na sua compra?'))
if valor_compra <100:
    print('Sua compra não teve desconto')
    exit()
if valor_compra >=500:
    print('O desconto em sua compra foi de 20%')
    desconto=0.20
elif valor_compra >200 and valor_compra <499:
    print('O desconto em sua compra foi de 10%')
    desconto=0.10
elif valor_compra >100 and valor_compra <199:
    print('O desconto em sua compra foi de 5%')
    desconto=0.05
valor_final=valor_compra-(valor_compra*desconto)
print(f'Valor com desconto ficou {round(valor_final, 2)}')
