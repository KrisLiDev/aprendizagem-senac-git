def verificar_Bisexto(ano):
    if ano % 4 == 0:
        return(f'{ano} é bisexto')
    else:
        return(f'{ano} não é bisexto')

ano = int(input('Digite um ano para verificar se é bisexto: '))

print(verificar_Bisexto(ano))