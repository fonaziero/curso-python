# Modulo Avancado - Licao 5: dataclass e type hints
# Objetivo: modelar dados com menos codigo e mais clareza.

from dataclasses import dataclass


@dataclass
class Produto:
    nome: str
    preco: float
    estoque: int

    def valor_estoque(self) -> float:
        return self.preco * self.estoque


p = Produto("Mouse", 89.9, 10)
print("Produto:", p)
print("Valor total em estoque:", p.valor_estoque())

# CONCEITOS PRATICADOS: dataclass, type hints, metodo
# EXERCICIOS
# 1) Crie uma dataclass Aluno com nome, nota1, nota2.
# 2) Adicione um metodo media() em Aluno.
# 3) Crie uma lista tipada de alunos e mostre as medias.
