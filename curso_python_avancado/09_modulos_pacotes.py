# Modulo Avancado - Licao 9: Modulos e pacotes
# Objetivo: organizar codigo em partes reutilizaveis.

# Exemplo conceitual:
# - arquivo util.py com funcoes
# - arquivo principal.py importando util

# Neste exemplo, vamos simular com funcoes no mesmo arquivo.


def somar(a, b):
    return a + b


def multiplicar(a, b):
    return a * b


print("Soma:", somar(2, 3))
print("Multiplicacao:", multiplicar(2, 3))

# CONCEITOS PRATICADOS: modulos, pacotes, importacao
# EXERCICIOS
# 1) Crie um arquivo separado chamado utilidades.py com funcao dobro(n).
# 2) Importe dobro em outro arquivo e execute.
# 3) Crie uma pasta pacote_matematica com duas funcoes em arquivos diferentes.
