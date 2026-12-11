def Calc_Desc(valor, desconto):
    valor_Final = valor - ((valor/100)*desconto)
    return valor_Final

preco = float(input('Digite o preço do produto: ').replace(",", "."))
desconto = float(input('Digite o percentual de desconto: ').replace(",", "."))

preco_Final = Calc_Desc(preco,desconto)
print(f'Valor final da compra: R$ {preco_Final:.2f}')
