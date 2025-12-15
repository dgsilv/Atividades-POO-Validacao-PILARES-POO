from funcionario import Funcionario

class Gerente(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)

    # Polimorfismo: sobrescrevendo método
    def calcular_bonus(self):
        return self._salario * 0.30
