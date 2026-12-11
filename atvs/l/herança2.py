class Funcionario:
    def __init__(self, nome, setor):
        self.nome = nome
        self.setor = setor

class Gerente(Funcionario):
    def __init__(self, nome, setor, salarioHora, horaTrabalhada, epiUso, bonus):
        super().__init__(nome, setor)
        self.salarioHora = salarioHora
        self.horaTrabalhada = horaTrabalhada
        self.bonus = bonus
        self.epiUso = epiUso
        self.salarioTotal = self.salarioHora * self.bonus + self.salarioHora * self.horaTrabalhada

class Operario(Funcionario):
    def __init__(self, nome, setor, salarioHora, horaTrabalhada, epiUso, salubridade, bonus):
        super().__init__(nome, setor)
        self.salarioHora = salarioHora
        self.horaTrabalhada = horaTrabalhada
        self.epiUso = epiUso
        self.salubridade = salubridade
        self.bonus = bonus
        
        salario_base = self.salarioHora * self.horaTrabalhada
        
        if self.salubridade.strip().lower() == 's':
            salario_base += salario_base * 0.20
            
        self.salarioTotal = self.salarioHora * self.bonus + self.salarioHora * self.horaTrabalhada


listaFuncionarios = []

while True:
    print(
        '============Royal Heart==============\n' 
        '1 - Cadastrar\n' 
        '2 - Exibir Salário\n' 
        '3 - Sair'
    )

    selec = int(input('Escolha uma opção: '))

    if selec == 1:
        nome = input('Digite o nome: ')
        setor = input('Digite o setor: ')
        salarioHora = float(input('Digite o valor da hora trabalhada (R$): '))
        horaTrabalhada = float(input('Digite a quantidade de horas trabalhadas: '))
        
        cargo = input('Qual o cargo?\n1 - Operário\n2 - Gerente\nEscolha: ')
        
        if cargo == '1':
            epiUso = input('Usa EPI? (S/N): ')
            salubridade = input('Tem direito à salubridade? (S/N): ')
            bonus = int(input('Digite o total de horas extras: '))
            novoFuncionario = Operario(nome, setor, salarioHora, horaTrabalhada, epiUso, salubridade, bonus)
            
        elif cargo == '2':
            bonus = int(input('Digite o total de horas extras: '))
            epiUso = 'Não aplica'
            novoFuncionario = Gerente(nome, setor, salarioHora, horaTrabalhada, epiUso, bonus)
            
        else:
            print('Cargo inválido! Cadastro cancelado.\n')
            continue

        listaFuncionarios.append(novoFuncionario)
        print('Registrado com sucesso!\n')

    elif selec == 2:
        if not listaFuncionarios:
            print('Nenhum funcionário cadastrado ainda.\n')
        else:
            for i in listaFuncionarios:
                print('--------------------------------')
                print(
                    f'Nome: {i.nome}\n'
                    f'Setor: {i.setor}\n'
                    f'Salário Total: R$ {i.salarioTotal:.2f}\n'
                    f'EPI: {i.epiUso}\n'
                    f'Cargo: {type(i).__name__}'
                )
            print('--------------------------------\n')

    elif selec == 3:
        print('Saindo do sistema...')
        break
    else:
        print('Opção inválida. Tente novamente.\n')