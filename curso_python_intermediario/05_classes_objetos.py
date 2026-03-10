# Modulo Intermediario - Licao 5: Classes e objetos
# Objetivo: organizar dados e comportamentos em uma estrutura.


class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print("Ola, meu nome e", self.nome, "e tenho", self.idade, "anos.")


p1 = Pessoa("Ana", 25)
p2 = Pessoa("Carlos", 30)

p1.apresentar()
p2.apresentar()

# CONCEITOS PRATICADOS: classe, objeto, metodo, construtor __init__
# EXERCICIOS
# 1) Crie uma classe Produto com nome e preco.
# 2) Adicione um metodo exibir() para mostrar os dados do produto.
# 3) Crie 2 objetos da classe Produto e chame exibir().
