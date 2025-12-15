# Projeto Funcionários — Programação Orientada a Objetos em Python

## 1. Descrição do Projeto
Este projeto tem como objetivo demonstrar a aplicação dos principais conceitos da Programação Orientada a Objetos (POO) na linguagem Python, por meio de um sistema simples de gerenciamento de funcionários de uma empresa.

O sistema utiliza classes, herança, encapsulamento e polimorfismo para representar diferentes tipos de funcionários e seus comportamentos específicos.

## 2. Conceitos de POO Aplicados

### 2.1 Encapsulamento
O encapsulamento é aplicado por meio do uso de atributos protegidos, indicados pelo prefixo "_", impedindo o acesso direto aos dados sensíveis da classe.

Exemplo:
```python
self._nome
self._salario
2.2 Herança
A herança permite que classes especializadas reutilizem atributos e métodos da classe base.

No projeto, as classes Gerente, Desenvolvedor e Estagiario herdam da classe Funcionario.

Exemplo:

python
Copiar código
class Gerente(Funcionario):
2.3 Polimorfismo
O polimorfismo é aplicado por meio da sobrescrita do método calcular_bonus(), que possui implementações diferentes conforme o tipo de funcionário.

Dessa forma, o mesmo método apresenta comportamentos distintos para cada objeto instanciado.

3. Estrutura do Projeto
css
Copiar código
projeto_funcionarios/
│
├── funcionario.py
├── gerente.py
├── desenvolvedor.py
├── estagiario.py
└── main.py
4. Descrição dos Arquivos
4.1 funcionario.py
Classe base do sistema. Define os atributos e métodos comuns a todos os funcionários.

Responsabilidades:

Armazenar nome e salário

Calcular bônus padrão

Exibir informações do funcionário

4.2 gerente.py
Classe que representa um gerente da empresa.

Características:

Herda da classe Funcionario

Sobrescreve o método calcular_bonus()

Gerente recebe 30% de bônus sobre o salário

4.3 desenvolvedor.py
Classe que representa um desenvolvedor.

Características:

Herda da classe Funcionario

Sobrescreve o método calcular_bonus()

Desenvolvedor recebe 20% de bônus sobre o salário

4.4 estagiario.py
Classe que representa um estagiário.

Características:

Herda da classe Funcionario

Sobrescreve o método calcular_bonus()

Estagiário não recebe bônus

4.5 main.py
Arquivo principal do sistema.

Responsabilidades:

Instanciar objetos das classes

Demonstrar o polimorfismo

Exibir os dados dos funcionários no console

7. Conclusão

O projeto demonstra de forma clara e objetiva a aplicação dos conceitos fundamentais da Programação Orientada a Objetos em Python, sendo adequado para fins acadêmicos e avaliações na disciplina de Programação.
