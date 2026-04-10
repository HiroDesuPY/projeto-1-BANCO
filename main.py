class Usuario:
    def __init__(self, nome, cpf, email, saldo=0):
        self.nome = nome
        self._cpf = cpf
        self.email = email
        self._saldo = saldo

    def __str__(self):
        return f"Nome: {self.nome}, CPF: {self._cpf}, Email: {self.email}"


class Validador:
    @staticmethod
    def validar_email(email):
        return "@" in email and "." in email

    @staticmethod
    def validar_cpf(cpf):
        return len(cpf) == 11 and cpf.isdigit()

    @staticmethod
    def validar_nome(nome):
        return len(nome) > 0 and all(x.isalpha() or x.isspace() for x in nome)


class Conta:
    def __init__(self, usuario):
        self.usuario = usuario

    def depositar(self, valor):
        if valor > 0:
            self.usuario._saldo += valor
            print(f"Depósito de R${valor} realizado. Saldo: R${self.usuario._saldo}")
        else:
            print("Valor inválido.")

    def sacar(self, valor):
        if 0 < valor <= self.usuario._saldo:
            self.usuario._saldo -= valor
            print(f"Saque de R${valor} realizado. Saldo: R${self.usuario._saldo}")
        else:
            print("Saldo insuficiente ou valor inválido.")

    def ver_saldo(self):
        print(f"Saldo atual: R${self.usuario._saldo}")


class Menu:
    @staticmethod
    def mostrar():
        print("\nEscolha uma opção:")
        print("1. Depositar")
        print("2. Sacar")
        print("3. Ver saldo")
        print("4. Sair")


while True:
    try:
        nome = input("Digite seu nome: ").strip().lower()
        cpf = input("Digite seu CPF: ")
        email = input("Digite seu email: ")
        saldo = float(input("Saldo inicial: "))

        if saldo < 0:
            raise ValueError("Saldo não pode ser negativo")

        if not Validador.validar_nome(nome):
            print("Nome inválido")
            continue

        if not Validador.validar_cpf(cpf):
            print("CPF inválido")
            continue

        if not Validador.validar_email(email):
            print("Email inválido")
            continue

        usuario = Usuario(nome, cpf, email, saldo)
        conta = Conta(usuario)

        print("\nUsuário criado com sucesso!")
        break

    except ValueError as e:
        print(f"Erro: {e}")


# Sistema principal
while True:
    try:
        Menu.mostrar()
        opcao = int(input("Escolha: "))

        if opcao == 1:
            valor = float(input("Valor para depositar: "))
            conta.depositar(valor)

        elif opcao == 2:
            valor = float(input("Valor para sacar: "))
            conta.sacar(valor)

        elif opcao == 3:
            conta.ver_saldo()

        elif opcao == 4:
            print(f"Saindo... Até logo, {usuario.nome}!")
            break 

        else:
            print("Opção inválida")

    except ValueError:
        print("Digite um valor válido.")