from funcionario import Funcionario

class Estagiario(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)

    def calcular_bonus(self):
        return 0   # estagiário não recebe bônus
