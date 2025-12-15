from gerente import Gerente
from desenvolvedor import Desenvolvedor
from estagiario import Estagiario

def mostrar_funcionario(funcionario):
    print("\n--- Dados do Funcionário ---")
    funcionario.exibir_dados()   # Polimorfismo aqui

if __name__ == "__main__":

    gerente = Gerente("Ana", 8000)
    dev = Desenvolvedor("Carlos", 6000)
    estagiario = Estagiario("João", 1500)

    mostrar_funcionario(gerente)
    mostrar_funcionario(dev)
    mostrar_funcionario(estagiario)
