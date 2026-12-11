class Banco:
    def __init__(self,nome,saldo):
        self.nome = nome
        self.saldo = saldo

    def verSaldo(self):
        print(f'Saldo total de: R${self.saldo}')
        input("Pressione qualquer enter para continuar...")

    def depositar(self):
        deposito = float(input('Digite o valor a ser depositado: ').replace(",", "."))
        self.saldo += deposito
        print('Depósito realizado com sucesso!')
        input("Pressione qualquer enter para continuar...")

    def sacar(self):
        saque = float(input('Digite o valor a ser sacado: ').replace(",", "."))

        if saque > self.saldo:
            print(f'Saldo insuficiente.')
        else:
            self.saldo -= saque
            print('Saque realizado com sucesso!')
        input("Pressione qualquer enter para continuar...")

cliente1 = Banco("Ana", 3500.50)

while True:
    print(f'Olá {cliente1.nome}. \nBem-vindo(a) ao CaloteBank')
    selec = int(input("escolha uma opção:\n"
                      "1 - Saque\n"
                      "2 - Depósito\n"
                      "3 - Consultar Saldo\n"
                      "4 - Sair\n"))
    if selec == 1:
        cliente1.sacar()

    elif selec == 2:
        cliente1.depositar()

    elif selec == 3:
        cliente1.verSaldo()

    elif selec == 4:
        print("Encerrando...")
        break

    else:
        print("Seleção invalida! Digite novamente.")
