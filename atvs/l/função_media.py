def Media_pond(nota1, nota2, peso1, peso2):
    media = ((nota1*peso1) + (nota2*peso2)) / (peso1 + peso2)
    return media

nota1 = float(input("Digite sua primeira nota: ").replace(",", "."))
peso1 = float(input("Digite o peso da primeira nota: ").replace(",", "."))
nota2 = float(input("Digite sua segunda nota: ").replace(",", "."))
peso2 = float(input("Digite o peso da segunda nota: ").replace(",", "."))

media_Ponderada = Media_pond(nota1, nota2, peso1, peso2)

print(f'Sua media: {media_Ponderada:.2f}')