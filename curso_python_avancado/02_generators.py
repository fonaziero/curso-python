# Modulo Avancado - Licao 2: Generators
# Objetivo: produzir valores sob demanda com yield.


def contador_limite(limite):
    numero = 1
    while numero <= limite:
        yield numero
        numero += 1


for n in contador_limite(5):
    print("Numero:", n)

# CONCEITOS PRATICADOS: generator, yield, iteracao sob demanda
# EXERCICIOS
# 1) Crie um generator que produza numeros pares ate um limite.
# 2) Crie um generator que devolve letras de uma palavra.
# 3) Some todos os valores gerados por um generator.
