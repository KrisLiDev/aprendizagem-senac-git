# 5 (Palindromo)

def serPalindromo(palavra):
    palavra.upper()
    verificacao = list(palavra)
    if len(verificacao) < 3:
        return '?'

    else:
        verificacao2 = verificacao[::-1]

        if verificacao == verificacao2:
            return 'Sim'
        else: 
            return 'Não'
     

palavra = input('Digite uma palavra')
print(serPalindromo(palavra))