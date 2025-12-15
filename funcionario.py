class Funcionario:
    def __init__(self, nome, salario):
        self._nome = nome          # encapsulamento
        self._salario = salario

    def calcular_bonus(self):
        return self._salario * 0.10

    def exibir_dados(self):
        print(f"Nome: {self._nome}")
        print(f"Salário: R$ {self._salario}")
        print(f"Bônus: R$ {self.calcular_bonus()}")
