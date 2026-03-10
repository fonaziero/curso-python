# Gabarito Avancado - solucoes simples (Licoes 01 a 10)
# Dica: cada bloco usa nomes proprios por licao para facilitar estudo isolado.

import json
import time
from dataclasses import dataclass
from contextlib import contextmanager

# =========================
# Licao 01 - Decorators
# =========================
def contar_chamadas_l1(funcao):
    contador = {"total": 0}

    def interna(*args, **kwargs):
        contador["total"] += 1
        print(f"Chamadas de {funcao.__name__}: {contador['total']}")
        return funcao(*args, **kwargs)

    return interna


@contar_chamadas_l1
def dizer_oi_l1(nome):
    print("Oi,", nome)


dizer_oi_l1("Ana")
dizer_oi_l1("Ana")

# =========================
# Licao 02 - Generators
# =========================
def pares_ate_l2(limite):
    for n in range(2, limite + 1, 2):
        yield n


print("Pares:", list(pares_ate_l2(10)))

# =========================
# Licao 03 - Comprehensions e lambda
# =========================
cubos_l3 = [n ** 3 for n in range(1, 11)]
print("Cubos:", cubos_l3)

quad_l3 = {n: n * n for n in range(1, 6)}
print("Dict quadrados:", quad_l3)

nomes_l3 = ["Ana", "Carlos", "Bia", "Fernanda"]
nomes_ordenados_l3 = sorted(nomes_l3, key=lambda x: len(x))
print("Nomes por tamanho:", nomes_ordenados_l3)

# =========================
# Licao 04 - Iteradores personalizados
# =========================
class ImparesL4:
    def __init__(self, inicio, fim):
        self.atual = inicio
        self.fim = fim

    def __iter__(self):
        return self

    def __next__(self):
        while self.atual <= self.fim:
            valor = self.atual
            self.atual += 1
            if valor % 2 == 1:
                return valor
        raise StopIteration


print("Impares:", list(ImparesL4(10, 20)))

# =========================
# Licao 05 - dataclass e typing
# =========================
@dataclass
class AlunoL5:
    nome: str
    nota1: float
    nota2: float

    def media(self) -> float:
        return (self.nota1 + self.nota2) / 2


alunos_l5 = [AlunoL5("Ana", 8, 7), AlunoL5("Bia", 9, 10)]
for aluno_l5 in alunos_l5:
    print(aluno_l5.nome, "media:", aluno_l5.media())

# =========================
# Licao 06 - Heranca e polimorfismo
# =========================
class VeiculoL6:
    def descricao(self):
        return "Veiculo generico"


class CarroL6(VeiculoL6):
    def descricao(self):
        return "Carro de passeio"


class MotoL6(VeiculoL6):
    def descricao(self):
        return "Moto urbana"


for veiculo_l6 in [CarroL6(), MotoL6()]:
    print(veiculo_l6.descricao())

# =========================
# Licao 07 - Context manager
# =========================
@contextmanager
def medir_tempo_l7(nome):
    inicio = time.time()
    print(f"Inicio: {nome}")
    try:
        yield
    finally:
        fim = time.time()
        print(f"Fim: {nome} | tempo: {fim - inicio:.4f}s")


with medir_tempo_l7("bloco exemplo"):
    soma_l7 = 0
    for i_l7 in range(100000):
        soma_l7 += i_l7

# =========================
# Licao 08 - Excecoes customizadas
# =========================
class IdadeInvalidaErrorL8(Exception):
    pass


def validar_idade_l8(idade):
    if idade < 0 or idade > 120:
        raise IdadeInvalidaErrorL8("Idade fora da faixa permitida")


try:
    validar_idade_l8(200)
except IdadeInvalidaErrorL8 as erro:
    print("Erro amigavel:", erro)

# =========================
# Licao 09 - Modulos e pacotes
# =========================
import importlib
import os

# Exercicio 1 e 2: criar modulo utilidades.py e importar dobro.
with open("utilidades.py", "w", encoding="utf-8") as arquivo:
    arquivo.write("def dobro(n):\n")
    arquivo.write("    return n * 2\n")

utilidades_l9 = importlib.import_module("utilidades")
print("Dobro de 7:", utilidades_l9.dobro(7))

# Exercicio 3: criar pacote com duas funcoes em arquivos diferentes.
os.makedirs("pacote_matematica", exist_ok=True)

with open("pacote_matematica/__init__.py", "w", encoding="utf-8") as arquivo:
    arquivo.write("from .operacoes_soma import somar\n")
    arquivo.write("from .operacoes_multi import multiplicar\n")

with open("pacote_matematica/operacoes_soma.py", "w", encoding="utf-8") as arquivo:
    arquivo.write("def somar(a, b):\n")
    arquivo.write("    return a + b\n")

with open("pacote_matematica/operacoes_multi.py", "w", encoding="utf-8") as arquivo:
    arquivo.write("def multiplicar(a, b):\n")
    arquivo.write("    return a * b\n")

pacote_l9 = importlib.import_module("pacote_matematica")
print("Soma pacote:", pacote_l9.somar(2, 3))
print("Multiplicacao pacote:", pacote_l9.multiplicar(2, 3))

# =========================
# Licao 10 - Exercicio Integrador (resolvido)
# =========================
@dataclass
class PedidoL10:
    id: int
    cliente: str
    valor: float
    status: str


def pedidos_por_status_l10(pedidos, status):
    for pedido_l10 in pedidos:
        if pedido_l10.status == status:
            yield pedido_l10


def total_aprovados_l10(pedidos):
    total_l10 = 0
    for pedido_l10 in pedidos_por_status_l10(pedidos, "aprovado"):
        total_l10 += pedido_l10.valor
    return total_l10


def validar_valor_l10(valor):
    if valor <= 0:
        raise ValueError("Valor do pedido deve ser maior que zero")


pedidos_l10 = [
    PedidoL10(1, "Ana", 120.0, "aprovado"),
    PedidoL10(2, "Bruno", 80.0, "pendente"),
    PedidoL10(3, "Carla", 200.0, "aprovado"),
    PedidoL10(4, "Diego", 50.0, "cancelado"),
    PedidoL10(5, "Elisa", 90.0, "aprovado"),
]

for pedido_l10 in pedidos_l10:
    validar_valor_l10(pedido_l10.valor)

print("Pedidos aprovados:")
for pedido_l10 in pedidos_por_status_l10(pedidos_l10, "aprovado"):
    print(pedido_l10.id, pedido_l10.cliente, pedido_l10.valor)

print("Total aprovados:", total_aprovados_l10(pedidos_l10))

# Arquivo auxiliar de exemplo
with open("pedidos_relatorio.json", "w", encoding="utf-8") as arquivo:
    json.dump([
        {
            "id": pedido_l10.id,
            "cliente": pedido_l10.cliente,
            "valor": pedido_l10.valor,
            "status": pedido_l10.status,
        }
        for pedido_l10 in pedidos_l10
    ], arquivo, ensure_ascii=False, indent=2)
