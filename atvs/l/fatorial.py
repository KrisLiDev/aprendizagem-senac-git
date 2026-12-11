fatorial_final = 1

num_Digitado = int(input("Digite um número: "))
if num_Digitado == 0:
    fatorial_final = 1

else:
    while num_Digitado != 0:
        fatorial_final *= num_Digitado
        num_Digitado -= 1

print(fatorial_final)